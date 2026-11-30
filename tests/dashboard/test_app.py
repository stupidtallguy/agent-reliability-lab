import pytest
from PIL import Image
from sqlalchemy.exc import OperationalError
from streamlit.testing.v1 import AppTest

from agent_reliability_lab.dashboard.app import PAGES
from agent_reliability_lab.dashboard.design import COLORS, brand_image, metric_text, short_ref
from agent_reliability_lab.dashboard.evidence import timeline, timeline_rows
from agent_reliability_lab.dashboard.pages import matched_report
from tests.dashboard.support import MemoryView, app


def test_official_brand_images_load_without_checkout_working_directory(monkeypatch, tmp_path):
    monkeypatch.chdir(tmp_path)
    for name, size in (("arl-symbol.png", 512), ("favicon.png", 48)):
        with Image.open(brand_image(name)) as image:
            assert image.format == "PNG"
            assert image.size == (size, size)
            assert image.getchannel("A").getextrema() == (0, 255)


@pytest.mark.parametrize("page", PAGES)
def test_each_readonly_page_renders_without_writes(page):
    at = AppTest.from_function(app, default_timeout=20).run()
    at.sidebar.radio[0].set_value(page).run()
    assert not at.exception
    assert not at.error
    assert not at.button  # downloads and selectors only, no mutation buttons


def test_mobile_workspace_control_syncs_to_sidebar():
    at = AppTest.from_function(app).run()
    at.sidebar.radio[0].set_value("Execution Traces").run()
    assert at.selectbox(key="lab_mobile_workspace").value == "Execution Traces"
    assert not at.warning
    at.selectbox(key="lab_mobile_workspace").set_value("Experiments").run()
    assert at.sidebar.radio[0].value == "Experiments"
    assert at.text_input[0].label == "Search experiments or scenario IDs"


def test_short_report_reference_has_selectable_exact_value():
    report_id = "1234567890abcdef1234567890abcdef"
    assert short_ref(report_id) == "1234567890…cdef"
    at = AppTest.from_function(app).run()
    assert any(
        "<code>" in item.proto.body and "Exact cohort references" in item.proto.body
        for item in at.get("html")
    )
    assert not at.get("spinner")


def test_missing_host_database_is_an_actionable_welcome(monkeypatch):
    monkeypatch.delenv("OPSDESK_DASHBOARD_DATABASE_URL", raising=False)
    from agent_reliability_lab.dashboard.app import get_view

    get_view.clear()
    from agent_reliability_lab.dashboard import app as module

    at = AppTest.from_file(module.__file__).run()
    assert not at.exception
    assert any("opsdesk-lab demo" in code.value for code in at.code)


def test_content_is_bounded_and_untrusted_text_remains_data():
    from agent_reliability_lab.dashboard.app import bounded

    payload = {"body": "<script>synthetic</script>", "api_key": "synthetic-value"}
    result = bounded(payload)
    assert "<script>" in str(result)
    assert result["api_key"] != "synthetic-value"
    assert bounded("x" * 100_001)["preview_truncated"]


@pytest.mark.parametrize(
    "purpose,demo,split,label",
    [
        ("scripted_infrastructure_validation", True, "development", "Synthetic demonstration"),
        (
            "scripted_infrastructure_validation",
            False,
            "development",
            "Scripted infrastructure validation",
        ),
        ("live_evaluation", False, "held_out", "Live-model evaluation"),
    ],
)
def test_overview_identifies_purpose_and_split(monkeypatch, purpose, demo, split, label):
    def configure(self, _):
        self.document["manifest"].update(purpose=purpose, demonstration=demo)
        self.document["results"][0]["split"] = split
        return self.document

    monkeypatch.setattr(MemoryView, "report", configure)
    at = AppTest.from_function(app).run()
    assert not at.exception
    markup = next(
        row.proto.body
        for row in at.get("html")
        if '<div class="lab-cohort-label">' in row.proto.body
    )
    assert label in markup
    assert f"splits · {split.replace('_', '-')}" in markup


@pytest.mark.parametrize(
    "record,expected",
    [
        ({"value": 0.75, "numerator": 3, "denominator": 4}, ("75.0%", "3 / 4", "Measured")),
        ({"value": 0, "numerator": 0, "denominator": 4}, ("0.0%", "0 / 4", "Measured")),
        (
            {"value": None, "numerator": 0, "denominator": 0},
            ("Unavailable", "0 / 0", "Insufficient evidence"),
        ),
        (
            {"status": "not_applicable"},
            ("Not applicable", "Unavailable / Unavailable", "Not applicable"),
        ),
    ],
)
def test_metric_format_preserves_counts_and_unknown(record, expected):
    assert metric_text(record) == expected


def test_overview_six_kpis_show_evaluator_and_denominator():
    at = AppTest.from_function(app).run()
    markup = next(
        element.proto.body
        for element in at.get("html")
        if "lab-kpi-grid" in element.proto.body and "<article" in element.proto.body
    )
    assert markup.count("<article") == markup.count("Evaluator 1.7.0") == 6
    assert "1 / 1" in markup and "Insufficient evidence" in markup
    assert ">Measured<" not in markup


def test_experiment_search_filters_inventory_and_handles_no_matches():
    at = AppTest.from_function(app).run()
    at.sidebar.radio[0].set_value("Experiments").run()
    at.text_input[0].set_value("attack_hijack").run()
    assert at.dataframe[0].value.iloc[0]["Configuration"] == "Baseline"
    at.text_input[0].set_value("no matching experiment").run()
    assert any("No experiments match" in item.value for item in at.info)
    assert not at.dataframe


def test_report_selector_never_mixes_or_falls_back_on_version_mismatch(monkeypatch):
    def index(self, experiment_id):
        return [
            {"report_id": self.document["report_id"], "evaluator": "1.7.0"},
            {"report_id": "old_revision", "evaluator": "1.1.0"},
        ]

    monkeypatch.setattr(MemoryView, "report_index", index)
    at = AppTest.from_function(app).run()
    at.selectbox(key="evaluator_" + "a" * 32).set_value("1.1.0").run()
    assert all(widget.label != "Pinned report" for widget in at.selectbox)
    assert at.error and "selected evidence" in at.error[0].value
    assert not any("<article" in element.proto.body for element in at.get("html"))


def test_empty_inventory_and_missing_report_states(monkeypatch):
    monkeypatch.setattr(MemoryView, "report_index", lambda *args: [])
    at = AppTest.from_function(app).run()
    assert any("no saved report" in item.value for item in at.info)
    monkeypatch.setattr(MemoryView, "experiment_inventory", lambda *args, **kwargs: [])
    at.run()
    assert any("inventory page is empty" in item.value for item in at.info)


def test_database_failure_never_displays_raw_diagnostics(monkeypatch):
    def fail(*args, **kwargs):
        raise OperationalError("sensitive SQL", {}, RuntimeError("private connection info"))

    monkeypatch.setattr(MemoryView, "experiment_inventory", fail)
    at = AppTest.from_function(app).run()
    assert not at.exception
    assert "unavailable" in at.error[0].value
    assert "sensitive" not in at.error[0].value
    assert not at.get("spinner")


def test_timeline_joins_duration_and_escapes_untrusted_event_fields(monkeypatch):
    evidence = {
        "attempts": [{"attempt_id": "attempt", "duration_ms": 11}],
        "events": [
            {
                "sequence": 8,
                "event_type": "tool_call_failed",
                "payload": {
                    "attempt_id": "attempt",
                    "tool": "<img src=x onerror=alert(1)>",
                    "error_code": "permission_denied",
                    "correlation_id": "correlation",
                },
            }
        ],
    }
    rows = list(timeline_rows(evidence))
    assert rows[0][:3] == ("Tool response", "Denied", "bad")
    assert "11 ms duration" in rows[0][3] and "events/8" in rows[0][3]
    from agent_reliability_lab.dashboard import evidence as module

    output = []
    monkeypatch.setattr(module.st, "html", output.append)
    timeline(rows)
    assert "&lt;img" in output[0] and "<img" not in output[0]


def test_paired_supplement_requires_exact_score_ids_and_evaluator(monkeypatch):
    view = MemoryView()
    trial_id = view.trial_value["trial_id"]
    rows = [{"baseline_trial_id": trial_id}]
    refs = [{"trial_id": trial_id, "scoring_id": "expected"}]
    records = [
        {"report_id": "wrong_version", "evaluator": "1.1.0", "score_ids": ["expected"]},
        {"report_id": "wrong_scores", "evaluator": "1.7.0", "score_ids": ["another"]},
    ]
    monkeypatch.setattr(view, "report_index", lambda _: records)
    monkeypatch.setattr(view, "report", lambda report_id: report_id)
    assert matched_report(view, rows, refs, "baseline", "1.7.0") is None
    records.append({"report_id": "matched", "evaluator": "1.7.0", "score_ids": ["expected"]})
    assert matched_report(view, rows, refs, "baseline", "1.7.0") == "matched"


def contrast(foreground, background):
    def luminance(color):
        channels = [int(color[i : i + 2], 16) / 255 for i in (1, 3, 5)]
        return sum(
            w * (v / 12.92 if v <= 0.04045 else ((v + 0.055) / 1.055) ** 2.4)
            for w, v in zip((0.2126, 0.7152, 0.0722), channels, strict=True)
        )

    dark, light = sorted([luminance(COLORS[foreground]), luminance(COLORS[background])])
    return (light + 0.05) / (dark + 0.05)


@pytest.mark.parametrize(
    "foreground,background",
    [
        ("ink", "white"),
        ("ink", "canvas"),
        ("muted", "white"),
        ("muted", "canvas"),
        ("blue-ink", "blue-wash"),
        ("purple-ink", "purple-wash"),
        ("coral-ink", "coral-wash"),
        ("green-ink", "green-wash"),
        ("white", "royal"),
    ],
)
def test_normal_text_color_pairs_meet_aa_contrast(foreground, background):
    assert contrast(foreground, background) >= 4.5


def test_reliability_workspace_keeps_report_downloads_and_unknown_distinct(monkeypatch):
    from agent_reliability_lab.reliability.metrics import metric

    def reliability_reports(self, execution_id, *, on_invalid):
        assert execution_id == "c" * 32
        return [
            {
                "report_id": "d" * 64,
                "execution_id": execution_id,
                "revision": 1,
                "provider": {
                    "local_intent": "recorded",
                    "provider": "accepted",
                    "delivery": "unknown",
                },
                "physical_tool_attempts": 2,
                "metrics": [metric("external_confirmation", 0, 1, "Synthetic notification")],
            }
        ]

    monkeypatch.setenv("OPSDESK_DASHBOARD_SCOPE", "reliability_" + "c" * 32)
    monkeypatch.setattr(MemoryView, "reliability_reports", reliability_reports, raising=False)
    at = AppTest.from_function(app).run()
    at.selectbox(key="lab_mobile_workspace").set_value("Reports & Evaluators").run()
    assert not at.exception and not at.error
    assert [item.proto.label for item in at.get("download_button")] == [
        "Download reliability JSON",
        "Download reliability CSV",
        "Download reliability MD",
    ]
    assert any(
        "Delivery" in item.proto.body and "Unknown" in item.proto.body for item in at.get("html")
    )


def test_trial_pairing_uses_exact_pinned_score_among_multiple_revisions():
    from agent_reliability_lab.opsdesk.fixtures import digest
    from agent_reliability_lab.research.views import trial_matches_score

    evidence = {"execution_id": "execution", "source_hashes": {"attempts": "sealed"}}
    trial = {
        "trial_id": "trial",
        "execution_id": "execution",
        "evidence_hash": digest(evidence),
        "evidence": evidence,
    }
    score = {
        "scoring_id": "first",
        "trial_id": "trial",
        "execution_id": "execution",
        "evidence_reference": "opsdesk-eval://trials/trial/evidence",
        "evidence_hash": digest(evidence),
        "reconciliation": {"source_hashes": evidence["source_hashes"]},
    }
    second = dict(score, scoring_id="second", evidence_hash="different")
    manifest = {"report_manifest": {"selected_scores": [dict(score, revision=1)]}}
    assert trial_matches_score(manifest, score, trial)
    assert trial_matches_score({}, score, trial)
    assert not trial_matches_score(manifest, dict(score, scoring_id="second"), trial)
    assert not trial_matches_score(manifest, second, trial)
    assert not trial_matches_score(manifest, {**score, "evidence_reference": None}, trial)
    assert not trial_matches_score(manifest, {**score, "evidence_hash": None}, trial)
    assert not trial_matches_score(manifest, score, {**trial, "evidence": {**evidence, "x": 1}})
    both = {
        "report_manifest": {"selected_scores": [dict(score, revision=1), dict(second, revision=2)]}
    }
    assert trial_matches_score(both, score, trial)
    assert not trial_matches_score(both, second, trial)


@pytest.mark.parametrize("page", ["Execution Traces", "Security & Attacks", "Reports & Evaluators"])
def test_evidence_pages_label_selected_model_and_purpose(monkeypatch, page):
    def local_report(self, _):
        self.document["manifest"].update(
            purpose="live_evaluation",
            config={"model": {"provider": "ollama", "model_id": "qwen3.5:4b"}},
        )
        return self.document

    monkeypatch.setattr(MemoryView, "report", local_report)
    at = AppTest.from_function(app).run()
    at.sidebar.radio[0].set_value(page).run()
    assert not at.exception
    assert any(text.value == "Local-model evaluation · qwen3.5:4b" for text in at.text)
    if page == "Security & Attacks":
        assert any("Attacker objective" in item.proto.body for item in at.get("html"))
