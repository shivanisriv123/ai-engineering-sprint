import pytest
from day01_python_core import *  # noqa: F401,F403
import day01_python_core as m


def test_count_words():
    assert m.count_words("The cat the") == {"the": 2, "cat": 1}
    assert m.count_words("") == {}


def test_dedupe():
    assert m.dedupe_preserve_order([3, 1, 3, 2, 1]) == [3, 1, 2]
    assert m.dedupe_preserve_order([]) == []


def test_group_by_length():
    assert m.group_by_length(["a", "bb", "c", "dd"]) == {1: ["a", "c"], 2: ["bb", "dd"]}


def test_top_k():
    assert m.top_k_frequent(["a", "b", "a", "c", "b", "a"], 2) == ["a", "b"]
    assert m.top_k_frequent(["x", "y"], 0) == []
    assert m.top_k_frequent(["y", "x"], 5) == ["y", "x"]


def test_flatten():
    assert m.flatten([[1, 2], [], [3]]) == [1, 2, 3]


def test_reverse_words():
    assert m.reverse_words("  the sky  is blue ") == "blue is sky the"


def test_palindrome():
    assert m.is_palindrome("A man, a plan, a canal: Panama")
    assert not m.is_palindrome("hello")


def test_char_frequency():
    assert m.char_frequency("aA a") == {"a": 2, "A": 1, " ": 1}


def test_merge_dicts_sum():
    a, b = {"x": 1, "y": 2}, {"y": 3, "z": 4}
    assert m.merge_dicts_sum(a, b) == {"x": 1, "y": 5, "z": 4}
    assert a == {"x": 1, "y": 2}


def test_chunk_list():
    assert m.chunk_list([1, 2, 3, 4, 5], 2) == [[1, 2], [3, 4], [5]]
    with pytest.raises(ValueError):
        m.chunk_list([1], 0)


def test_first_duplicate():
    assert m.first_duplicate([2, 1, 3, 1, 2]) == 1
    assert m.first_duplicate([1, 2, 3]) is None


def test_rotate():
    src = [1, 2, 3, 4]
    assert m.rotate_list(src, 1) == [4, 1, 2, 3]
    assert m.rotate_list(src, 6) == [3, 4, 1, 2]
    assert m.rotate_list([], 3) == []
    assert src == [1, 2, 3, 4]


def test_sort_by_value_desc():
    assert m.sort_by_value_desc({"b": 2, "a": 2, "c": 5}) == [("c", 5), ("a", 2), ("b", 2)]


def test_squares_of_evens():
    assert m.squares_of_evens([1, 2, 3, 4]) == [4, 16]


def test_index_of_max():
    assert m.index_of_max([1, 9, 9, 2]) == 1
    with pytest.raises(ValueError):
        m.index_of_max([])


def test_common_elements():
    assert m.common_elements([1, 2, 2, 3], [2, 3, 4]) == [2, 3]


def test_word_lengths():
    assert m.word_lengths("hi there hi") == {"hi": 2, "there": 5}


def test_running_total():
    assert m.running_total([1, 2, 3]) == [1, 3, 6]
    assert m.running_total([]) == []


def test_safe_divide():
    assert m.safe_divide(6, 3) == 2
    assert m.safe_divide(6, 0) is None


def test_parse_ints():
    assert m.parse_ints("1, 2,x,3,") == [1, 2, 3]
    assert m.parse_ints("") == []
