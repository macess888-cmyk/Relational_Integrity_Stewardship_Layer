from enum import StrEnum

from risl.primitive_inspection_finding import PrimitiveInspectionFinding


def test_inspection_finding_is_str_enum() -> None:
    assert issubclass(PrimitiveInspectionFinding, StrEnum)


def test_inspection_finding_has_exact_members() -> None:
    assert list(PrimitiveInspectionFinding) == [
        PrimitiveInspectionFinding.PRESERVED,
        PrimitiveInspectionFinding.COMPROMISED,
        PrimitiveInspectionFinding.UNABLE_TO_DETERMINE,
        PrimitiveInspectionFinding.NOT_APPLICABLE,
    ]


def test_inspection_finding_has_exact_values() -> None:
    assert [member.value for member in PrimitiveInspectionFinding] == [
        "PRESERVED",
        "COMPROMISED",
        "UNABLE_TO_DETERMINE",
        "NOT_APPLICABLE",
    ]


def test_inspection_finding_has_exact_member_count() -> None:
    assert len(PrimitiveInspectionFinding) == 4
    assert len(PrimitiveInspectionFinding.__members__) == 4


def test_inspection_finding_excludes_degraded() -> None:
    assert "DEGRADED" not in PrimitiveInspectionFinding.__members__
