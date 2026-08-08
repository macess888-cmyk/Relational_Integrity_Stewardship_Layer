from __future__ import annotations

from enum import StrEnum


class PrimitiveInspectionFinding(StrEnum):
    PRESERVED = "PRESERVED"
    COMPROMISED = "COMPROMISED"
    UNABLE_TO_DETERMINE = "UNABLE_TO_DETERMINE"
    NOT_APPLICABLE = "NOT_APPLICABLE"
