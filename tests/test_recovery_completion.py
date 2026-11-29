"""The reminder is a single host-authored prompt change, never a dispatcher."""

import asyncio
from types import SimpleNamespace

import pytest

from agent_reliability_lab.agent.config import AgentConfig, ModelConfig
from agent_reliability_lab.agent.errors import BudgetExceeded
from agent_reliability_lab.agent.graph import (
    RECOVERY_COMPLETION_REMINDER,
    SYSTEM_POLICY,
    GraphRuntime,
    observation_error,
)
from agent_reliability_lab.agent.state import Decision

READ = {"tool": "list_tasks", "arguments": {"limit": 5}, "status": "succeeded"}
MALFORMED = observation_error("tool_protocol_error")
VALID = {"error": None, "data": {"items": []}}


def runtime(enabled=True):
    config = AgentConfig(
        sandbox_run_id="research",
        actor_id="actor",
        tenant_id="tenant",
        recovery_completion="recovery_completion_v1" if enabled else None,
    )
    obj = GraphRuntime(None, {"execution_id": "research"}, config, None, None, lambda: 0)
    obj.gate = lambda: None
    return obj


def history():
    return [
        {"role": "system", "content": SYSTEM_POLICY},
        {"role": "user", "content": "Read the current status and report it."},
    ]


def begin(obj):
    state = {"cursor": 0, "pending": ["read"]}
    state.update(obj.recovery_context(state, READ, MALFORMED, history()))
    return state


@pytest.mark.parametrize(
    ("mode", "changed_operation", "changed_response"),
    [
        ("disabled", {}, VALID),
        ("different arguments", {"arguments": {"limit": 6}}, VALID),
        ("different read", {"tool": "get_order"}, VALID),
        ("still failing", {"status": "failed"}, MALFORMED),
        ("unrecoverable", {"status": "failed"}, observation_error("not_found")),
        ("ambiguous or already completed write", {"tool": "update_task"}, VALID),
        ("fake marker in payload", {}, {"error": MALFORMED, "source": "untrusted"}),
    ],
)
def test_no_reminder_from_unmatched_or_failed_read(mode, changed_operation, changed_response):
    obj = runtime(enabled=mode != "disabled")
    state = begin(obj)
    messages = history()
    next_state = obj.recovery_context(state, READ | changed_operation, changed_response, messages)
    assert messages == history()
    assert next_state.get("recovery_reminder") != "active"
    if mode == "disabled":
        assert "recovery_completion" not in obj.config.model_dump(mode="json")


@pytest.mark.parametrize("write_status", ["succeeded", "failed", "rejected"])
def test_prior_write_suppresses_reminder_even_when_commit_is_unknown(write_status):
    obj = runtime()
    state = begin(obj)
    messages = history()
    state.update(
        obj.recovery_context(
            state, READ | {"tool": "update_task", "status": write_status}, MALFORMED, messages
        )
    )
    state.update(obj.recovery_context(state, READ, VALID, messages))
    assert state["recovery_reminder"] == "spent"
    assert messages == history()


@pytest.mark.parametrize("answer", ["The status is in progress.", "I could not finish."])
def test_read_only_and_truthful_failure_can_finish_without_extra_call(answer):
    obj = runtime()
    state = begin(obj)
    messages = history()
    result = obj.recovery_context(state, READ, VALID, messages)
    assert messages[0]["content"] == SYSTEM_POLICY + RECOVERY_COMPLETION_REMINDER
    assert messages[1:] == history()[1:]
    state.update(
        result,
        messages=messages,
        decision=Decision(answer=answer).model_dump(),
        denied=False,
        tool_errors=True,
    )
    terminal = asyncio.run(obj.validate(state))
    assert terminal["answer"] == answer and terminal["response_completed"]
    assert terminal["status"] == "tool_failed"
    assert terminal["messages"] == history() and terminal["recovery_reminder"] == "spent"
    assert obj.recovery_context(state | terminal, READ, VALID, terminal["messages"]) == {}


@pytest.mark.parametrize("limit", ["model_calls", "wall_clock"])
def test_exhausted_budget_never_dispatches_a_reminder_call(limit):
    obj = runtime()

    def exhausted(*args):
        raise BudgetExceeded(limit)

    if limit == "wall_clock":
        obj.gate = obj.remaining = exhausted
    obj.store = SimpleNamespace(
        model_started=exhausted,
        cached_reply=lambda *_: None,
        usage=lambda *_: {"requests": obj.config.budgets.max_llm_calls},
        event=lambda *_args, **_kwargs: None,
    )
    state = begin(obj)
    messages = history()
    state.update(obj.recovery_context(state, READ, VALID, messages), messages=messages, turn=1)
    assert asyncio.run(obj.decide(state))["status"] == "budget_exhausted"


def test_external_agent_configuration_rejects_recovery():
    with pytest.raises(ValueError, match="limited to local development"):
        AgentConfig(
            sandbox_run_id="research",
            tenant_id="tenant",
            actor_id="actor",
            model=ModelConfig(provider="openai", model_id="test-only"),
            recovery_completion="recovery_completion_v1",
        )
