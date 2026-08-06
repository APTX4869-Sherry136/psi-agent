"""Contracts for deterministic resume ingestion and assessment validation."""

from __future__ import annotations

import json
import zipfile
from pathlib import Path
from typing import Any

import pytest

REPOSITORY_ROOT = Path(__file__).resolve().parents[2]
BUNDLE = REPOSITORY_ROOT / "examples" / "haitun-workspace" / "flows" / "workflows" / "resume-approval"
PROGRAMS = BUNDLE / "programs"


def _function(script_name: str, function_name: str = "run") -> Any:
    script = PROGRAMS / script_name
    namespace: dict[str, Any] = {
        "__file__": str(script),
        "__name__": f"test_{script.stem}",
    }
    exec(compile(script.read_text(encoding="utf-8"), str(script), "exec"), namespace)
    return namespace[function_name]


def _role() -> dict[str, Any]:
    return {
        "role_id": "example-role",
        "name": "Example Engineer",
        "status": "active",
        "location": "Example City",
        "hard_requirements": [
            {"id": "delivery", "description": "Evidence of delivery"},
        ],
        "preferences": [],
    }


def _standards() -> list[dict[str, Any]]:
    return [
        {
            "kind": "standard",
            "source_name": "scoring.md",
            "source_sha256": "1" * 64,
        }
    ]


def _extracted_resume(digest: str = "a" * 64) -> dict[str, Any]:
    return {
        "schema_version": "1.0",
        "kind": "resume",
        "source_name": "resume.pdf",
        "source_path": f".psi/resume-approval/inbox/{digest}/resume.pdf",
        "source_sha256": digest,
        "format": ".pdf",
        "extraction_mode": "read_pdf_tool",
    }


def _assessment(digest: str = "a" * 64) -> dict[str, Any]:
    profile = {
        name: {"value": "unknown", "match": "unknown", "evidence": []}
        for name in (
            "education",
            "school",
            "major",
            "current_location",
            "hefei_willingness",
            "llm_direction",
        )
    }
    weights = {
        "ai_technical": 25,
        "experience": 20,
        "engineering": 20,
        "learning_growth": 20,
        "stability": 15,
    }
    scores = {
        name: {
            "score": score,
            "max": weights[name],
            "evidence": [],
            "confidence": 0.8,
        }
        for name, score in {
            "ai_technical": 20,
            "experience": 16,
            "engineering": 17,
            "learning_growth": 16,
            "stability": 12,
        }.items()
    }
    return {
        "schema_version": "2.0",
        "status": "assessed",
        "batch_id": "batch-v2",
        "candidate_id": digest[:16],
        "candidate_name": "Synthetic Candidate",
        "source": {
            "name": "resume.pdf",
            "sha256": digest,
            "format": ".pdf",
            "extraction_mode": "read_pdf_tool",
            "extraction_quality": "good",
            "extraction_warnings": [],
        },
        "target_role": _role(),
        "standard_versions": ["fixture-v1"],
        "candidate_profile": profile,
        "role_match": {
            "hard_requirements": [
                {
                    "id": "delivery",
                    "requirement": "Evidence of delivery",
                    "result": "pass",
                    "evidence": ["Synthetic project"],
                }
            ],
            "preferences": [],
            "hard_requirement_result": "pass",
            "match_score": 80,
            "priority": "P1",
            "priority_reasons": ["Verify scope in interview"],
            "alternative_openings": [],
        },
        "scoring_profile": {
            "id": "fallback",
            "source": "standard_fallback",
            "reason": "The synthetic role has no configured scoring profile",
        },
        "weights_used": weights,
        "resume_scores": scores,
        "total_score": 81,
        "grade": "B",
        "capability_model": {
            name: {
                "judgment": "supported",
                "evidence": [],
                "confidence": 0.8,
            }
            for name in ("reliability", "professional", "learning_action", "ai_native")
        },
        "ability_level": 3,
        "ability_level_evidence": [],
        "overall_confidence": 0.8,
        "strengths": [],
        "risks": [],
        "unknowns": [],
        "interview_plan": {
            "focus_areas": [],
            "risk_items": [],
            "questions": [],
        },
        "model_recommendation": "advance",
    }


def _validator_inputs(assessment: dict[str, Any] | None = None) -> dict[str, Any]:
    return {
        "candidate_assessments": [assessment or _assessment()],
        "extracted_resumes": [_extracted_resume()],
        "extracted_standards": _standards(),
        "target_role": _role(),
        "batch_id": "batch-v2",
    }


def test_public_examples_are_synthetic_and_versioned() -> None:
    role_config = json.loads((BUNDLE / "role-requirements.inputs.example.json").read_text(encoding="utf-8"))
    defaults = json.loads((BUNDLE / "resume-approval.defaults.inputs.example.json").read_text(encoding="utf-8"))

    assert role_config["schema_version"] == "2.0"
    assert role_config["source_version"] == "synthetic-example-v1"
    assert role_config["roles"][0]["role_id"] == "example-all-openings-v1"
    assert defaults["schema_version"] == "3.0"
    assert defaults["default_role_id"] == "example-all-openings-v1"


def test_staging_is_workspace_scoped_and_deduplicates(tmp_path: Path) -> None:
    workspace = tmp_path / "workspace"
    downloads = tmp_path / "Downloads" / ".psi"
    outside = tmp_path / "outside"
    workspace.mkdir()
    downloads.mkdir(parents=True)
    outside.mkdir()
    (workspace / "local.pdf").write_bytes(b"%PDF-local")
    uploaded = downloads / "uploaded.pdf"
    uploaded.write_bytes(b"%PDF-uploaded")
    forbidden = outside / "forbidden.pdf"
    forbidden.write_bytes(b"%PDF-forbidden")
    stage = _function("stage_resume_files.py")

    staged = stage(
        {
            "resume_files": [
                "local.pdf",
                str(uploaded),
                {"path": str(uploaded), "name": "duplicate.pdf"},
            ],
            "batch_id": "batch-stage",
        },
        str(workspace),
        str(downloads),
    )

    assert len(staged) == 2
    assert all((workspace / item["path"]).is_file() for item in staged)
    with pytest.raises(PermissionError, match=r"Downloads/\.psi"):
        stage(
            {"resume_files": [str(forbidden)], "batch_id": "batch-forbidden"},
            str(workspace),
            str(downloads),
        )


def test_pdf_metadata_and_cleanup_stay_inside_workspace(tmp_path: Path) -> None:
    workspace = tmp_path / "workspace"
    workspace.mkdir()
    source = workspace / "resume.pdf"
    source.write_bytes(b"%PDF-synthetic")
    stage = _function("stage_resume_files.py")
    extract = _function("extract_document.py")
    cleanup = _function("cleanup_extracted_text.py")

    staged = stage(
        {"resume_files": ["resume.pdf"], "batch_id": "batch-pdf"},
        str(workspace),
        str(workspace),
    )
    metadata = extract({"resume_file": staged[0]}, str(workspace))
    receipt = cleanup(
        {
            "staged_resume_files": staged,
            "extracted_resumes": [metadata],
        },
        str(workspace),
    )

    assert metadata["extraction_mode"] == "read_pdf_tool"
    assert metadata["source_path"] == staged[0]["path"]
    assert receipt["staged_requested_count"] == 1
    assert not (workspace / staged[0]["path"]).exists()
    assert source.is_file()


def test_docx_rejects_unsafe_compression_ratio(tmp_path: Path) -> None:
    document = tmp_path / "unsafe.docx"
    with zipfile.ZipFile(document, "w", compression=zipfile.ZIP_DEFLATED) as archive:
        archive.writestr(
            "word/document.xml",
            b"<w:document>" + b"A" * (512 * 1024) + b"</w:document>",
        )

    with pytest.raises(ValueError, match="unsafe compression ratio"):
        _function("extract_document.py", "_read_docx")(str(document))


def test_defaults_require_current_schemas_and_real_feishu_values(
    tmp_path: Path,
) -> None:
    workspace = tmp_path / "workspace"
    bundle = workspace / "flows" / "workflows" / "resume-approval"
    standards = workspace / "standards" / "resume-approval"
    bundle.mkdir(parents=True)
    standards.mkdir(parents=True)
    (standards / "scoring.md").write_text("Synthetic scoring standard", encoding="utf-8")
    (bundle / "role-requirements.json").write_text(
        json.dumps({"schema_version": "2.0", "roles": [_role()]}),
        encoding="utf-8",
    )
    defaults = {
        "schema_version": "3.0",
        "standard_directory": "standards/resume-approval",
        "role_requirements_file": ("flows/workflows/resume-approval/role-requirements.json"),
        "default_role_id": "example-role",
        "batch_prefix": "resume",
        "feishu_config": {
            "app_token": "app-token",
            "base_url": "https://example.feishu.cn/base/app-token",
            "talent_pool_table_id": "talent-table",
            "interview_table_id": "interview-table",
            "user_key": "user-key",
            "identity": "bot",
        },
    }
    defaults_path = bundle / "resume-approval.defaults.json"
    defaults_path.write_text(json.dumps(defaults), encoding="utf-8")
    load = _function("load_defaults.py")

    result = load({}, str(workspace))
    assert result["target_role"]["role_id"] == "example-role"
    assert result["standard_files"] == [
        {
            "path": "standards/resume-approval/scoring.md",
            "name": "scoring.md",
        }
    ]

    defaults["feishu_config"]["app_token"] = "replace-me"
    defaults_path.write_text(json.dumps(defaults), encoding="utf-8")
    with pytest.raises(ValueError, match="missing required values"):
        load({}, str(workspace))


def test_validator_requires_exact_extracted_resume_coverage() -> None:
    validate = _function("validate_candidate_assessments.py")

    complete = validate(_validator_inputs())
    invented = _assessment("b" * 64)
    blocked = validate(_validator_inputs(invented))

    assert complete["status"] == "complete"
    assert len(complete["assessments"]) == 1
    assert blocked["status"] == "blocked"
    assert any("extracted workflow inputs" in error for error in blocked["errors"])
    assert any("cover every extracted resume" in error for error in blocked["errors"])


def test_extraction_failure_is_minimal_and_privacy_checked() -> None:
    validate = _function("validate_candidate_assessments.py")
    digest = "a" * 64
    failure = {
        "schema_version": "2.0",
        "status": "extraction_failed",
        "batch_id": "batch-v2",
        "candidate_id": digest[:16],
        "candidate_name": "unknown",
        "source": {
            "name": "resume.pdf",
            "sha256": digest,
            "format": ".pdf",
            "extraction_mode": "read_pdf_tool",
            "extraction_quality": "unusable",
            "extraction_warnings": ["OCR provider unavailable"],
        },
        "failure": {
            "stage": "pdf_ocr",
            "code": "pdf_extraction_failed",
            "message": "The scanned page could not be read",
        },
    }

    accepted = validate(_validator_inputs(failure))
    assert accepted["status"] == "complete"
    assert accepted["failed_candidates"] == [failure]

    failure["raw_resume"] = "person@example.com"
    blocked = validate(_validator_inputs(failure))
    assert blocked["status"] == "blocked"
    assert any("unsupported extraction-failure fields" in error for error in blocked["errors"])
    assert any("contact or identity data" in error for error in blocked["errors"])


def test_validator_rejects_pii_and_incorrect_grade() -> None:
    validate = _function("validate_candidate_assessments.py")
    with_pii = _assessment()
    with_pii["phone"] = "13800138000"
    wrong_grade = _assessment()
    wrong_grade["grade"] = "A"

    pii_result = validate(_validator_inputs(with_pii))
    grade_result = validate(_validator_inputs(wrong_grade))

    assert pii_result["status"] == "blocked"
    assert any("personal-data" in error for error in pii_result["errors"])
    assert grade_result["status"] == "blocked"
    assert any("formal A-F" in error for error in grade_result["errors"])


def test_readiness_gate_hard_fails_blocked_or_empty_validation() -> None:
    assert_ready = _function("assert_workflow_ready.py")
    assert_ready(
        {
            "validated_candidate_assessments": {
                "status": "complete",
                "assessments": [{"candidate_id": "a" * 16}],
                "errors": [],
            },
            "assessment_validation_manifest": {"status": "complete"},
        }
    )

    with pytest.raises(ValueError, match="readiness gate blocked"):
        assert_ready(
            {
                "validated_candidate_assessments": {
                    "status": "blocked",
                    "assessments": [],
                    "errors": ["invalid assessment"],
                },
                "assessment_validation_manifest": {"status": "blocked"},
            }
        )
