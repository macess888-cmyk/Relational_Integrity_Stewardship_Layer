from __future__ import annotations

from dataclasses import dataclass

from risl.evidence_state import EvidenceState
from risl.primitive_criterion_outcome import PrimitiveCriterionOutcome
from risl.primitive_inspection_finding import PrimitiveInspectionFinding
from risl.risl_primitive import RISLPrimitive


@dataclass(frozen=True)
class PrimitiveInspectionResult:
    inspection_id: str
    boundary_id: str
    relation_id: str
    primitive: RISLPrimitive
    criterion_id: str
    evidence_state: EvidenceState
    criterion_outcome: PrimitiveCriterionOutcome
    finding: PrimitiveInspectionFinding

    def __post_init__(self) -> None:
        self._validate_required_string(
            "inspection_id",
            self.inspection_id,
        )
        self._validate_required_string(
            "boundary_id",
            self.boundary_id,
        )
        self._validate_required_string(
            "relation_id",
            self.relation_id,
        )
        self._validate_required_string(
            "criterion_id",
            self.criterion_id,
        )

        if not isinstance(self.primitive, RISLPrimitive):
            raise TypeError("primitive must be a RISLPrimitive")

        if not isinstance(self.evidence_state, EvidenceState):
            raise TypeError("evidence_state must be an EvidenceState")

        if not isinstance(
            self.criterion_outcome,
            PrimitiveCriterionOutcome,
        ):
            raise TypeError(
                "criterion_outcome must be a PrimitiveCriterionOutcome"
            )

        if not isinstance(
            self.finding,
            PrimitiveInspectionFinding,
        ):
            raise TypeError(
                "finding must be a PrimitiveInspectionFinding"
            )

        expected_finding = {
            PrimitiveCriterionOutcome.SATISFIED:
                PrimitiveInspectionFinding.PRESERVED,
            PrimitiveCriterionOutcome.NOT_SATISFIED:
                PrimitiveInspectionFinding.COMPROMISED,
            PrimitiveCriterionOutcome.UNABLE_TO_DETERMINE:
                PrimitiveInspectionFinding.UNABLE_TO_DETERMINE,
            PrimitiveCriterionOutcome.NOT_APPLICABLE:
                PrimitiveInspectionFinding.NOT_APPLICABLE,
        }[self.criterion_outcome]

        if self.finding is not expected_finding:
            raise ValueError(
                "finding does not match criterion_outcome"
            )

    @staticmethod
    def _validate_required_string(
        name: str,
        value: object,
    ) -> None:
        if not isinstance(value, str):
            raise TypeError(f"{name} must be a string")

        if not value.strip():
            raise ValueError(
                f"{name} must contain at least one non-whitespace character"
            )
