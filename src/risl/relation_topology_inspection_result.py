from __future__ import annotations

from dataclasses import dataclass

from risl.topology_criterion_outcome import TopologyCriterionOutcome


@dataclass(frozen=True)
class RelationTopologyInspectionResult:
    topology_inspection_id: str
    collection_id: str
    boundary_id: str
    relation_id: str
    topology_criterion_id: str
    outcome: TopologyCriterionOutcome

    def __post_init__(self) -> None:
        self._validate_required_string(
            "topology_inspection_id",
            self.topology_inspection_id,
        )
        self._validate_required_string(
            "collection_id",
            self.collection_id,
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
            "topology_criterion_id",
            self.topology_criterion_id,
        )

        if not isinstance(self.outcome, TopologyCriterionOutcome):
            raise TypeError(
                "outcome must be a TopologyCriterionOutcome"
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
