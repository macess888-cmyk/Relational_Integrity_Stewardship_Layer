from enum import StrEnum

from risl.risl_primitive import RISLPrimitive


def test_risl_primitive_is_str_enum() -> None:
    assert issubclass(RISLPrimitive, StrEnum)


def test_risl_primitive_has_exact_frozen_members() -> None:
    assert list(RISLPrimitive) == [
        RISLPrimitive.AGENCY,
        RISLPrimitive.INTENT,
        RISLPrimitive.RECIPROCITY,
        RISLPrimitive.NON_DOMINATION,
        RISLPrimitive.TRUTHFULNESS,
        RISLPrimitive.FAIRNESS,
        RISLPrimitive.STEWARDSHIP,
        RISLPrimitive.EXTERNALITY,
        RISLPrimitive.REPAIRABILITY,
        RISLPrimitive.FUTURE_FREEDOM,
    ]


def test_risl_primitive_has_exact_values() -> None:
    assert [member.value for member in RISLPrimitive] == [
        "AGENCY",
        "INTENT",
        "RECIPROCITY",
        "NON_DOMINATION",
        "TRUTHFULNESS",
        "FAIRNESS",
        "STEWARDSHIP",
        "EXTERNALITY",
        "REPAIRABILITY",
        "FUTURE_FREEDOM",
    ]


def test_risl_primitive_has_exact_member_count() -> None:
    assert len(RISLPrimitive) == 10


def test_risl_primitive_has_no_aliases() -> None:
    assert len(RISLPrimitive.__members__) == 10


def test_risl_primitive_is_string_compatible() -> None:
    assert RISLPrimitive.AGENCY == "AGENCY"
