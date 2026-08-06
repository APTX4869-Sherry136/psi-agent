"""Focused contracts for the workspace Workflow runner tool."""

from __future__ import annotations

import os
from types import ModuleType

import pytest


def test_program_runtime_guidance_covers_windows_and_posix(run_flow_tool: ModuleType) -> None:
    guidance = run_flow_tool._PROGRAM_RUNTIME_GUIDANCE

    assert set(guidance) == {"nt", "posix"}
    assert "runtime='python'" in guidance["nt"]
    assert "do not select python3" in guidance["nt"]
    assert "runtime='python3'" in guidance["posix"]


@pytest.mark.parametrize(
    ("os_name", "guidance_key"),
    [("nt", "nt"), ("posix", "posix")],
)
def test_program_runtime_guidance_selects_host_family(
    run_flow_tool: ModuleType,
    os_name: str,
    guidance_key: str,
) -> None:
    assert run_flow_tool._program_runtime_guidance(os_name) == run_flow_tool._PROGRAM_RUNTIME_GUIDANCE[guidance_key]


def test_program_prompt_uses_active_host_guidance(run_flow_tool: ModuleType) -> None:
    expected = run_flow_tool._program_runtime_guidance(os.name)

    assert run_flow_tool._PROGRAM_SYSTEM_PROMPT.endswith(expected)
