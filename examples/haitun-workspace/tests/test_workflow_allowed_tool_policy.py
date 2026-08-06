"""Workflow Agent tool allowlist contracts on the current workspace runtime."""

from __future__ import annotations

import importlib
import importlib.util
import sys
from pathlib import Path
from typing import Any, cast

import pytest

from psi_agent.session.runtime_context import path_scope
from psi_agent.session.tool_registry import FileEntry, ToolFunction, ToolRegistry

WORKSPACE_ROOT = Path(__file__).resolve().parents[1]
TOOLS_DIR = WORKSPACE_ROOT / "tools"
SKILL_DIR = WORKSPACE_ROOT / "skills" / "workflow"
for import_dir in (TOOLS_DIR, SKILL_DIR):
    if str(import_dir) not in sys.path:
        sys.path.insert(0, str(import_dir))


def _load_run_flow() -> Any:
    path = TOOLS_DIR / "run_flow.py"
    spec = importlib.util.spec_from_file_location("workflow_allowed_tool_run_flow", path)
    assert spec is not None and spec.loader is not None
    module = importlib.util.module_from_spec(spec)
    sys.modules[spec.name] = module
    spec.loader.exec_module(module)
    return cast(Any, module)


run_flow_tool = _load_run_flow()
run_workflow = cast(Any, importlib.import_module("fusion_flow.workflow_runner"))


def _tool_registry(*functions: Any) -> ToolRegistry:
    metadata = {function.__name__: ToolFunction.from_callable(function) for function in functions}
    return ToolRegistry(
        files={
            "__test__": FileEntry(
                file_hash="",
                tools=metadata,
                funcs={function.__name__: function for function in functions},
            )
        }
    )


def _agent_workflow(configuration: str = "") -> str:
    return f"""
const dispatch: Workflow;
const dispatch_step: Step;
const worker: Agent;
const read: Tool;
const write: Tool;
const request: Artifact;
const result: Artifact;

workflow dispatch {{
    input_workflow(dispatch) == [request];
    output_workflow(dispatch) == [result];
    {configuration}
    step_name(dispatch_step) == "Dispatch";
    step_instruction(dispatch_step) == "Do the work.";
    step_executor(dispatch_step) == worker;
    consumes(dispatch_step) == [request];
    produces(dispatch_step) == [result];
}}
"""


def test_compile_workflow_keeps_exact_positive_allowlist() -> None:
    compiled = run_workflow.compile_workflow(
        _agent_workflow(
            """
            allowed_tool(worker, write);
            allowed_tool(worker, read) == True;
            """
        )
    )

    assert compiled.agent_configs["worker"].tools == ("write", "read")


def test_agent_step_defaults_to_no_workspace_tools() -> None:
    async def read(file_path: str) -> str:
        return file_path

    selected = run_flow_tool._select_agent_tools(
        _tool_registry(read),
        (),
        executor_id="worker",
    )

    assert selected.tools == {}
    assert selected.get("read") is None


def test_agent_step_exposes_only_declared_tools() -> None:
    async def read(file_path: str) -> str:
        return file_path

    async def write(file_path: str, content: str) -> str:
        return f"{file_path}:{content}"

    selected = run_flow_tool._select_agent_tools(
        _tool_registry(read, write),
        ("read",),
        executor_id="worker",
    )

    assert set(selected.tools) == {"read"}
    assert selected.get("read") is read
    assert selected.get("write") is None


@pytest.mark.parametrize(
    "tool_name",
    ["clarify", "flow_run", "run_flow", "run_flow_resume", "submit_step_result"],
)
def test_agent_step_rejects_reserved_tool(tool_name: str) -> None:
    with pytest.raises(run_flow_tool.ExecutionPlanError, match="cannot expose reserved tools"):
        run_flow_tool._select_agent_tools(
            ToolRegistry(),
            (tool_name,),
            executor_id="worker",
        )


def test_agent_step_rejects_metadata_without_callable() -> None:
    async def read(file_path: str) -> str:
        return file_path

    metadata_only = ToolRegistry(
        files={
            "__test__": FileEntry(
                file_hash="",
                tools={"read": ToolFunction.from_callable(read)},
                funcs={},
            )
        }
    )

    with pytest.raises(run_flow_tool.ExecutionPlanError, match="unavailable tools"):
        run_flow_tool._select_agent_tools(
            metadata_only,
            ("read",),
            executor_id="worker",
        )


@pytest.mark.anyio
async def test_empty_allowlist_preflight_does_not_load_workspace_tools(
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    async def load_step_tools() -> ToolRegistry:
        pytest.fail("workspace tools loaded for an empty Agent allowlist")
        raise AssertionError("pytest.fail returned")

    monkeypatch.setattr(run_flow_tool, "_load_step_tools", load_step_tools)
    compiled = run_workflow.compile_workflow(_agent_workflow())

    assert await run_flow_tool._preflight_agent_step_tools(compiled) is None


@pytest.mark.anyio
async def test_invalid_allowlist_fails_before_artifact_store_creation(
    tmp_path: Path,
    monkeypatch: pytest.MonkeyPatch,
) -> None:
    flows = tmp_path / "flows"
    flows.mkdir()
    (flows / "invalid.workflow").write_text(
        _agent_workflow("allowed_tool(worker, read);"),
        encoding="utf-8",
    )

    async def load_step_tools() -> ToolRegistry:
        return ToolRegistry()

    async def new_artifact_store(flow_path: str) -> Any:
        pytest.fail(f"artifact store created for {flow_path!r}")

    monkeypatch.setattr(run_flow_tool, "_load_step_tools", load_step_tools)
    monkeypatch.setattr(run_flow_tool, "_new_artifact_store", new_artifact_store)
    monkeypatch.setattr(run_flow_tool, "current_tool_ai_socket", lambda: "http://ai.example")

    with (
        path_scope(workspace=str(tmp_path), agent=str(WORKSPACE_ROOT)),
        pytest.raises(run_flow_tool.ExecutionPlanError, match="unavailable tools"),
    ):
        await run_flow_tool.run_flow("flows/invalid.workflow", '{"request": "go"}')

    assert not (flows / "runs").exists()
