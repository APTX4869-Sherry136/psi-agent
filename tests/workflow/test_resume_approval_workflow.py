"""Contracts for the resume-approval workflow and private handoff."""

from __future__ import annotations

import json
from pathlib import Path
from typing import Any

import pytest
from fusion_flow.workflow_runner import compile_workflow

from .test_recruitment_core import _assessment, _function

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
BUNDLE = REPOSITORY_ROOT / "examples" / "haitun-workspace" / "flows" / "workflows" / "resume-approval"


def test_resume_approval_compiles_with_one_human_lifecycle() -> None:
    compiled = compile_workflow((BUNDLE / "resume-approval.workflow").read_text(encoding="utf-8"))

    assert len(compiled.graph.steps) == 13
    assert compiled.graph.policy.max_concurrency == 4
    assert {artifact.artifact_id for artifact in compiled.graph.artifacts if artifact.is_input} == {"resume_files"}
    assert {executor_id for executor_id, kind in compiled.executor_kinds.items() if kind == "Human"} == {
        "initial_reviewer"
    }
    artifacts = {artifact.artifact_id: artifact for artifact in compiled.graph.artifacts}
    for artifact_id in (
        "resume_files",
        "staged_resume_files",
        "standard_files",
        "extracted_standards",
        "extracted_resumes",
        "candidate_assessments",
        "interview_record_ids",
    ):
        assert artifacts[artifact_id].is_list is True
    assert artifacts["resume_file"].is_list is False
    assert artifacts["standard_file"].is_list is False
    assert artifacts["extracted_resume"].is_list is False

    foreach_edges = {
        (edge.step_id, edge.artifact_id, edge.item_binding_id)
        for edge in compiled.graph.edges
        if edge.kind == "foreach"
    }
    assert foreach_edges == {
        ("extract_standard_step", "standard_files", "standard_file"),
        ("extract_resume_step", "staged_resume_files", "resume_file"),
        ("analyze_resume_step", "extracted_resumes", "extracted_resume"),
    }


def test_workflow_references_only_deployable_sidecars() -> None:
    compiled = compile_workflow((BUNDLE / "resume-approval.workflow").read_text(encoding="utf-8"))
    instruction_paths = {
        step.instruction_id
        for step in compiled.graph.steps
        if isinstance(step.instruction_id, str) and step.instruction_id.startswith("./instructions/")
    }

    assert instruction_paths == {
        "./instructions/analyze-resume.md",
        "./instructions/stage-initial-review.md",
        "./instructions/prepare-initial-human-review.md",
        "./instructions/collect-initial-decisions.md",
        "./instructions/prepare-interviews.md",
    }
    assert all((BUNDLE / path[2:]).is_file() for path in instruction_paths)
    assert not {
        "append-report.md",
        "collect-final-decisions.md",
        "persist-final-results.md",
        "prepare-final-human-review.md",
        "stage-final-review.md",
    } & {path.name for path in (BUNDLE / "instructions").iterdir()}


def test_schema_keeps_visible_tables_free_of_technical_identity_columns() -> None:
    schema = json.loads((BUNDLE / "feishu-schema.json").read_text(encoding="utf-8"))
    talent_fields = [field["field_name"] for field in schema["tables"][1]["fields"]]
    interview_fields = [field["field_name"] for field in schema["tables"][2]["fields"]]

    assert talent_fields == [
        "姓名",
        "评分",
        "学历",
        "学校",
        "匹配岗位",
        "基础画像",
        "能力画像",
        "面试建议",
        "面试状态",
        "初审状态",
    ]
    assert not {
        "记录键",
        "批次号",
        "候选人ID",
        "岗位ID",
        "人才库记录ID",
        "评估版本",
        "结构化评估JSON",
    } & set(interview_fields)


def _handoff_inputs() -> tuple[dict[str, Any], dict[str, Any], dict[str, Any]]:
    assessment = _assessment()
    assessment["assessment_revision"] = "c" * 16
    talent_record_id = "recTalent000001"
    interview_record_id = "recInterview0001"
    decisions = {
        "schema_version": "3.0",
        "status": "complete",
        "batch_id": "batch-v2",
        "approved": [
            {
                "assessment": assessment,
                "record_id": talent_record_id,
                "initial_status": "通过",
            }
        ],
        "rejected": [],
        "pending": [],
        "errors": [],
    }
    manifest = {
        "schema_version": "3.0",
        "status": "complete",
        "batch_id": "batch-v2",
        "table_id": "tblInterview",
        "records": [
            {
                "record_id": interview_record_id,
                "candidate_id": assessment["candidate_id"],
                "candidate_name": assessment["candidate_name"],
                "talent_record_id": talent_record_id,
                "assessment_revision": assessment["assessment_revision"],
                "created": True,
            }
        ],
    }
    validated = {
        "schema_version": "2.0",
        "status": "complete",
        "batch_id": "batch-v2",
        "assessments": [assessment],
        "failed_candidates": [],
        "errors": [],
    }
    return manifest, decisions, validated


def test_private_handoff_is_record_keyed_idempotent_and_canonical(
    tmp_path: Path,
) -> None:
    persist = _function("persist_interview_handoffs.py")
    manifest, decisions, validated = _handoff_inputs()
    inputs = {
        "interview_manifest": manifest,
        "initial_decision_bundle": decisions,
        "validated_candidate_assessments": validated,
    }

    first = persist(inputs, str(tmp_path))
    second = persist(inputs, str(tmp_path))

    interview_record_id = manifest["records"][0]["record_id"]
    assert first["interview_record_ids"] == [interview_record_id]
    assert first["interview_handoff_receipt"]["records"][0]["created"] is True
    assert second["interview_handoff_receipt"]["records"][0]["created"] is False
    handoff_path = tmp_path / ".psi" / "resume-approval" / "interview-handoffs" / f"{interview_record_id}.json"
    handoff = json.loads(handoff_path.read_text(encoding="utf-8"))
    assert handoff["assessment"] == validated["assessments"][0]

    tampered_decisions = json.loads(json.dumps(decisions))
    tampered_decisions["approved"][0]["assessment"]["unknowns"] = ["Injected after validation"]
    with pytest.raises(ValueError, match="differs from the validated assessment"):
        persist(
            {
                **inputs,
                "initial_decision_bundle": tampered_decisions,
            },
            str(tmp_path),
        )
