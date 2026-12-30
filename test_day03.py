"""Day 3 core tests — 8 tests. Green = core done.
Run: python3 -m pytest test_day03.py -q
"""

import pytest

from day03_cosine import (
    cosine_similarity,
    dot,
    most_similar,
    norm,
    text_stats,
)


def test_dot():
    assert dot([1, 2], [3, 4]) == 11
    assert dot([], []) == 0


def test_dot_rejects_mismatched_lengths():
    with pytest.raises(ValueError):
        dot([1, 2], [1])


def test_norm():
    assert norm([3, 4]) == 5
    assert norm([0, 0]) == 0


def test_cosine_same_and_opposite():
    assert cosine_similarity([1, 0], [1, 0]) == pytest.approx(1.0)
    assert cosine_similarity([1, 0], [-1, 0]) == pytest.approx(-1.0)


def test_cosine_unrelated_and_scaled():
    assert cosine_similarity([1, 0], [0, 1]) == pytest.approx(0.0)
    # Same direction, different length: still 1. Direction is meaning.
    assert cosine_similarity([2, 2], [5, 5]) == pytest.approx(1.0)


def test_cosine_zero_vector_is_zero_not_crash():
    assert cosine_similarity([0, 0], [1, 2]) == 0.0


def test_most_similar_picks_closest_document():
    docs = {
        "cats": [1.0, 0.1],
        "dogs": [0.9, 0.2],
        "finance": [0.0, 1.0],
    }
    assert most_similar([1.0, 0.0], docs) == "cats"
    assert most_similar([1.0, 0.0], {}) is None


def test_text_stats():
    assert text_stats("Cat cat CAT") == {
        "words": 3,
        "characters": 11,
        "unique_words": 1,
    }
    assert text_stats("") == {"words": 0, "characters": 0, "unique_words": 0}
