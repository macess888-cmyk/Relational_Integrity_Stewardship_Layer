from enum import StrEnum

from risl.primitive_criterion_outcome import PrimitiveCriterionOutcome


def test_criterion_outcome_is_str_enum() -> None:
    assert issubclass(PrimitiveCriterionOutcome, StrEnum)


def test_criterion_outcome_has_exact_members() -> None:
    assert list(PrimitiveCriterionOutcome) == [
        PrimitiveCriterionOutcome.SATISFIED,
        PrimitiveCriterionOutcome.NOT_SATISFIED,
        PrimitiveCriterionOutcome.UNABLE_TO_DETERMINE,
        PrimitiveCriterionOutcome.NOT_APPLICABLE,
    ]


def test_criterion_outcome_has_exact_values() -> None:
    assert [member.value for member in PrimitiveCriterionOutcome] == [
        "SATISFIED",
        "NOT_SATISFIED",
        "UNABLE_TO_DETERMINE",
        "NOT_APPLICABLE",
    ]


def test_criterion_outcome_has_exact_member_count() -> None:
    assert len(PrimitiveCriterionOutcome) == 4
    assert len(PrimitiveCriterionOutcome.__members__) == 4
