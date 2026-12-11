import pytest

from main import edit_distance, length_of_lis, rob


@pytest.mark.parametrize(
    ("houses", "expected"),
    [
        ([], 0),
        ([5], 5),
        ([0], 0),
        ([2, 7, 9, 3, 1], 12),
        ([4, 4, 4], 8),
        ([-1, -2, -3], 0),
        ([5, -1, 5], 10),
    ],
)
def test_rob(houses: list[int], expected: int) -> None:
    assert rob(houses) == expected


@pytest.mark.parametrize(
    ("nums", "expected"),
    [
        ([], 0),
        ([7], 1),
        ([10, 9, 2, 5, 3, 7, 101, 18], 4),
        ([2, 2, 2], 1),
        ([5, 4, 3, 2, 1], 1),
        ([1, 2, 3, 4], 4),
    ],
)
def test_length_of_lis(nums: list[int], expected: int) -> None:
    assert length_of_lis(nums) == expected


@pytest.mark.parametrize(
    ("source", "target", "expected"),
    [
        ("", "", 0),
        ("", "abc", 3),
        ("abc", "", 3),
        ("same", "same", 0),
        ("kitten", "sitting", 3),
        ("cat", "cut", 1),
        ("a", "A", 1),
    ],
)
def test_edit_distance(source: str, target: str, expected: int) -> None:
    assert edit_distance(source, target) == expected

if __name__ == "__main__":
    raise SystemExit(pytest.main([__file__, "-v"]))