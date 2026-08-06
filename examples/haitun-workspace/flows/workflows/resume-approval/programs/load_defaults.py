"""Load local standards, one configured role requirement, and Feishu destinations."""

from __future__ import annotations

import json
import os
import secrets
import sys
from datetime import datetime, timedelta, timezone
from typing import Any

_SUPPORTED_STANDARD_SUFFIXES = frozenset({".docx", ".md", ".pdf", ".txt"})
_REQUIRED_FEISHU_KEYS = (
    "app_token",
    "base_url",
    "talent_pool_table_id",
    "interview_table_id",
    "user_key",
    "identity",
)


def _inside(child: str, parent: str) -> bool:
    try:
        return os.path.commonpath((child, parent)) == parent
    except ValueError:
        return False


def _load_inputs() -> dict[str, Any]:
    payload = json.load(sys.stdin)
    if not isinstance(payload, dict):
        raise TypeError("Program stdin must be a JSON object")
    inputs = payload.get("inputs")
    if not isinstance(inputs, dict) or not isinstance(inputs.get("resume_files"), list):
        raise TypeError("Program inputs must contain resume_files as a list")
    if not inputs["resume_files"]:
        raise ValueError("At least one resume file is required")
    return inputs


def _load_json_file(workspace_root: str, relative_path: str) -> Any:
    path = os.path.realpath(os.path.join(workspace_root, relative_path))
    if not _inside(path, workspace_root) or not os.path.isfile(path):
        raise FileNotFoundError(f"Required local configuration is missing: {relative_path}")
    with open(path, encoding="utf-8") as source:
        return json.load(source)


def _standard_files(workspace_root: str, relative_dir: str) -> list[dict[str, str]]:
    standards_dir = os.path.realpath(os.path.join(workspace_root, relative_dir))
    if not _inside(standards_dir, workspace_root) or not os.path.isdir(standards_dir):
        raise FileNotFoundError(f"Scoring-standard directory does not exist: {relative_dir}")
    files: list[dict[str, str]] = []
    for name in sorted(os.listdir(standards_dir)):
        absolute = os.path.realpath(os.path.join(standards_dir, name))
        suffix = os.path.splitext(name)[1].lower()
        if _inside(absolute, standards_dir) and os.path.isfile(absolute) and suffix in _SUPPORTED_STANDARD_SUFFIXES:
            files.append(
                {
                    "path": os.path.relpath(absolute, workspace_root).replace(os.sep, "/"),
                    "name": name,
                }
            )
    if not files:
        raise ValueError(f"No supported scoring-standard files found in {relative_dir}")
    return files


def _select_role(payload: Any, role_id: str) -> dict[str, Any]:
    if not isinstance(payload, dict) or not isinstance(payload.get("roles"), list):
        raise TypeError("role requirements must contain a roles list")
    matches = [role for role in payload["roles"] if isinstance(role, dict) and role.get("role_id") == role_id]
    if len(matches) != 1:
        raise ValueError(f"default_role_id must match exactly one role: {role_id}")
    role = matches[0]
    if role.get("status") != "active":
        raise ValueError(f"Configured role is not active: {role_id}")
    for key in ("role_id", "name", "location", "hard_requirements", "preferences"):
        if key not in role:
            raise ValueError(f"Role {role_id} is missing required field: {key}")
    enriched_role = dict(role)
    openings = role.get("openings")
    if isinstance(openings, list):
        enriched_openings: list[Any] = []
        for opening in openings:
            if not isinstance(opening, dict):
                enriched_openings.append(opening)
                continue
            opening_id = opening.get("role_id")
            enriched_opening = dict(opening)
            if isinstance(opening_id, str) and opening_id.strip():
                for source_name, output_name, item_name in (
                    ("requirements", "requirement_items", "requirement"),
                    ("preferences", "preference_items", "preference"),
                ):
                    configured_items = opening.get(source_name)
                    if isinstance(configured_items, list) and all(
                        isinstance(item, str) and item.strip() for item in configured_items
                    ):
                        enriched_opening[output_name] = [
                            {
                                "id": f"opening:{opening_id}:{item_name}:{index}",
                                "description": item,
                            }
                            for index, item in enumerate(configured_items, start=1)
                        ]
            enriched_openings.append(enriched_opening)
        enriched_role["openings"] = enriched_openings
    return enriched_role


def run(inputs: dict[str, Any], workspace_root: str | None = None) -> dict[str, Any]:
    del inputs
    resolved_workspace = os.path.realpath(workspace_root if workspace_root is not None else os.getcwd())
    bundle_dir = "flows/workflows/resume-approval"
    defaults = _load_json_file(resolved_workspace, f"{bundle_dir}/resume-approval.defaults.json")
    if not isinstance(defaults, dict):
        raise TypeError("resume-approval.defaults.json must be an object")
    if defaults.get("schema_version") != "3.0":
        raise ValueError("resume-approval.defaults.json schema_version must equal 3.0")

    standard_dir = defaults.get("standard_directory")
    role_file = defaults.get("role_requirements_file")
    role_id = defaults.get("default_role_id")
    if not all(isinstance(item, str) and item.strip() for item in (standard_dir, role_file, role_id)):
        raise ValueError("standard_directory, role_requirements_file, and default_role_id must be non-empty text")
    role_payload = _load_json_file(resolved_workspace, role_file)
    if not isinstance(role_payload, dict) or role_payload.get("schema_version") != "2.0":
        raise ValueError("role-requirements.json schema_version must equal 2.0")
    target_role = _select_role(role_payload, role_id)

    feishu_config = defaults.get("feishu_config")
    if not isinstance(feishu_config, dict):
        raise TypeError("feishu_config must be an object")
    missing = [
        key
        for key in _REQUIRED_FEISHU_KEYS
        if not isinstance(feishu_config.get(key), str)
        or not feishu_config[key].strip()
        or "replace-me" in feishu_config[key].lower()
    ]
    if missing:
        raise ValueError(f"feishu_config is missing required values: {', '.join(missing)}")

    prefix = defaults.get("batch_prefix", "resume")
    if not isinstance(prefix, str) or not prefix.strip():
        raise ValueError("batch_prefix must be non-empty text")
    china_standard_time = timezone(timedelta(hours=8))
    timestamp = datetime.now(china_standard_time).strftime("%Y%m%d-%H%M%S")
    batch_id = f"{prefix.strip()}-{timestamp}-{secrets.token_hex(3)}"
    return {
        "standard_files": _standard_files(resolved_workspace, standard_dir),
        "target_role": target_role,
        "batch_id": batch_id,
        "feishu_config": feishu_config,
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
