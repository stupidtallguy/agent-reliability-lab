"""Host enforcement remains unchanged for a reminded model decision."""

import pytest
from test_integration import operations

from agent_reliability_lab.agent.config import Budgets
from agent_reliability_lab.agent.demo import call
from agent_reliability_lab.agent.graph import RECOVERY_COMPLETION_REMINDER, observation_error
from agent_reliability_lab.agent.models.fake import ScriptedModel

pytestmark = [pytest.mark.integration, pytest.mark.anyio]
READ = call("get_order", order_id="order_001")
FINAL = {"answer": "The evidence did not establish a successful write."}
WRITE = call("update_task", task_id="task_001", expected_version=99, patch={"status": "resolved"})


@pytest.mark.parametrize(
    ("actor", "max_calls", "code"),
    [
        ("support_001", 4, "version_conflict"),
        ("viewer_001", 4, "permission_denied"),
        ("support_001", 2, None),
    ],
)
async def test_reminder_never_bypasses_host_dispatch_or_call_budget(
    agent_env, actor, max_calls, code
):
    host, _, create, _ = agent_env
    config = create(
        [READ, READ, WRITE, FINAL],
        actor_id=actor,
        budgets=Budgets(max_llm_calls=max_calls),
        recovery_completion="recovery_completion_v1",
    )
    model = ScriptedModel(config.model)
    execution_id = await host.create("Check the order and make the requested update.", config)
    failed = False

    def malformed_once(operation, response):
        nonlocal failed
        if not failed:
            assert operation["tool"] == "get_order" and response["error"] is None
            failed = True
            return observation_error("tool_protocol_error")
        return response

    result = await host.run(execution_id, config, model=model, after_dispatch=malformed_once)
    writes = [o for o in operations(host, execution_id) if o["tool"] == "update_task"]
    if code is None:
        assert not writes and result.status == "budget_exhausted" and result.llm_call_count == 2
    else:
        (attempt,) = writes
        assert attempt["response"]["error"]["code"] == code
        assert (
            sum(RECOVERY_COMPLETION_REMINDER in m[0]["content"] for m in model.observed_messages)
            == 1
        )
