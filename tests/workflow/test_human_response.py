"""Contract tests for Human Step response parsing and output binding."""

from __future__ import annotations

import json

from types import ModuleType

import pytest
from fusion_flow.job_store import HumanRequestSpec


def test_human_response_parser_accepts_plain_text_without_weakening_structured_json(
    run_flow_tool: ModuleType,
) -> None:
    assert run_flow_tool._parse_human_response("已完成初审") == "已完成初审"
    assert run_flow_tool._parse_human_response('"已完成初审"') == "已完成初审"
    assert run_flow_tool._parse_human_response('{"decision":"通过"}') == {"decision": "通过"}
    assert run_flow_tool._parse_human_response("true") is True
    assert run_flow_tool._parse_human_response("null") is None
    assert run_flow_tool._parse_human_response("123") == 123

    invalid_responses = (
        "",
        "   ",
        '{"decision":',
        '["通过"',
        '"未闭合',
        "NaN",
        "Infinity",
        "-Infinity",
    )
    for invalid_response in invalid_responses:
        with pytest.raises(ValueError, match="valid JSON or non-empty plain text"):
            run_flow_tool._parse_human_response(invalid_response)


def test_json_encoded_text_preserves_json_looking_option_labels(run_flow_tool: ModuleType) -> None:
    labels = (
        "true",
        "null",
        "123",
        "[N/A]",
        "{draft}",
        '"quoted"',
        "NaN",
        "Infinity",
        "-Infinity",
    )
    for label in labels:
        encoded = json.dumps(label, ensure_ascii=False)
        parsed = run_flow_tool._parse_human_response(encoded)
        assert type(parsed) is str
        assert parsed == label


def test_plain_text_does_not_weaken_multiple_output_mapping(run_flow_tool: ModuleType) -> None:
    request = HumanRequestSpec.create(
        step_id="approval",
        question="Approve?",
        output_artifact_ids=("decision", "comment"),
    )

    with pytest.raises(ValueError, match="must receive a JSON object keyed by artifact ID"):
        run_flow_tool._human_response_outputs(
            request,
            run_flow_tool._parse_human_response("通过"),
        )
    with pytest.raises(ValueError, match="outputs must match exactly"):
        run_flow_tool._human_response_outputs(request, {"decision": "通过"})

    assert run_flow_tool._human_response_outputs(
        request,
        {"decision": "通过", "comment": ""},
    ) == {"decision": "通过", "comment": ""}
