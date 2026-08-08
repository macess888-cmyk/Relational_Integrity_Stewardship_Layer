from __future__ import annotations

from dataclasses import dataclass


@dataclass(frozen=True)
class RelationBoundary:
    boundary_id: str
    relation_id: str
    participant_ids: tuple[str, ...]
    interaction_scope: str
    temporal_scope: str
    affected_ids: tuple[str, ...]

    def __post_init__(self) -> None:
        self._validate_required_string("boundary_id", self.boundary_id)
        self._validate_required_string("relation_id", self.relation_id)
        self._validate_required_string(
            "interaction_scope",
            self.interaction_scope,
        )
        self._validate_required_string(
            "temporal_scope",
            self.temporal_scope,
        )

        self._validate_identifier_tuple(
            "participant_ids",
            self.participant_ids,
            minimum_length=2,
        )
        self._validate_identifier_tuple(
            "affected_ids",
            self.affected_ids,
            minimum_length=0,
        )

        overlap = set(self.participant_ids).intersection(self.affected_ids)
        if overlap:
            raise ValueError(
                "participant_ids and affected_ids must not overlap"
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

    @classmethod
    def _validate_identifier_tuple(
        cls,
        name: str,
        value: object,
        *,
        minimum_length: int,
    ) -> None:
        if not isinstance(value, tuple):
            raise TypeError(f"{name} must be a tuple")

        if len(value) < minimum_length:
            raise ValueError(
                f"{name} must contain at least {minimum_length} identifiers"
            )

        for identifier in value:
            cls._validate_required_string(
                f"{name} member",
                identifier,
            )

        if len(set(value)) != len(value):
            raise ValueError(
                f"{name} must not contain duplicate identifiers"
            )
