from dataclasses import FrozenInstanceError
from enum import StrEnum

import pytest

from risl.evidence_state import EvidenceState
from risl.primitive_criterion_outcome import PrimitiveCriterionOutcome
from risl.primitive_inspection_finding import PrimitiveInspectionFinding
from risl.primitive_inspection_result import PrimitiveInspectionResult
from risl.risl_primitive import RISLPrimitive


class ForeignEnum(StrEnum):
    VALUE = "VALUE"


def make_result(**overrides: object) -> PrimitiveInspectionResult:
    values: dict[str, object] = {
        "inspection_id": "inspection-001",
        "boundary_id": "boundary-001",
        "relation_id": "relation-001",
        "primitive": RISLPrimitive.AGENCY,
        "criterion_id": "criterion-agency-001",
        "evidence_state": EvidenceState.SUFFICIENT,
        "criterion_outcome": PrimitiveCriterionOutcome.SATISFIED,
        "finding": PrimitiveInspectionFinding.PRESERVED,
    }
    values.update(overrides)
    return PrimitiveInspectionResult(**values)  # type: ignore[arg-type]


@pytest.mark.parametrize(
    "field",
    ["inspection_id", "boundary_id", "relation_id", "criterion_id"],
)
@pytest.mark.parametrize(
    "value",
    [None, 1, 1.5, True, [], (), object()],
)
def test_identity_fields_reject_non_strings(
    field: str,
    value: object,
) -> None:
    with pytest.raises(TypeError):
        make_result(**{field: value})


@pytest.mark.parametrize(
    "field",
    ["inspection_id", "boundary_id", "relation_id", "criterion_id"],
)
@pytest.mark.parametrize("value", ["", " ", "\t", "\n"])
def test_identity_fields_reject_blank_strings(
    field: str,
    value: str,
) -> None:
    with pytest.raises(ValueError):
        make_result(**{field: value})


def test_identity_fields_preserve_exact_values() -> None:
    result = make_result(
        inspection_id="  inspection  ",
        boundary_id="  boundary  ",
        relation_id="  relation  ",
        criterion_id="  criterion  ",
    )

    assert result.inspection_id == "  inspection  "
    assert result.boundary_id == "  boundary  "
    assert result.relation_id == "  relation  "
    assert result.criterion_id == "  criterion  "


@pytest.mark.parametrize(
    "value",
    [
        "AGENCY",
        1,
        None,
        ForeignEnum.VALUE,
    ],
)
def test_primitive_requires_risl_primitive(value: object) -> None:
    with pytest.raises(TypeError):
        make_result(primitive=value)


@pytest.mark.parametrize(
    "value",
    [
        "SUFFICIENT",
        1,
        None,
        ForeignEnum.VALUE,
    ],
)
def test_evidence_state_requires_evidence_state(value: object) -> None:
    with pytest.raises(TypeError):
        make_result(evidence_state=value)


@pytest.mark.parametrize(
    "value",
    [
        "SATISFIED",
        1,
        None,
        ForeignEnum.VALUE,
    ],
)
def test_criterion_outcome_requires_exact_enum(value: object) -> None:
    with pytest.raises(TypeError):
        make_result(criterion_outcome=value)


@pytest.mark.parametrize(
    "value",
    [
        "PRESERVED",
        1,
        None,
        ForeignEnum.VALUE,
    ],
)
def test_finding_requires_exact_enum(value: object) -> None:
    with pytest.raises(TypeError):
        make_result(finding=value)


@pytest.mark.parametrize(
    ("criterion_outcome", "finding"),
    [
        (
            PrimitiveCriterionOutcome.SATISFIED,
            PrimitiveInspectionFinding.PRESERVED,
        ),
        (
            PrimitiveCriterionOutcome.NOT_SATISFIED,
            PrimitiveInspectionFinding.COMPROMISED,
        ),
        (
            PrimitiveCriterionOutcome.UNABLE_TO_DETERMINE,
            PrimitiveInspectionFinding.UNABLE_TO_DETERMINE,
        ),
        (
            PrimitiveCriterionOutcome.NOT_APPLICABLE,
            PrimitiveInspectionFinding.NOT_APPLICABLE,
        ),
    ],
)
def test_exact_criterion_finding_pairs_are_valid(
    criterion_outcome: PrimitiveCriterionOutcome,
    finding: PrimitiveInspectionFinding,
) -> None:
    result = make_result(
        criterion_outcome=criterion_outcome,
        finding=finding,
    )

    assert result.criterion_outcome is criterion_outcome
    assert result.finding is finding


@pytest.mark.parametrize(
    ("criterion_outcome", "finding"),
    [
        (
            PrimitiveCriterionOutcome.SATISFIED,
            PrimitiveInspectionFinding.COMPROMISED,
        ),
        (
            PrimitiveCriterionOutcome.SATISFIED,
            PrimitiveInspectionFinding.UNABLE_TO_DETERMINE,
        ),
        (
            PrimitiveCriterionOutcome.NOT_SATISFIED,
            PrimitiveInspectionFinding.PRESERVED,
        ),
        (
            PrimitiveCriterionOutcome.UNABLE_TO_DETERMINE,
            PrimitiveInspectionFinding.PRESERVED,
        ),
        (
            PrimitiveCriterionOutcome.NOT_APPLICABLE,
            PrimitiveInspectionFinding.COMPROMISED,
        ),
    ],
)
def test_mismatched_criterion_finding_pairs_are_invalid(
    criterion_outcome: PrimitiveCriterionOutcome,
    finding: PrimitiveInspectionFinding,
) -> None:
    with pytest.raises(ValueError):
        make_result(
            criterion_outcome=criterion_outcome,
            finding=finding,
        )


@pytest.mark.parametrize(
    ("evidence_state", "criterion_outcome", "finding"),
    [
        (
            EvidenceState.PARTIAL,
            PrimitiveCriterionOutcome.SATISFIED,
            PrimitiveInspectionFinding.PRESERVED,
        ),
        (
            EvidenceState.CONFLICTING,
            PrimitiveCriterionOutcome.NOT_SATISFIED,
            PrimitiveInspectionFinding.COMPROMISED,
        ),
        (
            EvidenceState.SUFFICIENT,
            PrimitiveCriterionOutcome.UNABLE_TO_DETERMINE,
            PrimitiveInspectionFinding.UNABLE_TO_DETERMINE,
        ),
        (
            EvidenceState.UNAVAILABLE,
            PrimitiveCriterionOutcome.NOT_APPLICABLE,
            PrimitiveInspectionFinding.NOT_APPLICABLE,
        ),
    ],
)
def test_evidence_state_does_not_directly_determine_finding(
    evidence_state: EvidenceState,
    criterion_outcome: PrimitiveCriterionOutcome,
    finding: PrimitiveInspectionFinding,
) -> None:
    result = make_result(
        evidence_state=evidence_state,
        criterion_outcome=criterion_outcome,
        finding=finding,
    )

    assert result.evidence_state is evidence_state


def test_result_is_immutable() -> None:
    result = make_result()

    with pytest.raises(FrozenInstanceError):
        result.finding = PrimitiveInspectionFinding.COMPROMISED  # type: ignore[misc]


def test_result_is_hashable() -> None:
    first = make_result()
    second = make_result()

    assert hash(first) == hash(second)


def test_result_uses_full_structural_equality() -> None:
    first = make_result()
    second = make_result()

    assert first == second

    assert first != make_result(inspection_id="inspection-002")
    assert first != make_result(boundary_id="boundary-002")
    assert first != make_result(relation_id="relation-002")
    assert first != make_result(primitive=RISLPrimitive.INTENT)
    assert first != make_result(criterion_id="criterion-002")
    assert first != make_result(evidence_state=EvidenceState.PARTIAL)


def test_inspection_id_alone_does_not_define_equality() -> None:
    first = make_result()
    second = make_result(boundary_id="boundary-002")

    assert first.inspection_id == second.inspection_id
    assert first != second


def test_result_preserves_relation_and_boundary_references() -> None:
    result = make_result(
        relation_id="relation-X",
        boundary_id="boundary-Y",
    )

    assert result.relation_id == "relation-X"
    assert result.boundary_id == "boundary-Y"
