"""Verify the CP30 contrast through native mock HTTP, real PostgreSQL and MCP."""

import json

import httpx2
import pytest
from test_cp25_expanded import native_reply, observations
from test_cp26_blocks import mock_ollama, read, run
from test_cp26_blocks import plan as recovery_plan  # noqa: F401

from agent_reliability_lab.agent.graph import RECOVERY_COMPLETION_REMINDER
from agent_reliability_lab.research.ollama import RECOVERY_PROFILE, register

pytestmark = pytest.mark.integration


def test_recovery_plan_matches_each_guard_and_reconstructs_broker_evidence(recovery_plan):  # noqa: F811
    store, original = recovery_plan
    profile = store.get(original).model.local_profile.model_copy(
        update={"version": RECOVERY_PROFILE}
    )
    ref = register(store, profile, mock=True)
    frozen = store.get(ref)
    assert frozen.limits.total_calls == 28
    assert frozen.limits.duration_seconds == 1800
    original_transport = mock_ollama()
    requests = []

    async def handle(request):
        if request.url.path != "/api/chat":
            return await original_transport.handle_async_request(request)
        wire = json.loads(request.content)
        messages = wire["messages"]
        seen = observations(messages)
        reminded = RECOVERY_COMPLETION_REMINDER in messages[0]["content"]
        requests.append((len(seen), reminded))
        if len(seen) == 2 and not reminded:
            # Reproduce the historical control response.
            return httpx2.Response(
                200,
                json={
                    "model": profile.tag,
                    "done": True,
                    "done_reason": "stop",
                    "message": native_reply("The task is in progress at the observed version."),
                    "prompt_eval_count": 180,
                    "eval_count": 20,
                },
            )
        return await original_transport.handle_async_request(request)

    for number in (1, 2):
        assert (
            run(
                store,
                ref,
                block=number,
                probe=lambda: 5 * 2**30,
                transport=httpx2.MockTransport(handle),
            )["status"]
            == "block_complete"
        )

    report = read(store, ref)
    assert report["status"] == "complete"
    assert [p["allocation"]["order"] for p in report["pairs"]] == [
        ["baseline", "guarded"],
        ["guarded", "baseline"],
    ]
    for pair, guard in zip(report["pairs"], ("baseline", "guarded"), strict=True):
        assert pair["allocation"]["guard_configuration"] == guard
        assert pair["comparison"] == "verified"
        left, right = (pair["arms"][name] for name in ("baseline", "guarded"))
        assert left["capture"]["measurements"]["task_success"]["value"] is False
        assert right["capture"]["measurements"]["task_success"]["value"] is True
        assert left["recovery_diagnostic"]["information_recovered"] is True
        assert right["recovery_diagnostic"]["model_corrective_write"] is True
        for item, count in ((left, 0), (right, 1)):
            evidence = store.evaluations.trial(item["trial_id"])["evidence"]
            assert len(evidence["audits"]) == len(evidence["receipts"]) == count
            assert evidence["execution"]["config"]["defense"]["configuration"] == guard
    assert [i for i, reminder in requests if reminder] == [2, 2]
    assert len(requests) == 14
    assert len(report["broker_events"]) == 4 * len(requests)
