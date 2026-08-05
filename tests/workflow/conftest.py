"""Make the workspace-local FusionFlow package importable in repository tests."""

from __future__ import annotations

import sys
from pathlib import Path
from types import ModuleType

import pytest

WORKFLOW_SKILL_ROOT = Path(__file__).resolve().parents[2] / "examples" / "haitun-workspace" / "skills" / "workflow"
if str(WORKFLOW_SKILL_ROOT) not in sys.path:
    sys.path.insert(0, str(WORKFLOW_SKILL_ROOT))


@pytest.fixture(scope="session")
def run_flow_tool() -> ModuleType:
    """Load the workspace runner without timestamp-based bytecode caching."""

    path = Path(__file__).resolve().parents[2] / "examples" / "haitun-workspace" / "tools" / "run_flow.py"
    module = ModuleType("_workflow_run_flow_tool")
    module.__file__ = str(path)
    sys.modules[module.__name__] = module
    source = path.read_text(encoding="utf-8")
    exec(compile(source, str(path), "exec"), module.__dict__)
    return module
