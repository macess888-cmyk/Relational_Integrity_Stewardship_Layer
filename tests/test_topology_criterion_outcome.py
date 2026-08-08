from enum import StrEnum

from risl.topology_criterion_outcome import TopologyCriterionOutcome


def test_topology_criterion_outcome_is_str_enum() -> None:
    assert issubclass(TopologyCriterionOutcome, StrEnum)


def test_topology_criterion_outcome_has_exact_members() -> None:
    assert list(TopologyCriterionOutcome) == [
        TopologyCriterionOutcome.SATISFIED,
        TopologyCriterionOutcome.NOT_SATISFIED,
        TopologyCriterionOutcome.UNABLE_TO_DETERMINE,
        TopologyCriterionOutcome.NOT_APPLICABLE,
    ]


def test_topology_criterion_outcome_has_exact_values() -> None:
    assert [member.value for member in TopologyCriterionOutcome] == [
        "SATISFIED",
        "NOT_SATISFIED",
        "UNABLE_TO_DETERMINE",
        "NOT_APPLICABLE",
    ]


def test_topology_criterion_outcome_has_exact_member_count() -> None:
    assert len(TopologyCriterionOutcome) == 4
    assert len(TopologyCriterionOutcome.__members__) == 4


def test_topology_criterion_outcome_has_no_aliases() -> None:
    assert len(TopologyCriterionOutcome.__members__) == len(
        TopologyCriterionOutcome
    )


def test_universal_topology_states_are_absent() -> None:
    forbidden = {
        "STABLE",
        "STRAINED",
        "ASYMMETRIC",
        "SYMMETRIC",
        "TRANSFORMING",
        "SEPARATING",
        "RUPTURED",
    }

    assert forbidden.isdisjoint(TopologyCriterionOutcome.__members__)


def test_universal_finding_pattern_labels_are_absent() -> None:
    forbidden = {
        "UNIFORM_FINDING_PATTERN",
        "MIXED_FINDING_PATTERN",
        "DIVERGENT_FINDING_PATTERN",
        "CONCENTRATED_PRIMITIVE_PATTERN",
        "DISTRIBUTED_PRIMITIVE_PATTERN",
    }

    assert forbidden.isdisjoint(TopologyCriterionOutcome.__members__)
