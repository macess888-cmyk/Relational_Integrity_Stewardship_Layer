from enum import StrEnum

from risl.evidence_state import EvidenceState


def test_evidence_state_is_str_enum() -> None:
    assert issubclass(EvidenceState, StrEnum)


def test_evidence_state_has_exact_members() -> None:
    assert list(EvidenceState) == [
        EvidenceState.SUFFICIENT,
        EvidenceState.PARTIAL,
        EvidenceState.UNAVAILABLE,
        EvidenceState.CONFLICTING,
    ]


def test_evidence_state_has_exact_values() -> None:
    assert [member.value for member in EvidenceState] == [
        "SUFFICIENT",
        "PARTIAL",
        "UNAVAILABLE",
        "CONFLICTING",
    ]


def test_evidence_state_has_exact_member_count() -> None:
    assert len(EvidenceState) == 4
    assert len(EvidenceState.__members__) == 4


def test_evidence_state_excludes_unable_to_determine() -> None:
    assert "UNABLE_TO_DETERMINE" not in EvidenceState.__members__
