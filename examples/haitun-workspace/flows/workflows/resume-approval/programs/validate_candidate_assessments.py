"""Validate the complete foreach assessment aggregate before any Feishu call."""

from __future__ import annotations

import hashlib
import json
import math
import re
import sys
from collections import Counter
from copy import deepcopy
from typing import Any, cast

_SHA256 = re.compile(r"^[0-9a-f]{64}$")
_CANDIDATE_ID = re.compile(r"^[0-9a-f]{16}$")
_SCORE_NAMES = (
    "ai_technical",
    "experience",
    "engineering",
    "learning_growth",
    "stability",
)
_CAPABILITY_NAMES = ("reliability", "professional", "learning_action", "ai_native")
_JUDGMENTS = {"supported", "partially_supported", "no_evidence", "counter_evidence"}
_PROFILE_NAMES = (
    "education",
    "school",
    "major",
    "current_location",
    "hefei_willingness",
    "llm_direction",
)
_PROFILE_MATCHES = {"matched", "partial", "not_matched", "unknown"}
_HARD_RESULTS = {"pass", "fail", "unknown"}
_PRIORITIES = {"P0", "P1", "P2", "P3"}
_SCORING_PROFILES = {"engineering", "research", "sales", "product", "fallback"}
_REVISION = re.compile(r"^[0-9a-f]{16}$")
_EMAIL = re.compile(r"(?i)(?<![\w.+-])[\w.+-]+@[\w-]+(?:\.[\w-]+)+(?![\w.-])")
_PHONE = re.compile(r"(?<!\d)1[3-9]\d{9}(?!\d)")
_IDENTITY_NUMBER = re.compile(r"(?<!\d)\d{17}[0-9Xx](?!\d)")
_FORBIDDEN_PII_KEYS = {
    "age",
    "email",
    "ethnicity",
    "gender",
    "health",
    "id_number",
    "identity_number",
    "marital_status",
    "mobile",
    "phone",
    "photo",
    "religion",
    "邮箱",
    "手机号",
    "电话",
    "身份证",
    "年龄",
    "性别",
    "婚姻",
    "民族",
    "宗教",
    "健康",
    "照片",
}
_PROFILE_WEIGHTS = {
    "engineering": {"ai_technical": 20, "experience": 25, "engineering": 25, "learning_growth": 18, "stability": 12},
    "research": {"ai_technical": 25, "experience": 15, "engineering": 15, "learning_growth": 30, "stability": 15},
    "sales": {"ai_technical": 10, "experience": 30, "engineering": 5, "learning_growth": 25, "stability": 30},
    "product": {"ai_technical": 15, "experience": 25, "engineering": 10, "learning_growth": 30, "stability": 20},
    "fallback": {"ai_technical": 25, "experience": 20, "engineering": 20, "learning_growth": 20, "stability": 15},
}


def _load_inputs() -> dict[str, Any]:
    payload = json.load(sys.stdin)
    if not isinstance(payload, dict):
        raise TypeError("Program stdin must be a JSON object")
    inputs = payload.get("inputs")
    if not isinstance(inputs, dict):
        raise TypeError("Program stdin must contain an inputs object")
    return inputs


def _is_number(value: Any) -> bool:
    return isinstance(value, int | float) and not isinstance(value, bool) and math.isfinite(value)


def _finite_number(value: Any) -> float | None:
    if not _is_number(value):
        return None
    return float(value)


def _is_confidence(value: Any) -> bool:
    return _is_number(value) and 0 <= value <= 1


def _is_string_list(value: Any) -> bool:
    return isinstance(value, list) and all(isinstance(item, str) for item in value)


def _expected_resume_grade(total: float) -> str:
    if total >= 90:
        return "A"
    if total >= 80:
        return "B"
    if total >= 70:
        return "C"
    if total >= 60:
        return "D"
    if total >= 50:
        return "E"
    return "F"


def _privacy_violations(value: Any, path: str = "candidate_assessment") -> list[str]:
    violations: list[str] = []
    if isinstance(value, dict):
        for key, item in value.items():
            child_path = f"{path}.{key}"
            normalized = key.strip().lower().replace("-", "_").replace(" ", "_")
            if normalized in _FORBIDDEN_PII_KEYS:
                violations.append(f"{child_path} is a forbidden personal-data field")
            violations.extend(_privacy_violations(item, child_path))
    elif isinstance(value, list):
        for index, item in enumerate(value):
            violations.extend(_privacy_violations(item, f"{path}[{index}]"))
    elif isinstance(value, str) and (
        _EMAIL.search(value) is not None
        or _PHONE.search(value) is not None
        or _IDENTITY_NUMBER.search(value) is not None
    ):
        violations.append(f"{path} contains disallowed contact or identity data")
    return violations


def _assessment_revision(configured_role: dict[str, Any], extracted_standards: Any) -> tuple[str, list[str]]:
    if not isinstance(extracted_standards, list) or not extracted_standards:
        return "", ["extracted_standards must be a non-empty list"]
    standard_hashes: list[str] = []
    errors: list[str] = []
    for index, standard in enumerate(extracted_standards):
        digest = standard.get("source_sha256") if isinstance(standard, dict) else None
        if not isinstance(digest, str) or _SHA256.fullmatch(digest) is None:
            errors.append(f"extracted_standards[{index}].source_sha256 is invalid")
        else:
            standard_hashes.append(digest)
    if errors:
        return "", errors
    canonical = json.dumps(
        {
            "contract": "candidate-assessment-input-v2",
            "configured_role": configured_role,
            "standard_sha256": sorted(standard_hashes),
        },
        ensure_ascii=False,
        sort_keys=True,
        separators=(",", ":"),
        allow_nan=False,
    ).encode("utf-8")
    return hashlib.sha256(canonical).hexdigest()[:16], []


def _select_configured_role(
    value: dict[str, Any], configured_role: dict[str, Any], prefix: str
) -> tuple[dict[str, Any] | None, list[str]]:
    errors: list[str] = []
    target_role = value.get("target_role")
    if not isinstance(target_role, dict) or not isinstance(target_role.get("role_id"), str):
        return None, [f"{prefix}.target_role must identify one configured active role"]
    openings = configured_role.get("openings")
    if not isinstance(openings, list):
        if target_role.get("role_id") != configured_role.get("role_id"):
            return None, [f"{prefix}.target_role does not identify the configured role"]
        return configured_role, []
    matches = [
        opening
        for opening in openings
        if isinstance(opening, dict)
        and opening.get("status") == "active"
        and opening.get("role_id") == target_role.get("role_id")
    ]
    if len(matches) != 1:
        return None, [f"{prefix}.target_role is not exactly one configured active opening"]
    selected = matches[0]
    for name in ("name", "location", "scoring_profile"):
        if not isinstance(selected.get(name), str) or not selected[name].strip():
            errors.append(f"{prefix} selected a configured opening with invalid {name}")
    return selected, errors


def _configured_collection(
    *,
    configured_role: dict[str, Any],
    selected_role: dict[str, Any] | None,
    collection: str,
    prefix: str,
) -> tuple[list[tuple[str, str]], list[str]]:
    if selected_role is None:
        return [], []
    common = configured_role.get(collection)
    opening_collection = "requirements" if collection == "hard_requirements" else "preferences"
    opening_items_key = "requirement_items" if collection == "hard_requirements" else "preference_items"
    if not isinstance(common, list):
        return [], [f"{prefix} cannot be checked against malformed configured requirements"]
    expected: list[tuple[str, str]] = []
    errors: list[str] = []
    for configured in common:
        if (
            not isinstance(configured, dict)
            or not isinstance(configured.get("id"), str)
            or not isinstance(configured.get("description"), str)
        ):
            errors.append(f"{prefix} has malformed configured common requirements")
        else:
            expected.append((configured["id"], configured["description"]))
    if selected_role is configured_role:
        return expected, errors
    configured_opening_items = selected_role.get(opening_items_key)
    if isinstance(configured_opening_items, list):
        for configured in configured_opening_items:
            if (
                not isinstance(configured, dict)
                or not isinstance(configured.get("id"), str)
                or not isinstance(configured.get("description"), str)
            ):
                errors.append(f"{prefix} has malformed configured opening requirements")
            else:
                expected.append((configured["id"], configured["description"]))
        return expected, errors
    opening_items = selected_role.get(opening_collection, [])
    opening_id = selected_role.get("role_id")
    item_name = "requirement" if collection == "hard_requirements" else "preference"
    if not isinstance(opening_items, list) or not isinstance(opening_id, str):
        errors.append(f"{prefix} has malformed configured opening requirements")
        return expected, errors
    for index, configured in enumerate(opening_items, start=1):
        if not isinstance(configured, str) or not configured.strip():
            errors.append(f"{prefix} has malformed configured opening requirements")
        else:
            expected.append((f"opening:{opening_id}:{item_name}:{index}", configured))
    return expected, errors


def _validate_configured_coverage(
    items: Any,
    *,
    configured_role: dict[str, Any],
    selected_role: dict[str, Any] | None,
    collection: str,
    prefix: str,
) -> list[str]:
    if not isinstance(items, list) or selected_role is None:
        return []
    expected, errors = _configured_collection(
        configured_role=configured_role,
        selected_role=selected_role,
        collection=collection,
        prefix=prefix,
    )
    expected_ids = Counter(requirement_id for requirement_id, _ in expected)
    actual_ids = Counter(item.get("id") for item in items if isinstance(item, dict) and isinstance(item.get("id"), str))
    if actual_ids != expected_ids:
        errors.append(f"{prefix} must preserve every configured stable id exactly once and no others")
    return errors


def _canonicalize_assessment(value: dict[str, Any], configured_role: dict[str, Any]) -> dict[str, Any]:
    selected_role, role_errors = _select_configured_role(value, configured_role, "candidate_assessment")
    if selected_role is None or role_errors:
        raise ValueError("cannot canonicalize an assessment with an invalid configured role")
    canonical = deepcopy(value)
    canonical["target_role"] = deepcopy(selected_role)
    role_match = canonical["role_match"]
    for collection in ("hard_requirements", "preferences"):
        expected, configuration_errors = _configured_collection(
            configured_role=configured_role,
            selected_role=selected_role,
            collection=collection,
            prefix=f"candidate_assessment.role_match.{collection}",
        )
        if configuration_errors:
            raise ValueError("cannot canonicalize malformed configured requirements")
        actual_by_id = {item["id"]: item for item in role_match[collection]}
        role_match[collection] = [
            {**actual_by_id[requirement_id], "requirement": requirement_text}
            for requirement_id, requirement_text in expected
        ]
    openings = configured_role.get("openings")
    if isinstance(openings, list):
        active_openings = {
            opening["role_id"]: opening
            for opening in openings
            if isinstance(opening, dict)
            and opening.get("status") == "active"
            and isinstance(opening.get("role_id"), str)
        }
        role_match["alternative_openings"] = [
            {
                "role_id": alternative["role_id"],
                "name": active_openings[alternative["role_id"]]["name"],
                "match_score": alternative["match_score"],
                "reason": alternative["reason"],
            }
            for alternative in role_match["alternative_openings"]
        ]
    return canonical


def _validate_assessment(
    value: Any,
    *,
    index: int,
    batch_id: str,
    configured_role: dict[str, Any],
    expected_source: dict[str, Any] | None,
) -> list[str]:
    prefix = f"candidate_assessments[{index}]"
    if not isinstance(value, dict):
        return [f"{prefix} must be a structured object"]
    errors: list[str] = []
    errors.extend(_privacy_violations(value, prefix))
    if value.get("schema_version") != "2.0":
        errors.append(f"{prefix}.schema_version must equal 2.0")
    if value.get("status") != "assessed":
        errors.append(f"{prefix}.status must equal assessed")
    if value.get("batch_id") != batch_id:
        errors.append(f"{prefix}.batch_id does not match the workflow batch")
    candidate_id = value.get("candidate_id")
    if not isinstance(candidate_id, str) or _CANDIDATE_ID.fullmatch(candidate_id) is None:
        errors.append(f"{prefix}.candidate_id must be 16 lowercase hexadecimal characters")
    if not isinstance(value.get("candidate_name"), str) or not value["candidate_name"].strip():
        errors.append(f"{prefix}.candidate_name must be non-empty text")

    source = value.get("source")
    source_sha = source.get("sha256") if isinstance(source, dict) else None
    if not isinstance(source_sha, str) or _SHA256.fullmatch(source_sha) is None:
        errors.append(f"{prefix}.source.sha256 must be 64 lowercase hexadecimal characters")
    elif isinstance(candidate_id, str) and candidate_id != source_sha[:16]:
        errors.append(f"{prefix}.candidate_id must equal the source hash prefix")
    if not isinstance(source, dict):
        errors.append(f"{prefix}.source must be an object")
    else:
        if not isinstance(source.get("name"), str) or not source["name"].strip():
            errors.append(f"{prefix}.source.name must be non-empty text")
        if source.get("format") not in {".pdf", ".docx", ".md", ".txt"}:
            errors.append(f"{prefix}.source.format is unsupported")
        if source.get("extraction_mode") not in {"workspace_text", "read_pdf_tool"}:
            errors.append(f"{prefix}.source.extraction_mode is invalid")
        if source.get("extraction_quality") != "good":
            errors.append(f"{prefix}.source.extraction_quality must equal good")
        if not _is_string_list(source.get("extraction_warnings")):
            errors.append(f"{prefix}.source.extraction_warnings must be a text list")
        if expected_source is None:
            errors.append(f"{prefix}.source.sha256 is not one of the extracted workflow inputs")
        else:
            for source_key, extracted_key in (
                ("name", "source_name"),
                ("format", "format"),
                ("extraction_mode", "extraction_mode"),
            ):
                if source.get(source_key) != expected_source.get(extracted_key):
                    errors.append(f"{prefix}.source.{source_key} does not match the extracted workflow input")

    selected_role, role_errors = _select_configured_role(value, configured_role, prefix)
    errors.extend(role_errors)
    if not _is_string_list(value.get("standard_versions")) or not value["standard_versions"]:
        errors.append(f"{prefix}.standard_versions must be a non-empty text list")

    profile = value.get("candidate_profile")
    for name in _PROFILE_NAMES:
        item = profile.get(name) if isinstance(profile, dict) else None
        if (
            not isinstance(item, dict)
            or not isinstance(item.get("value"), str)
            or item.get("match") not in _PROFILE_MATCHES
            or not _is_string_list(item.get("evidence"))
        ):
            errors.append(f"{prefix}.candidate_profile.{name} is invalid")

    role_match = value.get("role_match")
    hard_result = role_match.get("hard_requirement_result") if isinstance(role_match, dict) else None
    priority = role_match.get("priority") if isinstance(role_match, dict) else None
    match_score = role_match.get("match_score") if isinstance(role_match, dict) else None
    if not isinstance(role_match, dict):
        errors.append(f"{prefix}.role_match must be an object")
    else:
        for collection, allowed_results in (
            ("hard_requirements", _HARD_RESULTS),
            ("preferences", _PROFILE_MATCHES),
        ):
            items = role_match.get(collection)
            if not isinstance(items, list):
                errors.append(f"{prefix}.role_match.{collection} must be a list")
                continue
            for item_index, item in enumerate(items):
                if (
                    not isinstance(item, dict)
                    or not isinstance(item.get("id"), str)
                    or not isinstance(item.get("requirement"), str)
                    or item.get("result") not in allowed_results
                    or not _is_string_list(item.get("evidence"))
                ):
                    errors.append(f"{prefix}.role_match.{collection}[{item_index}] is invalid")
            errors.extend(
                _validate_configured_coverage(
                    items,
                    configured_role=configured_role,
                    selected_role=selected_role,
                    collection=collection,
                    prefix=f"{prefix}.role_match.{collection}",
                )
            )
        if hard_result not in _HARD_RESULTS:
            errors.append(f"{prefix}.role_match.hard_requirement_result is invalid")
        match_score_number = _finite_number(match_score)
        if match_score_number is None or not 0 <= match_score_number <= 100:
            errors.append(f"{prefix}.role_match.match_score must be between 0 and 100")
        if priority not in _PRIORITIES:
            errors.append(f"{prefix}.role_match.priority must be P0-P3")
        if not _is_string_list(role_match.get("priority_reasons")):
            errors.append(f"{prefix}.role_match.priority_reasons must be a text list")
        alternatives = role_match.get("alternative_openings")
        if not isinstance(alternatives, list) or not all(
            isinstance(item, dict)
            and isinstance(item.get("role_id"), str)
            and bool(item["role_id"].strip())
            and isinstance(item.get("name"), str)
            and bool(item["name"].strip())
            and _is_number(item.get("match_score"))
            and 0 <= item["match_score"] <= 100
            and isinstance(item.get("reason"), str)
            and bool(item["reason"].strip())
            for item in alternatives
        ):
            errors.append(f"{prefix}.role_match.alternative_openings is invalid")
        elif isinstance(configured_role.get("openings"), list) and isinstance(selected_role, dict):
            active_openings = {
                opening.get("role_id"): opening
                for opening in configured_role["openings"]
                if isinstance(opening, dict) and opening.get("status") == "active"
            }
            alternative_ids: set[str] = set()
            for alternative_index, alternative in enumerate(alternatives):
                if not isinstance(alternative, dict):
                    continue
                alternative_id = alternative.get("role_id")
                if not isinstance(alternative_id, str):
                    continue
                configured_alternative = active_openings.get(alternative_id)
                if configured_alternative is None or alternative_id == selected_role.get("role_id"):
                    errors.append(
                        f"{prefix}.role_match.alternative_openings[{alternative_index}] "
                        "is not another configured active opening"
                    )
                elif (
                    not isinstance(configured_alternative.get("name"), str)
                    or not configured_alternative["name"].strip()
                ):
                    errors.append(
                        f"{prefix}.role_match.alternative_openings[{alternative_index}] "
                        "references a configured opening with an invalid name"
                    )
                if alternative_id in alternative_ids:
                    errors.append(
                        f"{prefix}.role_match.alternative_openings[{alternative_index}].role_id is duplicated"
                    )
                alternative_ids.add(alternative_id)
        if priority == "P0" and hard_result != "pass":
            errors.append(f"{prefix}.role_match cannot assign P0 unless hard requirements pass")
        hard_items = role_match.get("hard_requirements")
        if isinstance(hard_items, list) and all(isinstance(item, dict) for item in hard_items):
            hard_results = [item.get("result") for item in hard_items]
            expected_hard_result = (
                "fail" if "fail" in hard_results else "unknown" if "unknown" in hard_results else "pass"
            )
            if hard_result != expected_hard_result:
                errors.append(f"{prefix}.role_match.hard_requirement_result does not match its items")
        if hard_result == "fail" and priority != "P3":
            errors.append(f"{prefix}.role_match must assign P3 when a hard requirement fails")
        if hard_result == "unknown" and priority == "P0":
            errors.append(f"{prefix}.role_match cannot assign P0 when a hard requirement is unknown")

    scoring_profile = value.get("scoring_profile")
    if (
        not isinstance(scoring_profile, dict)
        or scoring_profile.get("id") not in _SCORING_PROFILES
        or scoring_profile.get("source") not in {"configured_role", "standard_fallback"}
        or not isinstance(scoring_profile.get("reason"), str)
        or not scoring_profile["reason"].strip()
    ):
        errors.append(f"{prefix}.scoring_profile is invalid")
    expected_profile = selected_role.get("scoring_profile") if isinstance(selected_role, dict) else None
    if isinstance(expected_profile, str):
        if not isinstance(scoring_profile, dict) or scoring_profile.get("id") != expected_profile:
            errors.append(f"{prefix}.scoring_profile.id does not match the configured opening")
        elif scoring_profile.get("source") != "configured_role":
            errors.append(f"{prefix}.scoring_profile.source must equal configured_role")

    weights = value.get("weights_used")
    scores = value.get("resume_scores")
    score_total = 0.0
    weight_total = 0.0
    for name in _SCORE_NAMES:
        weight = weights.get(name) if isinstance(weights, dict) else None
        item = scores.get(name) if isinstance(scores, dict) else None
        item_fields = item if isinstance(item, dict) else {}
        weight_number = _finite_number(weight)
        score_number = _finite_number(item_fields.get("score"))
        maximum_number = _finite_number(item_fields.get("max"))
        if weight_number is None or weight_number < 0:
            errors.append(f"{prefix}.weights_used.{name} must be a non-negative finite number")
        else:
            weight_total += weight_number
        if score_number is None or maximum_number is None or not 0 <= score_number <= maximum_number:
            errors.append(f"{prefix}.resume_scores.{name} has an invalid score range")
            continue
        if weight_number is not None and maximum_number != weight_number:
            errors.append(f"{prefix}.resume_scores.{name}.max must match its weight")
        if not _is_string_list(item_fields.get("evidence")) or not _is_confidence(item_fields.get("confidence")):
            errors.append(f"{prefix}.resume_scores.{name} has invalid evidence or confidence")
        score_total += score_number
    if weight_total != 100:
        errors.append(f"{prefix}.weights_used must sum to 100")
    profile_id = scoring_profile.get("id") if isinstance(scoring_profile, dict) else None
    expected_weights = _PROFILE_WEIGHTS.get(profile_id) if isinstance(profile_id, str) else None
    if expected_weights is not None and weights != expected_weights:
        errors.append(f"{prefix}.weights_used does not match the selected scoring profile")
    total = _finite_number(value.get("total_score"))
    if total is None or total != score_total:
        errors.append(f"{prefix}.total_score must equal the five dimension scores")
    if total is not None and value.get("grade") != _expected_resume_grade(total):
        errors.append(f"{prefix}.grade does not match the formal A-F thresholds")

    capability_model = value.get("capability_model")
    for name in _CAPABILITY_NAMES:
        item = capability_model.get(name) if isinstance(capability_model, dict) else None
        if (
            not isinstance(item, dict)
            or item.get("judgment") not in _JUDGMENTS
            or not _is_string_list(item.get("evidence"))
            or not _is_confidence(item.get("confidence"))
        ):
            errors.append(f"{prefix}.capability_model.{name} is invalid")

    ability_level = value.get("ability_level")
    if not isinstance(ability_level, int) or isinstance(ability_level, bool) or not 1 <= ability_level <= 5:
        errors.append(f"{prefix}.ability_level must be an integer from 1 to 5")
    if not _is_string_list(value.get("ability_level_evidence")):
        errors.append(f"{prefix}.ability_level_evidence must be a text list")
    if not _is_confidence(value.get("overall_confidence")):
        errors.append(f"{prefix}.overall_confidence must be between 0 and 1")
    for name in ("strengths", "risks", "unknowns", "interview_questions"):
        if name == "interview_questions":
            continue
        if not _is_string_list(value.get(name)):
            errors.append(f"{prefix}.{name} must be a text list")
    interview_plan = value.get("interview_plan")
    for name in ("focus_areas", "risk_items", "questions"):
        item = interview_plan.get(name) if isinstance(interview_plan, dict) else None
        if not _is_string_list(item):
            errors.append(f"{prefix}.interview_plan.{name} must be a text list")
    if value.get("model_recommendation") not in {"advance", "hold", "reject"}:
        errors.append(f"{prefix}.model_recommendation is invalid")
    return errors


def _validate_extraction_failure(
    value: dict[str, Any],
    *,
    index: int,
    batch_id: str,
    expected_source: dict[str, Any] | None,
) -> list[str]:
    prefix = f"candidate_assessments[{index}]"
    errors = _privacy_violations(value, prefix)
    allowed_keys = {
        "schema_version",
        "status",
        "batch_id",
        "candidate_id",
        "candidate_name",
        "source",
        "failure",
    }
    unexpected_keys = sorted(set(value) - allowed_keys)
    if unexpected_keys:
        errors.append(f"{prefix} contains unsupported extraction-failure fields")
    if value.get("schema_version") != "2.0":
        errors.append(f"{prefix}.schema_version must equal 2.0")
    if value.get("batch_id") != batch_id:
        errors.append(f"{prefix}.batch_id does not match the workflow batch")
    candidate_id = value.get("candidate_id")
    if not isinstance(candidate_id, str) or _CANDIDATE_ID.fullmatch(candidate_id) is None:
        errors.append(f"{prefix}.candidate_id must be 16 lowercase hexadecimal characters")
    source = value.get("source")
    source_sha = source.get("sha256") if isinstance(source, dict) else None
    if not isinstance(source_sha, str) or _SHA256.fullmatch(source_sha) is None:
        errors.append(f"{prefix}.source.sha256 must be 64 lowercase hexadecimal characters")
    elif isinstance(candidate_id, str) and candidate_id != source_sha[:16]:
        errors.append(f"{prefix}.candidate_id must equal the source hash prefix")
    if not isinstance(source, dict):
        errors.append(f"{prefix}.source must be an object")
    else:
        allowed_source_keys = {
            "name",
            "sha256",
            "format",
            "extraction_mode",
            "extraction_quality",
            "extraction_warnings",
        }
        if set(source) - allowed_source_keys:
            errors.append(f"{prefix}.source contains unsupported fields")
        if not isinstance(source.get("name"), str) or not source["name"].strip():
            errors.append(f"{prefix}.source.name must be non-empty text")
        if source.get("format") != ".pdf":
            errors.append(f"{prefix}.source.format must equal .pdf for isolated OCR failure")
        if source.get("extraction_mode") != "read_pdf_tool":
            errors.append(f"{prefix}.source.extraction_mode must equal read_pdf_tool")
        if source.get("extraction_quality") != "unusable":
            errors.append(f"{prefix}.source.extraction_quality must equal unusable")
        if not _is_string_list(source.get("extraction_warnings")):
            errors.append(f"{prefix}.source.extraction_warnings must be a text list")
        if expected_source is None:
            errors.append(f"{prefix}.source.sha256 is not one of the extracted workflow inputs")
        else:
            for source_key, extracted_key in (
                ("name", "source_name"),
                ("format", "format"),
                ("extraction_mode", "extraction_mode"),
            ):
                if source.get(source_key) != expected_source.get(extracted_key):
                    errors.append(f"{prefix}.source.{source_key} does not match the extracted workflow input")
    if value.get("candidate_name") != "unknown":
        errors.append(f"{prefix}.candidate_name must equal unknown for an extraction failure")
    failure = value.get("failure")
    if (
        not isinstance(failure, dict)
        or failure.get("stage") != "pdf_ocr"
        or failure.get("code") != "pdf_extraction_failed"
        or not isinstance(failure.get("message"), str)
        or not failure["message"].strip()
    ):
        errors.append(f"{prefix}.failure is not a valid isolated PDF/OCR failure")
    elif set(failure) - {"stage", "code", "message"}:
        errors.append(f"{prefix}.failure contains unsupported fields")
    return errors


def run(inputs: dict[str, Any], workspace_root: str | None = None) -> dict[str, Any]:
    """Return an all-or-nothing validation bundle without exposing raw model text."""
    del workspace_root
    batch_id = inputs.get("batch_id")
    assessments = inputs.get("candidate_assessments")
    configured_role = inputs.get("target_role")
    extracted_standards = inputs.get("extracted_standards")
    extracted_resumes = inputs.get("extracted_resumes")
    errors: list[str] = []
    if not isinstance(batch_id, str) or not batch_id.strip():
        errors.append("batch_id must be non-empty text")
        batch_id = ""
    if not isinstance(assessments, list) or not assessments:
        errors.append("candidate_assessments must be a non-empty list")
        assessments = []
    if not isinstance(configured_role, dict) or not isinstance(configured_role.get("role_id"), str):
        errors.append("target_role must be the configured role object")
        configured_role = {}
    expected_sources: dict[str, dict[str, Any]] = {}
    if not isinstance(extracted_resumes, list) or not extracted_resumes:
        errors.append("extracted_resumes must be a non-empty list")
    else:
        for index, extracted_resume in enumerate(extracted_resumes):
            prefix = f"extracted_resumes[{index}]"
            if not isinstance(extracted_resume, dict):
                errors.append(f"{prefix} must be an object")
                continue
            resume_metadata = cast(dict[str, Any], extracted_resume)
            digest = resume_metadata.get("source_sha256")
            if not isinstance(digest, str) or _SHA256.fullmatch(digest) is None:
                errors.append(f"{prefix}.source_sha256 is invalid")
                continue
            if digest in expected_sources:
                errors.append(f"{prefix}.source_sha256 is duplicated")
                continue
            if resume_metadata.get("kind") != "resume":
                errors.append(f"{prefix}.kind must equal resume")
            if resume_metadata.get("format") not in {".pdf", ".docx", ".md", ".txt"}:
                errors.append(f"{prefix}.format is unsupported")
            if resume_metadata.get("extraction_mode") not in {
                "workspace_text",
                "read_pdf_tool",
            }:
                errors.append(f"{prefix}.extraction_mode is invalid")
            source_name = resume_metadata.get("source_name")
            if not isinstance(source_name, str) or not source_name.strip():
                errors.append(f"{prefix}.source_name must be non-empty text")
            expected_sources[digest] = resume_metadata
    assessment_revision, revision_errors = _assessment_revision(configured_role, extracted_standards)
    errors.extend(revision_errors)
    candidate_ids: set[str] = set()
    source_hashes: set[str] = set()
    valid_assessments: list[dict[str, Any]] = []
    failed_candidates: list[dict[str, Any]] = []
    for index, assessment in enumerate(assessments):
        if not isinstance(assessment, dict):
            errors.extend(
                _validate_assessment(
                    assessment,
                    index=index,
                    batch_id=batch_id,
                    configured_role=configured_role,
                    expected_source=None,
                )
            )
            continue
        source = assessment.get("source")
        source_sha = source.get("sha256") if isinstance(source, dict) else None
        expected_source = expected_sources.get(source_sha) if isinstance(source_sha, str) else None
        if assessment.get("status") == "extraction_failed":
            failure_errors = _validate_extraction_failure(
                assessment,
                index=index,
                batch_id=batch_id,
                expected_source=expected_source,
            )
            errors.extend(failure_errors)
            if not failure_errors:
                failed_candidates.append(assessment)
        else:
            assessment_errors = _validate_assessment(
                assessment,
                index=index,
                batch_id=batch_id,
                configured_role=configured_role,
                expected_source=expected_source,
            )
            errors.extend(assessment_errors)
            if not assessment_errors:
                enriched_assessment = _canonicalize_assessment(assessment, configured_role)
                enriched_assessment["assessment_revision"] = assessment_revision
                valid_assessments.append(enriched_assessment)
        candidate_id = assessment.get("candidate_id")
        if isinstance(candidate_id, str):
            if candidate_id in candidate_ids:
                errors.append(f"candidate_assessments[{index}].candidate_id is duplicated")
            candidate_ids.add(candidate_id)
        if isinstance(source_sha, str):
            if source_sha in source_hashes:
                errors.append(f"candidate_assessments[{index}].source.sha256 is duplicated")
            source_hashes.add(source_sha)
    if source_hashes != set(expected_sources):
        errors.append("candidate_assessments must cover every extracted resume source exactly once and no others")
    return {
        "schema_version": "2.0",
        "status": "blocked" if errors else "complete",
        "batch_id": batch_id,
        "assessments": [] if errors else valid_assessments,
        "failed_candidates": failed_candidates,
        "assessment_revision": assessment_revision if _REVISION.fullmatch(assessment_revision) else "",
        "errors": errors,
    }


def _program_outputs(result: dict[str, Any]) -> dict[str, Any]:
    return {
        "validated_candidate_assessments": result,
        "assessment_validation_manifest": {
            "schema_version": "1.0",
            "status": result["status"],
            "batch_id": result["batch_id"],
            "assessment_count": len(result["assessments"]),
            "failed_candidate_count": len(result["failed_candidates"]),
            "assessment_revision": result["assessment_revision"],
            "error_count": len(result["errors"]),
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
    result = run(_load_inputs())
    sys.stdout.write(json.dumps(_program_outputs(result), ensure_ascii=False, sort_keys=True, allow_nan=False))


if __name__ == "__main__":
    main()
