"""Contracts for the interview-conclusion workflow and its validators."""

from __future__ import annotations

import json
from copy import deepcopy
from pathlib import Path
from typing import Any

import pytest
from fusion_flow.workflow_runner import compile_workflow

from .test_recruitment_core import _assessment

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
BUNDLE = REPOSITORY_ROOT / "examples" / "haitun-workspace" / "flows" / "workflows" / "interview-conclusion"
PROGRAMS = BUNDLE / "programs"


def _function(script_name: str, function_name: str = "run") -> Any:
    script = PROGRAMS / script_name
    namespace: dict[str, Any] = {
        "__file__": str(script),
        "__name__": f"test_{script.stem}",
    }
    exec(compile(script.read_text(encoding="utf-8"), str(script), "exec"), namespace)
    return namespace[function_name]


def _interview_item(
    record_id: str = "recInterview0001",
    digest: str = "a" * 64,
    risks: list[str] | None = None,
) -> dict[str, Any]:
    assessment = _assessment(digest)
    assessment["assessment_revision"] = "c" * 16
    assessment["risks"] = list(risks or [])
    return {
        "schema_version": "2.0",
        "status": "complete",
        "interview_record_id": record_id,
        "talent_record_id": f"recTalent{digest[:8]}",
        "batch_id": assessment["batch_id"],
        "candidate_id": assessment["candidate_id"],
        "candidate_name": assessment["candidate_name"],
        "target_role": assessment["target_role"],
        "assessment": assessment,
        "notes": "The interviewer observed reliable delivery and clear trade-offs.",
        "supplement": "",
        "evidence": "The completed interview notes support every recorded score.",
        "interview_scoring": {
            name: {"score": 4, "evidence": ["Observed during the completed interview"]}
            for name in ("reliability", "professional", "learning_action", "ai_native")
        }
        | {
            "weighted_total": 4.0,
            "grade": "A",
            "smart_level": "T3",
            "smart_level_evidence": ["Explained a concrete delivery decision"],
            "open_questions": [],
        },
        "risk_verification": "The interviewer directly checked the listed risks.",
        "interview_conclusion": "The evidence supports proceeding to final review.",
        "errors": [],
    }


def _validated_item(
    record_id: str = "recInterview0001",
    digest: str = "a" * 64,
    risks: list[str] | None = None,
) -> dict[str, Any]:
    validate = _function("validate_interview_evidence.py")
    result = validate(
        {
            "interview_evidence_items": [_interview_item(record_id, digest, risks)],
            "interview_record_ids": [record_id],
        }
    )
    assert result["interview_validation_manifest"]["status"] == "complete"
    return result["validated_interview_items"][0]


def _conclusion(item: dict[str, Any]) -> dict[str, Any]:
    return {
        "schema_version": "2.0",
        "status": "concluded",
        "candidate_id": item["candidate_id"],
        "candidate_name": item["candidate_name"],
        "interview_record_id": item["interview_record_id"],
        "talent_record_id": item["talent_record_id"],
        "interview_revision": item["interview_revision"],
        "assessment": item["assessment"],
        "interview_scoring": item["interview_scoring"],
        "decision_matrix": {
            "resume_grade": "B",
            "interview_grade": "A",
            "performance_band": "符合预期",
            "matrix_result": "推荐录用",
        },
        "recommendation": "hire",
        "requirement_evidence_matrix": [
            {
                "requirement": "Evidence of delivery",
                "result": "pass",
                "evidence": ["Resume evidence was confirmed in the interview"],
                "source": "both",
            }
        ],
        "hire_reasons": [
            {
                "reason": "The evidence supports reliable delivery",
                "evidence": ["Completed interview notes and resume project evidence"],
                "source": "both",
            }
        ],
        "risk_closure": [
            {
                "risk": risk,
                "status": "resolved",
                "evidence": ["The interviewer verified this risk directly"],
            }
            for risk in item["assessment"]["risks"]
        ],
        "remaining_unknowns": [],
        "interview_summary": "The completed interview supports the recorded recommendation.",
        "confidence": 0.9,
    }


def test_interview_conclusion_compiles_with_one_human_lifecycle() -> None:
    compiled = compile_workflow((BUNDLE / "interview-conclusion.workflow").read_text(encoding="utf-8"))

    assert len(compiled.graph.steps) == 10
    assert {artifact.artifact_id for artifact in compiled.graph.artifacts if artifact.is_input} == {
        "interview_record_ids"
    }
    assert {executor_id for executor_id, kind in compiled.executor_kinds.items() if kind == "Human"} == {
        "final_reviewer"
    }
    artifacts = {artifact.artifact_id: artifact for artifact in compiled.graph.artifacts}
    assert artifacts["interview_record_ids"].is_list is True
    assert artifacts["validated_interview_items"].is_list is True
    assert artifacts["hiring_conclusions"].is_list is True
    assert artifacts["interview_record_id"].is_list is False
    assert artifacts["validated_interview_item"].is_list is False

    foreach_edges = {
        (edge.step_id, edge.artifact_id, edge.item_binding_id)
        for edge in compiled.graph.edges
        if edge.kind == "foreach"
    }
    assert foreach_edges == {
        ("collect_interview_evidence_step", "interview_record_ids", "interview_record_id"),
        (
            "synthesize_hiring_conclusion_step",
            "validated_interview_items",
            "validated_interview_item",
        ),
    }


def test_workflow_references_only_the_five_required_instructions() -> None:
    compiled = compile_workflow((BUNDLE / "interview-conclusion.workflow").read_text(encoding="utf-8"))
    instruction_paths = {
        step.instruction_id
        for step in compiled.graph.steps
        if isinstance(step.instruction_id, str) and step.instruction_id.startswith("./instructions/")
    }

    assert instruction_paths == {
        "./instructions/collect-interview-evidence.md",
        "./instructions/synthesize-hiring-conclusions.md",
        "./instructions/stage-final-review.md",
        "./instructions/prepare-final-human-review.md",
        "./instructions/collect-final-decisions.md",
    }
    assert all((BUNDLE / path[2:]).is_file() for path in instruction_paths)
    assert not {
        "append-report.md",
        "persist-final-results.md",
    } & {path.name for path in (BUNDLE / "instructions").iterdir()}


def test_interview_defaults_are_deterministic_and_reject_duplicates(tmp_path: Path) -> None:
    bundle = tmp_path / "flows" / "workflows" / "resume-approval"
    bundle.mkdir(parents=True)
    defaults = {
        "schema_version": "3.0",
        "feishu_config": {
            "app_token": "app-token",
            "base_url": "https://example.feishu.cn/base/app-token",
            "talent_pool_table_id": "talent-table",
            "interview_table_id": "interview-table",
            "user_key": "user-key",
            "identity": "bot",
        },
    }
    (bundle / "resume-approval.defaults.json").write_text(json.dumps(defaults), encoding="utf-8")
    load = _function("load_interview_defaults.py")
    first = load(
        {"interview_record_ids": ["recInterview0001", "recInterview0002"]},
        str(tmp_path),
    )
    reordered = load(
        {"interview_record_ids": ["recInterview0002", "recInterview0001"]},
        str(tmp_path),
    )

    assert first["conclusion_run_id"] == reordered["conclusion_run_id"]
    assert first["feishu_config"] == defaults["feishu_config"]
    with pytest.raises(ValueError, match="duplicated"):
        load(
            {"interview_record_ids": ["recInterview0001", "recInterview0001"]},
            str(tmp_path),
        )


def test_interview_evidence_requires_complete_exactly_joined_human_evidence() -> None:
    validate = _function("validate_interview_evidence.py")
    item = _interview_item()
    complete = validate(
        {
            "interview_evidence_items": [item],
            "interview_record_ids": [item["interview_record_id"]],
        }
    )

    assert complete["interview_validation_manifest"]["status"] == "complete"
    assert len(complete["validated_interview_items"][0]["interview_revision"]) == 16

    missing_narrative = deepcopy(item)
    missing_narrative["notes"] = ""
    missing_narrative["supplement"] = ""
    missing_narrative["risk_verification"] = ""
    blocked = validate(
        {
            "interview_evidence_items": [missing_narrative],
            "interview_record_ids": [item["interview_record_id"], "recInterview0002"],
        }
    )
    errors = blocked["interview_validation_manifest"]["errors"]
    assert blocked["interview_validation_manifest"]["status"] == "blocked"
    assert any("no Human interview notes" in error for error in errors)
    assert any("risk_verification must be non-empty" in error for error in errors)
    assert any("missing requested ids" in error for error in errors)

    mismatched = deepcopy(item)
    mismatched["batch_id"] = "another-batch"
    mismatch_result = validate(
        {
            "interview_evidence_items": [mismatched],
            "interview_record_ids": [item["interview_record_id"]],
        }
    )
    assert any(
        "batch_id does not match" in error for error in mismatch_result["interview_validation_manifest"]["errors"]
    )


def test_interview_grade_applies_formal_downgrade_rule() -> None:
    validate = _function("validate_interview_evidence.py")
    item = _interview_item()
    item["interview_scoring"]["reliability"]["score"] = 2
    item["interview_scoring"]["weighted_total"] = 3.4
    item["interview_scoring"]["grade"] = "C"

    accepted = validate(
        {
            "interview_evidence_items": [item],
            "interview_record_ids": [item["interview_record_id"]],
        }
    )
    assert accepted["interview_validation_manifest"]["status"] == "complete"

    item["interview_scoring"]["grade"] = "B"
    blocked = validate(
        {
            "interview_evidence_items": [item],
            "interview_record_ids": [item["interview_record_id"]],
        }
    )
    assert any("formal grade/downgrade" in error for error in blocked["interview_validation_manifest"]["errors"])


def test_hiring_validator_requires_evidence_and_exact_risk_coverage() -> None:
    validate = _function("validate_hiring_conclusions.py")
    item = _validated_item(risks=["Ownership scope was unclear"])
    conclusion = _conclusion(item)

    complete = validate(
        {
            "hiring_conclusions": [conclusion],
            "validated_interview_items": [item],
        }
    )
    assert complete["status"] == "complete"
    assert len(complete["conclusion_revision"]) == 16

    missing_risk = deepcopy(conclusion)
    missing_risk["risk_closure"] = []
    risk_result = validate(
        {
            "hiring_conclusions": [missing_risk],
            "validated_interview_items": [item],
        }
    )
    assert any("cover every assessed risk" in error for error in risk_result["errors"])

    empty_evidence = deepcopy(conclusion)
    empty_evidence["requirement_evidence_matrix"][0]["evidence"] = [""]
    evidence_result = validate(
        {
            "hiring_conclusions": [empty_evidence],
            "validated_interview_items": [item],
        }
    )
    assert any("requirement_evidence_matrix is invalid" in error for error in evidence_result["errors"])

    unknown_hire = deepcopy(conclusion)
    unknown_hire["remaining_unknowns"] = ["A decisive reference is still missing"]
    unknown_result = validate(
        {
            "hiring_conclusions": [unknown_hire],
            "validated_interview_items": [item],
        }
    )
    assert any("cannot recommend hire with remaining unknowns" in error for error in unknown_result["errors"])


def test_hiring_validator_requires_one_conclusion_per_validated_interview() -> None:
    validate = _function("validate_hiring_conclusions.py")
    first = _validated_item()
    second = _validated_item("recInterview0002", "b" * 64)

    result = validate(
        {
            "hiring_conclusions": [_conclusion(first)],
            "validated_interview_items": [first, second],
        }
    )

    assert result["status"] == "blocked"
    assert any("missing validated interviews" in error for error in result["errors"])
