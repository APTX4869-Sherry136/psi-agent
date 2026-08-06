"""Make the workspace-local FusionFlow package importable in repository tests."""

from __future__ import annotations

import sys
from pathlib import Path

WORKFLOW_SKILL_ROOT = Path(__file__).resolve().parents[2] / "examples" / "haitun-workspace" / "skills" / "workflow"
if str(WORKFLOW_SKILL_ROOT) not in sys.path:
    sys.path.insert(0, str(WORKFLOW_SKILL_ROOT))
