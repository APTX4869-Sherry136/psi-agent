"""Persist private assessment handoffs keyed by Feishu interview record id."""

from __future__ import annotations

import json
import os
import re
import sys
from typing import Any, cast

_CANDIDATE_ID = re.compile(r"^[0-9a-f]{16}$")
_RECORD_ID = re.compile(r"^rec[A-Za-z0-9]{8,64}$")
_REVISION = re.compile(r"^[0-9a-f]{16}$")


def _load_inputs() -> dict[str, Any]:
    payload = json.load(sys.stdin)
    if not isinstance(payload, dict):
        raise TypeError("Program stdin must be a JSON object")
    inputs = payload.get("inputs")
    if not isinstance(inputs, dict):
        raise TypeError("Program stdin must contain an inputs object")
    return inputs


def _decode(value: Any) -> Any:
    if not isinstance(value, str):
        return value
    stripped = value.strip()
    if not stripped or stripped[0] not in "[{":
        return value
    try:
        return json.loads(stripped)
    except json.JSONDecodeError:
        return value


def _inside(child: str, parent: str) -> bool:
    try:
        return os.path.commonpath((child, parent)) == parent
    except ValueError:
        return False


def _required_text(value: Any, name: str) -> str:
    if not isinstance(value, str) or not value.strip():
        raise ValueError(f"{name} must be non-empty text")
    return value


def run(inputs: dict[str, Any], workspace_root: str | None = None) -> dict[str, Any]:
    resolved_workspace = os.path.realpath(workspace_root if workspace_root is not None else os.getcwd())
    manifest = _decode(inputs.get("interview_manifest"))
    decisions = _decode(inputs.get("initial_decision_bundle"))
    validated = _decode(inputs.get("validated_candidate_assessments"))
    if not isinstance(manifest, dict) or manifest.get("status") != "complete":
        raise ValueError("interview_manifest must be complete")
    if not isinstance(decisions, dict) or decisions.get("status") != "complete":
        raise ValueError("initial_decision_bundle must be complete")
    if not isinstance(validated, dict) or validated.get("status") != "complete":
        raise ValueError("validated_candidate_assessments must be complete")
    records = manifest.get("records")
    approved = decisions.get("approved")
    canonical_assessments = validated.get("assessments")
    if (
        not isinstance(records, list)
        or not isinstance(approved, list)
        or not approved
        or not isinstance(canonical_assessments, list)
    ):
        raise ValueError("complete interview handoff requires non-empty records and approved candidates")
    if len(records) != len(approved):
        raise ValueError("interview records must exactly cover approved candidates")

    canonical_by_candidate: dict[str, dict[str, Any]] = {}
    for index, assessment in enumerate(canonical_assessments):
        candidate_id = assessment.get("candidate_id") if isinstance(assessment, dict) else None
        if not isinstance(candidate_id, str) or _CANDIDATE_ID.fullmatch(candidate_id) is None:
            raise ValueError(f"validated assessments[{index}] has an invalid candidate_id")
        if candidate_id in canonical_by_candidate:
            raise ValueError(f"validated assessments[{index}] duplicates candidate_id")
        canonical_by_candidate[candidate_id] = cast(dict[str, Any], assessment)

    approved_by_candidate: dict[str, dict[str, Any]] = {}
    for index, item in enumerate(approved):
        assessment = item.get("assessment") if isinstance(item, dict) else None
        candidate_id = assessment.get("candidate_id") if isinstance(assessment, dict) else None
        if not isinstance(candidate_id, str) or _CANDIDATE_ID.fullmatch(candidate_id) is None:
            raise ValueError(f"approved[{index}] has an invalid candidate assessment")
        if candidate_id in approved_by_candidate:
            raise ValueError(f"approved[{index}] duplicates candidate_id")
        if assessment != canonical_by_candidate.get(candidate_id):
            raise ValueError(f"approved[{index}] assessment differs from the validated assessment")
        approved_by_candidate[candidate_id] = cast(dict[str, Any], item)

    handoff_dir = os.path.realpath(os.path.join(resolved_workspace, ".psi", "resume-approval", "interview-handoffs"))
    if not _inside(handoff_dir, resolved_workspace):
        raise ValueError("interview handoff directory escapes the workspace")
    os.makedirs(handoff_dir, exist_ok=True)

    receipt_records: list[dict[str, Any]] = []
    seen_record_ids: set[str] = set()
    seen_candidate_ids: set[str] = set()
    for index, record in enumerate(records):
        if not isinstance(record, dict):
            raise TypeError(f"interview_manifest.records[{index}] must be an object")
        record_id = _required_text(record.get("record_id"), f"records[{index}].record_id")
        candidate_id = _required_text(record.get("candidate_id"), f"records[{index}].candidate_id")
        if _RECORD_ID.fullmatch(record_id) is None:
            raise ValueError(f"records[{index}].record_id is invalid")
        if _CANDIDATE_ID.fullmatch(candidate_id) is None:
            raise ValueError(f"records[{index}].candidate_id is invalid")
        if record_id in seen_record_ids or candidate_id in seen_candidate_ids:
            raise ValueError("interview manifest contains a duplicate record or candidate")
        seen_record_ids.add(record_id)
        seen_candidate_ids.add(candidate_id)

        approved_item = approved_by_candidate.get(candidate_id)
        if approved_item is None:
            raise ValueError(f"records[{index}] does not match an approved candidate")
        assessment = approved_item.get("assessment")
        talent_record_id = approved_item.get("record_id")
        if not isinstance(assessment, dict) or assessment.get("status") != "assessed":
            raise ValueError(f"approved assessment for {candidate_id} is invalid")
        assessment_revision = assessment.get("assessment_revision")
        if not isinstance(assessment_revision, str) or _REVISION.fullmatch(assessment_revision) is None:
            raise ValueError(f"approved assessment revision for {candidate_id} is invalid")
        if record.get("assessment_revision") != assessment_revision:
            raise ValueError(f"records[{index}] assessment revision does not match")
        if record.get("talent_record_id") != talent_record_id:
            raise ValueError(f"records[{index}] talent record id does not match")
        if record.get("candidate_name") != assessment.get("candidate_name"):
            raise ValueError(f"records[{index}] candidate name does not match")

        handoff = {
            "schema_version": "1.0",
            "interview_record_id": record_id,
            "interview_table_id": manifest.get("table_id"),
            "batch_id": manifest.get("batch_id"),
            "candidate_id": candidate_id,
            "candidate_name": assessment.get("candidate_name"),
            "talent_record_id": talent_record_id,
            "assessment_revision": assessment_revision,
            "target_role": assessment.get("target_role"),
            "assessment": assessment,
        }
        serialized = (
            json.dumps(
                handoff,
                ensure_ascii=False,
                sort_keys=True,
                separators=(",", ":"),
                allow_nan=False,
            )
            + "\n"
        )
        destination = os.path.realpath(os.path.join(handoff_dir, f"{record_id}.json"))
        if not _inside(destination, handoff_dir):
            raise ValueError("interview handoff path escapes its directory")
        created = True
        if os.path.exists(destination):
            with open(destination, encoding="utf-8") as source:
                existing = source.read()
            if existing != serialized:
                raise ValueError(f"conflicting handoff already exists for {record_id}")
            created = False
        else:
            temporary = f"{destination}.tmp-{os.getpid()}"
            try:
                with open(temporary, "x", encoding="utf-8", newline="\n") as target:
                    target.write(serialized)
                    target.flush()
                    os.fsync(target.fileno())
                os.replace(temporary, destination)
            finally:
                if os.path.exists(temporary):
                    os.unlink(temporary)
        receipt_records.append(
            {
                "interview_record_id": record_id,
                "candidate_id": candidate_id,
                "path": os.path.relpath(destination, resolved_workspace).replace(os.sep, "/"),
                "created": created,
            }
        )

    missing = sorted(set(approved_by_candidate) - seen_candidate_ids)
    if missing:
        raise ValueError(f"interview manifest is missing approved candidates: {', '.join(missing)}")
    return {
        "interview_record_ids": [record["interview_record_id"] for record in receipt_records],
        "interview_handoff_receipt": {
            "schema_version": "1.0",
            "status": "complete",
            "expected_count": len(approved),
            "records": receipt_records,
            "errors": [],
        },
    }


def main() -> None:
    stdin_reconfigure = getattr(sys.stdin, "reconfigure", None)
    if callable(stdin_reconfigure):
        stdin_reconfigure(encoding="utf-8", errors="strict")
    stdout_reconfigure = getattr(sys.stdout, "reconfigure", None)
    if callable(stdout_reconfigure):
        stdout_reconfigure(encoding="utf-8", errors="strict")
    stderr_reconfigure = getattr(sys.stderr, "reconfigure", None)
    if callable(stderr_reconfigure):
        stderr_reconfigure(encoding="utf-8", errors="backslashreplace")
    sys.stdout.write(json.dumps(run(_load_inputs()), ensure_ascii=False, sort_keys=True, allow_nan=False))


if __name__ == "__main__":
    main()
