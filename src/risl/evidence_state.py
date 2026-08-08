from __future__ import annotations

from enum import StrEnum


class EvidenceState(StrEnum):
    SUFFICIENT = "SUFFICIENT"
    PARTIAL = "PARTIAL"
    UNAVAILABLE = "UNAVAILABLE"
    CONFLICTING = "CONFLICTING"
