from __future__ import annotations

from dataclasses import dataclass

from risl.primitive_inspection_result import PrimitiveInspectionResult


@dataclass(frozen=True)
class PrimitiveInspectionCollection:
    collection_id: str
    boundary_id: str
    relation_id: str
    results: tuple[PrimitiveInspectionResult, ...]

    def __post_init__(self) -> None:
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

        if not isinstance(self.results, tuple):
            raise TypeError("results must be a tuple")

        if not self.results:
            raise ValueError("results must contain at least one result")

        for result in self.results:
            if not isinstance(result, PrimitiveInspectionResult):
                raise TypeError(
                    "results members must be PrimitiveInspectionResult instances"
                )

            if result.relation_id != self.relation_id:
                raise ValueError(
                    "result relation_id must match collection relation_id"
                )

            if result.boundary_id != self.boundary_id:
                raise ValueError(
                    "result boundary_id must match collection boundary_id"
                )

        if len(set(self.results)) != len(self.results):
            raise ValueError(
                "results must not contain exact duplicate results"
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
