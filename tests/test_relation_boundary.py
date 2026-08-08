from dataclasses import FrozenInstanceError

import pytest

from risl.relation_boundary import RelationBoundary


def make_boundary(**overrides: object) -> RelationBoundary:
    values: dict[str, object] = {
        "boundary_id": "boundary-001",
        "relation_id": "relation-001",
        "participant_ids": ("person-a", "person-b"),
        "interaction_scope": "project collaboration",
        "temporal_scope": "inspection-period-A",
        "affected_ids": (),
    }
    values.update(overrides)
    return RelationBoundary(**values)  # type: ignore[arg-type]


@pytest.mark.parametrize(
    "field",
    ["boundary_id", "relation_id", "interaction_scope", "temporal_scope"],
)
@pytest.mark.parametrize(
    "value",
    [None, 1, 1.5, True, [], (), object()],
)
def test_required_string_fields_reject_non_strings(
    field: str,
    value: object,
) -> None:
    with pytest.raises(TypeError):
        make_boundary(**{field: value})


@pytest.mark.parametrize(
    "field",
    ["boundary_id", "relation_id", "interaction_scope", "temporal_scope"],
)
@pytest.mark.parametrize("value", ["", " ", "\t", "\n"])
def test_required_string_fields_reject_blank_strings(
    field: str,
    value: str,
) -> None:
    with pytest.raises(ValueError):
        make_boundary(**{field: value})


def test_required_strings_preserve_exact_values() -> None:
    boundary = make_boundary(
        boundary_id="  boundary-001  ",
        relation_id="  relation-001  ",
        interaction_scope="  collaboration  ",
        temporal_scope="  open-ended  ",
    )

    assert boundary.boundary_id == "  boundary-001  "
    assert boundary.relation_id == "  relation-001  "
    assert boundary.interaction_scope == "  collaboration  "
    assert boundary.temporal_scope == "  open-ended  "


@pytest.mark.parametrize(
    "value",
    [
        ["a", "b"],
        {"a", "b"},
        frozenset({"a", "b"}),
        {"a": "b"},
        "ab",
    ],
)
def test_participant_ids_requires_tuple(value: object) -> None:
    with pytest.raises(TypeError):
        make_boundary(participant_ids=value)


def test_participant_ids_rejects_generator() -> None:
    value = (item for item in ("a", "b"))
    with pytest.raises(TypeError):
        make_boundary(participant_ids=value)


@pytest.mark.parametrize(
    "value",
    [
        (),
        ("a",),
    ],
)
def test_participant_ids_requires_at_least_two_members(
    value: tuple[str, ...],
) -> None:
    with pytest.raises(ValueError):
        make_boundary(participant_ids=value)


@pytest.mark.parametrize(
    "value",
    [
        ("a", None),
        ("a", 1),
        ("a", True),
        ("a", ("nested",)),
        ("a", ""),
        ("a", " "),
    ],
)
def test_participant_ids_rejects_invalid_members(
    value: tuple[object, ...],
) -> None:
    expected = ValueError if isinstance(value[1], str) else TypeError
    with pytest.raises(expected):
        make_boundary(participant_ids=value)


def test_participant_ids_rejects_duplicates() -> None:
    with pytest.raises(ValueError):
        make_boundary(participant_ids=("a", "b", "a"))


def test_participant_order_is_preserved_and_structurally_significant() -> None:
    first = make_boundary(participant_ids=("a", "b"))
    second = make_boundary(participant_ids=("b", "a"))

    assert first.participant_ids == ("a", "b")
    assert second.participant_ids == ("b", "a")
    assert first != second


@pytest.mark.parametrize(
    "value",
    [
        None,
        ["river"],
        {"river"},
        {"river": True},
        "river",
    ],
)
def test_affected_ids_requires_tuple(value: object) -> None:
    with pytest.raises(TypeError):
        make_boundary(affected_ids=value)


def test_affected_ids_rejects_generator() -> None:
    value = (item for item in ("river",))
    with pytest.raises(TypeError):
        make_boundary(affected_ids=value)


def test_empty_affected_ids_is_valid() -> None:
    assert make_boundary(affected_ids=()).affected_ids == ()


@pytest.mark.parametrize(
    "value",
    [
        ("river", None),
        ("river", 1),
        ("river", True),
        ("river", ""),
        ("river", " "),
    ],
)
def test_affected_ids_rejects_invalid_members(
    value: tuple[object, ...],
) -> None:
    expected = ValueError if isinstance(value[1], str) else TypeError
    with pytest.raises(expected):
        make_boundary(affected_ids=value)


def test_affected_ids_rejects_duplicates() -> None:
    with pytest.raises(ValueError):
        make_boundary(affected_ids=("river", "river"))


def test_primary_and_affected_ids_must_not_overlap() -> None:
    with pytest.raises(ValueError):
        make_boundary(
            participant_ids=("person-a", "person-b"),
            affected_ids=("person-a",),
        )


def test_boundary_is_immutable() -> None:
    boundary = make_boundary()

    with pytest.raises(FrozenInstanceError):
        boundary.boundary_id = "changed"  # type: ignore[misc]


def test_boundary_tuple_fields_cannot_be_reassigned() -> None:
    boundary = make_boundary()

    with pytest.raises(FrozenInstanceError):
        boundary.participant_ids = ("x", "y")  # type: ignore[misc]


def test_boundary_uses_full_structural_equality() -> None:
    first = make_boundary()
    second = make_boundary()

    assert first == second

    fields_and_values: list[tuple[str, object]] = [
        ("boundary_id", "boundary-002"),
        ("relation_id", "relation-002"),
        ("participant_ids", ("person-a", "person-c")),
        ("interaction_scope", "another interaction"),
        ("temporal_scope", "another period"),
        ("affected_ids", ("river",)),
    ]

    for field, value in fields_and_values:
        assert first != make_boundary(**{field: value})


def test_boundary_id_alone_does_not_define_equality() -> None:
    first = make_boundary()
    second = make_boundary(interaction_scope="different")

    assert first.boundary_id == second.boundary_id
    assert first != second


def test_equivalent_boundaries_have_equal_hashes() -> None:
    first = make_boundary()
    second = make_boundary()

    assert hash(first) == hash(second)


@pytest.mark.parametrize(
    "temporal_scope",
    [
        "2026",
        "project-alpha-duration",
        "open-ended",
        "inspection-period-A",
    ],
)
def test_temporal_scope_accepts_opaque_exact_strings(
    temporal_scope: str,
) -> None:
    boundary = make_boundary(temporal_scope=temporal_scope)
    assert boundary.temporal_scope == temporal_scope
