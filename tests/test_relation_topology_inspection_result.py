from dataclasses import FrozenInstanceError
from enum import StrEnum

import pytest

from risl.relation_topology_inspection_result import (
    RelationTopologyInspectionResult,
)
from risl.topology_criterion_outcome import TopologyCriterionOutcome


class ForeignOutcome(StrEnum):
    SATISFIED = "SATISFIED"


def make_result(**overrides: object) -> RelationTopologyInspectionResult:
    values: dict[str, object] = {
        "topology_inspection_id": "topology-inspection-001",
        "collection_id": "collection-001",
        "boundary_id": "boundary-001",
        "relation_id": "relation-001",
        "topology_criterion_id": "topology-criterion-001",
        "outcome": TopologyCriterionOutcome.SATISFIED,
    }
    values.update(overrides)
    return RelationTopologyInspectionResult(**values)  # type: ignore[arg-type]


@pytest.mark.parametrize(
    "field",
    [
        "topology_inspection_id",
        "collection_id",
        "boundary_id",
        "relation_id",
        "topology_criterion_id",
    ],
)
@pytest.mark.parametrize(
    "value",
    [None, 1, 1.5, True, [], (), {}, object()],
)
def test_required_string_fields_reject_non_strings(
    field: str,
    value: object,
) -> None:
    with pytest.raises(TypeError):
        make_result(**{field: value})


@pytest.mark.parametrize(
    "field",
    [
        "topology_inspection_id",
        "collection_id",
        "boundary_id",
        "relation_id",
        "topology_criterion_id",
    ],
)
@pytest.mark.parametrize("value", ["", " ", "\t", "\n"])
def test_required_string_fields_reject_blank_strings(
    field: str,
    value: str,
) -> None:
    with pytest.raises(ValueError):
        make_result(**{field: value})


def test_required_strings_preserve_exact_values() -> None:
    result = make_result(
        topology_inspection_id="  topology-inspection  ",
        collection_id="  collection  ",
        boundary_id="  boundary  ",
        relation_id="  relation  ",
        topology_criterion_id="  topology-criterion  ",
    )

    assert result.topology_inspection_id == "  topology-inspection  "
    assert result.collection_id == "  collection  "
    assert result.boundary_id == "  boundary  "
    assert result.relation_id == "  relation  "
    assert result.topology_criterion_id == "  topology-criterion  "


@pytest.mark.parametrize(
    "value",
    [
        "SATISFIED",
        1,
        None,
        ForeignOutcome.SATISFIED,
        object(),
    ],
)
def test_outcome_requires_topology_criterion_outcome(
    value: object,
) -> None:
    with pytest.raises(TypeError):
        make_result(outcome=value)


@pytest.mark.parametrize(
    "outcome",
    list(TopologyCriterionOutcome),
)
def test_all_frozen_outcomes_are_valid(
    outcome: TopologyCriterionOutcome,
) -> None:
    result = make_result(outcome=outcome)
    assert result.outcome is outcome


def test_result_is_immutable() -> None:
    result = make_result()

    with pytest.raises(FrozenInstanceError):
        result.outcome = TopologyCriterionOutcome.NOT_SATISFIED  # type: ignore[misc]


def test_result_uses_full_structural_equality() -> None:
    first = make_result()
    second = make_result()

    assert first == second

    assert first != make_result(
        topology_inspection_id="topology-inspection-002"
    )
    assert first != make_result(collection_id="collection-002")
    assert first != make_result(boundary_id="boundary-002")
    assert first != make_result(relation_id="relation-002")
    assert first != make_result(
        topology_criterion_id="topology-criterion-002"
    )
    assert first != make_result(
        outcome=TopologyCriterionOutcome.NOT_SATISFIED
    )


def test_topology_inspection_id_alone_does_not_define_equality() -> None:
    first = make_result()
    second = make_result(
        topology_inspection_id=first.topology_inspection_id,
        collection_id="collection-002",
    )

    assert first.topology_inspection_id == second.topology_inspection_id
    assert first != second


def test_equivalent_results_have_equal_hashes() -> None:
    first = make_result()
    second = make_result()

    assert hash(first) == hash(second)


def test_result_does_not_expose_forbidden_fields() -> None:
    result = make_result()

    forbidden = (
        "topology_state",
        "topology_label",
        "stable",
        "strained",
        "asymmetric",
        "symmetric",
        "transforming",
        "separating",
        "ruptured",
        "severity",
        "score",
        "aggregate_status",
        "action_required",
        "has_conflict",
        "previous_boundary_id",
        "next_boundary_id",
        "prior_collection_id",
        "later_collection_id",
    )

    for name in forbidden:
        assert not hasattr(result, name)


def test_result_does_not_expose_evaluator_methods() -> None:
    result = make_result()

    forbidden = (
        "evaluate",
        "inspect",
        "classify",
        "derive_outcome",
        "infer_topology",
    )

    for name in forbidden:
        assert not hasattr(result, name)
