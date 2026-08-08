from dataclasses import FrozenInstanceError

import pytest

from risl.evidence_state import EvidenceState
from risl.primitive_criterion_outcome import PrimitiveCriterionOutcome
from risl.primitive_inspection_collection import PrimitiveInspectionCollection
from risl.primitive_inspection_finding import PrimitiveInspectionFinding
from risl.primitive_inspection_result import PrimitiveInspectionResult
from risl.risl_primitive import RISLPrimitive


def make_result(**overrides: object) -> PrimitiveInspectionResult:
    values: dict[str, object] = {
        "inspection_id": "inspection-001",
        "boundary_id": "boundary-001",
        "relation_id": "relation-001",
        "primitive": RISLPrimitive.AGENCY,
        "criterion_id": "criterion-001",
        "evidence_state": EvidenceState.SUFFICIENT,
        "criterion_outcome": PrimitiveCriterionOutcome.SATISFIED,
        "finding": PrimitiveInspectionFinding.PRESERVED,
    }
    values.update(overrides)
    return PrimitiveInspectionResult(**values)  # type: ignore[arg-type]


def make_collection(**overrides: object) -> PrimitiveInspectionCollection:
    values: dict[str, object] = {
        "collection_id": "collection-001",
        "boundary_id": "boundary-001",
        "relation_id": "relation-001",
        "results": (make_result(),),
    }
    values.update(overrides)
    return PrimitiveInspectionCollection(**values)  # type: ignore[arg-type]


@pytest.mark.parametrize(
    "field",
    ["collection_id", "boundary_id", "relation_id"],
)
@pytest.mark.parametrize(
    "value",
    [None, 1, 1.5, True, [], (), object()],
)
def test_required_string_fields_reject_non_strings(
    field: str,
    value: object,
) -> None:
    with pytest.raises(TypeError):
        make_collection(**{field: value})


@pytest.mark.parametrize(
    "field",
    ["collection_id", "boundary_id", "relation_id"],
)
@pytest.mark.parametrize("value", ["", " ", "\t", "\n"])
def test_required_string_fields_reject_blank_strings(
    field: str,
    value: str,
) -> None:
    with pytest.raises(ValueError):
        make_collection(**{field: value})


def test_required_strings_preserve_exact_values() -> None:
    result = make_result(
        boundary_id="  boundary  ",
        relation_id="  relation  ",
    )

    collection = make_collection(
        collection_id="  collection  ",
        boundary_id="  boundary  ",
        relation_id="  relation  ",
        results=(result,),
    )

    assert collection.collection_id == "  collection  "
    assert collection.boundary_id == "  boundary  "
    assert collection.relation_id == "  relation  "


@pytest.mark.parametrize(
    "value",
    [
        [make_result()],
        {make_result()},
        frozenset({make_result()}),
        {"result": make_result()},
        "result",
    ],
)
def test_results_requires_tuple(value: object) -> None:
    with pytest.raises(TypeError):
        make_collection(results=value)


def test_results_rejects_generator() -> None:
    value = (item for item in (make_result(),))

    with pytest.raises(TypeError):
        make_collection(results=value)


def test_results_rejects_empty_tuple() -> None:
    with pytest.raises(ValueError):
        make_collection(results=())


@pytest.mark.parametrize(
    "value",
    [
        None,
        "result",
        {"inspection_id": "inspection-001"},
        ("raw", "tuple"),
        1,
        object(),
    ],
)
def test_results_rejects_non_result_members(value: object) -> None:
    with pytest.raises(TypeError):
        make_collection(results=(value,))


def test_one_result_is_valid() -> None:
    result = make_result()
    collection = make_collection(results=(result,))

    assert collection.results == (result,)


def test_multiple_results_are_valid() -> None:
    first = make_result()
    second = make_result(
        inspection_id="inspection-002",
        primitive=RISLPrimitive.INTENT,
        criterion_id="criterion-002",
    )

    collection = make_collection(results=(first, second))

    assert collection.results == (first, second)


def test_exact_same_result_object_cannot_appear_twice() -> None:
    result = make_result()

    with pytest.raises(ValueError):
        make_collection(results=(result, result))


def test_structurally_equal_results_cannot_appear_twice() -> None:
    first = make_result()
    second = make_result()

    assert first == second

    with pytest.raises(ValueError):
        make_collection(results=(first, second))


def test_multiple_results_for_same_primitive_are_allowed() -> None:
    first = make_result(
        inspection_id="inspection-001",
        criterion_id="criterion-A",
    )
    second = make_result(
        inspection_id="inspection-002",
        criterion_id="criterion-B",
        evidence_state=EvidenceState.PARTIAL,
    )

    collection = make_collection(results=(first, second))

    assert first.primitive is RISLPrimitive.AGENCY
    assert second.primitive is RISLPrimitive.AGENCY
    assert collection.results == (first, second)


def test_multiple_results_for_same_criterion_are_allowed() -> None:
    first = make_result(
        inspection_id="inspection-001",
        primitive=RISLPrimitive.AGENCY,
        criterion_id="criterion-shared",
    )
    second = make_result(
        inspection_id="inspection-002",
        primitive=RISLPrimitive.INTENT,
        criterion_id="criterion-shared",
    )

    collection = make_collection(results=(first, second))

    assert collection.results == (first, second)


def test_same_primitive_and_criterion_with_different_results_are_allowed() -> None:
    first = make_result(
        inspection_id="inspection-001",
        criterion_id="criterion-shared",
        evidence_state=EvidenceState.SUFFICIENT,
        criterion_outcome=PrimitiveCriterionOutcome.SATISFIED,
        finding=PrimitiveInspectionFinding.PRESERVED,
    )
    second = make_result(
        inspection_id="inspection-002",
        criterion_id="criterion-shared",
        evidence_state=EvidenceState.CONFLICTING,
        criterion_outcome=PrimitiveCriterionOutcome.NOT_SATISFIED,
        finding=PrimitiveInspectionFinding.COMPROMISED,
    )

    collection = make_collection(results=(first, second))

    assert collection.results == (first, second)


def test_conflicting_findings_are_preserved() -> None:
    preserved = make_result(
        inspection_id="inspection-001",
        criterion_id="criterion-shared",
        criterion_outcome=PrimitiveCriterionOutcome.SATISFIED,
        finding=PrimitiveInspectionFinding.PRESERVED,
    )
    compromised = make_result(
        inspection_id="inspection-002",
        criterion_id="criterion-shared",
        criterion_outcome=PrimitiveCriterionOutcome.NOT_SATISFIED,
        finding=PrimitiveInspectionFinding.COMPROMISED,
    )

    collection = make_collection(results=(preserved, compromised))

    assert collection.results[0].finding is PrimitiveInspectionFinding.PRESERVED
    assert (
        collection.results[1].finding
        is PrimitiveInspectionFinding.COMPROMISED
    )


def test_not_applicable_is_preserved() -> None:
    result = make_result(
        criterion_outcome=PrimitiveCriterionOutcome.NOT_APPLICABLE,
        finding=PrimitiveInspectionFinding.NOT_APPLICABLE,
    )

    collection = make_collection(results=(result,))

    assert (
        collection.results[0].finding
        is PrimitiveInspectionFinding.NOT_APPLICABLE
    )


def test_unable_to_determine_can_coexist_with_determinate_result() -> None:
    unknown = make_result(
        inspection_id="inspection-001",
        criterion_id="criterion-A",
        criterion_outcome=PrimitiveCriterionOutcome.UNABLE_TO_DETERMINE,
        finding=PrimitiveInspectionFinding.UNABLE_TO_DETERMINE,
    )
    preserved = make_result(
        inspection_id="inspection-002",
        primitive=RISLPrimitive.INTENT,
        criterion_id="criterion-B",
        criterion_outcome=PrimitiveCriterionOutcome.SATISFIED,
        finding=PrimitiveInspectionFinding.PRESERVED,
    )

    collection = make_collection(results=(unknown, preserved))

    assert collection.results == (unknown, preserved)


def test_cross_relation_result_is_invalid() -> None:
    result = make_result(relation_id="relation-other")

    with pytest.raises(ValueError):
        make_collection(results=(result,))


def test_cross_boundary_result_is_invalid() -> None:
    result = make_result(boundary_id="boundary-other")

    with pytest.raises(ValueError):
        make_collection(results=(result,))


def test_result_order_is_preserved() -> None:
    first = make_result(
        inspection_id="inspection-001",
        criterion_id="criterion-A",
    )
    second = make_result(
        inspection_id="inspection-002",
        primitive=RISLPrimitive.INTENT,
        criterion_id="criterion-B",
    )

    collection = make_collection(results=(second, first))

    assert collection.results == (second, first)


def test_result_order_is_structurally_significant() -> None:
    first = make_result(
        inspection_id="inspection-001",
        criterion_id="criterion-A",
    )
    second = make_result(
        inspection_id="inspection-002",
        primitive=RISLPrimitive.INTENT,
        criterion_id="criterion-B",
    )

    collection_one = make_collection(results=(first, second))
    collection_two = make_collection(results=(second, first))

    assert collection_one != collection_two


def test_collection_is_immutable() -> None:
    collection = make_collection()

    with pytest.raises(FrozenInstanceError):
        collection.collection_id = "changed"  # type: ignore[misc]


def test_results_cannot_be_reassigned() -> None:
    collection = make_collection()

    with pytest.raises(FrozenInstanceError):
        collection.results = (make_result(),)  # type: ignore[misc]


def test_collection_uses_full_structural_equality() -> None:
    first = make_collection()
    second = make_collection()

    assert first == second

    assert first != make_collection(collection_id="collection-002")

    different_boundary_result = make_result(boundary_id="boundary-002")
    assert first != make_collection(
        boundary_id="boundary-002",
        results=(different_boundary_result,),
    )

    different_relation_result = make_result(relation_id="relation-002")
    assert first != make_collection(
        relation_id="relation-002",
        results=(different_relation_result,),
    )

    additional_result = make_result(
        inspection_id="inspection-002",
        primitive=RISLPrimitive.INTENT,
        criterion_id="criterion-002",
    )
    assert first != make_collection(
        results=(make_result(), additional_result),
    )


def test_collection_id_alone_does_not_define_equality() -> None:
    first = make_collection()

    different_result = make_result(
        inspection_id="inspection-002",
        primitive=RISLPrimitive.INTENT,
        criterion_id="criterion-002",
    )
    second = make_collection(
        collection_id=first.collection_id,
        results=(different_result,),
    )

    assert first.collection_id == second.collection_id
    assert first != second


def test_equivalent_collections_have_equal_hashes() -> None:
    first = make_collection()
    second = make_collection()

    assert hash(first) == hash(second)


def test_collection_does_not_expose_aggregate_fields() -> None:
    collection = make_collection()

    forbidden = (
        "score",
        "weighted_score",
        "average",
        "majority",
        "net_integrity",
        "dominant_finding",
        "aggregate_status",
        "has_conflict",
        "complete",
        "completeness_status",
        "coverage_percentage",
        "primitive_count",
        "expected_count",
    )

    for name in forbidden:
        assert not hasattr(collection, name)
