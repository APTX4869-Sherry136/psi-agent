"""Contract tests for explicit List-valued foreach sources and outputs."""

from __future__ import annotations

from collections.abc import Mapping

import anyio
import pytest
from fusion_flow.workflow_execution import DispatchContext, ExecutionPlanError, execute_plan, generate_plan
from fusion_flow.workflow_graph import ForeachEdge, StepNode
from fusion_flow.workflow_runner import compile_workflow


def _workflow_source(
    *,
    source_concepts: str = "Artifact<List>",
    output_concepts: str = "Artifact<List>",
    item_concepts: str = "Artifact",
    foreach_assertion: str = "foreach_item(map_item, item) == items;",
) -> str:
    return f"""
const batch: Workflow;
const map_item: Step;
const worker: Agent, Executor;
const items: {source_concepts};
const item: {item_concepts};
const results: {output_concepts};

workflow batch {{
  input_workflow(batch) == [items];
  {foreach_assertion}
  produces(map_item) == [results];
  output_workflow(batch) == [results];
  step_executor(map_item) == worker;
  step_name(map_item) == "Map Item";
  step_instruction(map_item) == "Transform the local item and return one results value.";
}}
"""


def test_foreach_compiles_with_explicit_list_source_and_outputs() -> None:
    graph = compile_workflow(_workflow_source()).graph

    artifacts = {artifact.artifact_id: artifact for artifact in graph.artifacts}
    assert artifacts["items"].is_list is True
    assert artifacts["item"].is_list is False
    assert artifacts["item"].binding_step_id == "map_item"
    assert artifacts["results"].is_list is True
    assert (
        ForeachEdge(
            artifact_id="items",
            step_id="map_item",
            item_binding_id="item",
        )
        in graph.edges
    )
    assert {artifact["artifact_id"]: artifact["is_list"] for artifact in graph.to_dict()["artifacts"]} == {
        "item": False,
        "items": True,
        "results": True,
    }


def test_legacy_flat_list_marker_remains_equivalent() -> None:
    canonical = compile_workflow(_workflow_source()).graph
    legacy = compile_workflow(
        _workflow_source(
            source_concepts="Artifact, List",
            output_concepts="Artifact, List",
        )
    ).graph

    assert legacy == canonical


@pytest.mark.parametrize(
    ("source", "message"),
    [
        (_workflow_source(source_concepts="Artifact"), "foreach source must be declared as Artifact<List>"),
        (_workflow_source(source_concepts="List"), "operator position requires concept 'Artifact'"),
        (_workflow_source(output_concepts="Artifact"), "foreach step outputs must be Artifact<List>"),
        (
            _workflow_source(item_concepts="Artifact<List>"),
            "foreach item binding must be Artifact, not Artifact<List>",
        ),
        (
            _workflow_source(source_concepts="List<Artifact>"),
            "parameterized concepts currently support only Artifact<List>",
        ),
        (
            _workflow_source(source_concepts="Artifact<Artifact>"),
            "parameterized concepts currently support only Artifact<List>",
        ),
        (
            _workflow_source(source_concepts="Artifact<List<Artifact>>"),
            "Artifact<List<T>> element types are not supported yet",
        ),
        (
            _workflow_source(foreach_assertion="foreach(map_item, item) == items;"),
            "Unknown FusionFlow operator 'foreach'",
        ),
        (
            _workflow_source(foreach_assertion="foreach_item(map_item, items) == item;"),
            "foreach item binding must be Artifact, not Artifact<List>",
        ),
    ],
)
def test_foreach_rejects_invalid_collection_contracts(source: str, message: str) -> None:
    with pytest.raises(ValueError, match=message):
        compile_workflow(source)


def test_foreach_collects_outputs_in_source_order() -> None:
    graph = compile_workflow(_workflow_source()).graph
    seen: list[int] = []

    async def dispatch(
        step: StepNode,
        inputs: Mapping[str, object],
        context: DispatchContext,
    ) -> Mapping[str, object]:
        del step, context
        item = inputs["item"]
        assert isinstance(item, int)
        await anyio.sleep({3: 0.03, 1: 0.02, 2: 0.01}[item])
        seen.append(item)
        return {"results": item * 10}

    async def run() -> dict[str, object]:
        return await execute_plan(
            generate_plan(graph),
            graph,
            inputs={"items": [3, 1, 2]},
            dispatch=dispatch,
        )

    assert anyio.run(run) == {"results": [30, 10, 20]}
    assert seen != [3, 1, 2]


def test_foreach_empty_source_produces_empty_lists_without_dispatch() -> None:
    graph = compile_workflow(_workflow_source()).graph
    dispatched = False

    async def dispatch(
        step: StepNode,
        inputs: Mapping[str, object],
        context: DispatchContext,
    ) -> Mapping[str, object]:
        del step, inputs, context
        nonlocal dispatched
        dispatched = True
        return {"results": "unexpected"}

    async def run() -> dict[str, object]:
        return await execute_plan(
            generate_plan(graph),
            graph,
            inputs={"items": []},
            dispatch=dispatch,
        )

    assert anyio.run(run) == {"results": []}
    assert dispatched is False


def test_list_marker_validates_runtime_input_shape() -> None:
    graph = compile_workflow(_workflow_source()).graph

    async def dispatch(
        step: StepNode,
        inputs: Mapping[str, object],
        context: DispatchContext,
    ) -> Mapping[str, object]:
        del step, inputs, context
        raise AssertionError("invalid input must fail before dispatch")

    async def run() -> None:
        await execute_plan(
            generate_plan(graph),
            graph,
            inputs={"items": "not-a-list"},
            dispatch=dispatch,
        )

    with pytest.raises(ExecutionPlanError, match="input Artifact<List> 'items' must contain a List"):
        anyio.run(run)
