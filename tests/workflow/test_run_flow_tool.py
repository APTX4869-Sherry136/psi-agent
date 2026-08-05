"""Focused contracts for the workspace Workflow runner tool."""

from __future__ import annotations

import os
import sys
from pathlib import Path
from types import ModuleType

import pytest

RUN_FLOW_PATH = Path(__file__).resolve().parents[2] / "examples" / "haitun-workspace" / "tools" / "run_flow.py"


@pytest.fixture(scope="module")
def run_flow_tool() -> ModuleType:
    module = ModuleType("haitun_run_flow_tool_test")
    module.__file__ = str(RUN_FLOW_PATH)
    original_sys_path = sys.path.copy()
    sys.modules[module.__name__] = module
    try:
        source = RUN_FLOW_PATH.read_text(encoding="utf-8")
        exec(compile(source, str(RUN_FLOW_PATH), "exec"), module.__dict__)
    finally:
        sys.path[:] = original_sys_path
        sys.modules.pop(module.__name__, None)
    return module


def test_program_runtime_guidance_covers_windows_and_posix(run_flow_tool: ModuleType) -> None:
    guidance = run_flow_tool._PROGRAM_RUNTIME_GUIDANCE

    assert set(guidance) == {"nt", "posix"}
    assert "runtime='python'" in guidance["nt"]
    assert "do not select python3" in guidance["nt"]
    assert "runtime='python3'" in guidance["posix"]


def test_program_prompt_selects_guidance_for_host_os(run_flow_tool: ModuleType) -> None:
    guidance_key = "nt" if os.name == "nt" else "posix"

    assert run_flow_tool._PROGRAM_SYSTEM_PROMPT.endswith(run_flow_tool._PROGRAM_RUNTIME_GUIDANCE[guidance_key])
