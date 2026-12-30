"""Day 3 core (Dec 24) — cosine similarity + text stats, pure Python.

No installs needed for this file. This is the math under embeddings/RAG:
you will reuse cosine_similarity on Dec 26 and Dec 27.

Concrete picture first:
  a = [1, 0]   pointing right
  b = [1, 0]   same direction      -> cosine 1.0  (identical meaning)
  c = [0, 1]   pointing up         -> cosine 0.0  (unrelated)
  d = [-1, 0]  opposite direction  -> cosine -1.0 (opposite meaning)

Run:  python3 -m pytest test_day03.py -q
"""

from __future__ import annotations

import math
import re


def dot(a: list[float], b: list[float]) -> float:
    """Multiply matching positions and add them up.

    dot([1, 2], [3, 4]) = 1*3 + 2*4 = 11.
    Raise ValueError if the lengths differ — comparing vectors of
    different sizes is meaningless, and silent truncation hides bugs.
    Hint: zip(a, b) pairs up positions.
    """
    Dotsum = 0
    if len(a) != len(b):
        raise ValueError("Length cannot be different")
    for i in range(len(a)):
        Dotsum += a[i]*b[i]
    return Dotsum

def norm(a: list[float]) -> float:
    """Length of the vector: sqrt of the sum of squares.

    norm([3, 4]) = sqrt(9 + 16) = 5. (Yes, the 3-4-5 triangle.)
    """
    sum1=0
    for items in a:
        sum1 += math.pow(items,2)
    return(math.sqrt(sum1))

def cosine_similarity(a: list[float], b: list[float]) -> float:
    """dot(a, b) / (norm(a) * norm(b)).

    Edge case: if either vector is all zeros, its norm is 0 and you'd
    divide by zero. Return 0.0 instead — a zero vector has no direction,
    so "unrelated" is the honest answer.
    """
    dotsum = dot(a,b)
    norm_a = norm(a)
    norm_b = norm(b)
    if (norm_b == 0 or norm_a == 0):
        return 0.0
    cosine_similar = dotsum/(norm_a*norm_b)
    return cosine_similar

def most_similar(query: list[float],
                 documents: dict[str, list[float]]) -> str | None:
    """Return the name of the document most similar to `query`.

    This is retrieval in miniature — exactly what RAG does, just with
    real embeddings instead of hand-made vectors.
    Return None if `documents` is empty.
    Hint: max() can take a key= function.
    """
    if not documents:
        return None
    best_item ,best_val= max(documents.items(),key=lambda pair:cosine_similarity(query,pair[1]))
    print (best_item,best_val)
    return best_item


def text_stats(text: str) -> dict:
    """Return {"words": int, "characters": int, "unique_words": int}.

    Words are sequences of letters/digits, case-insensitive for the
    unique count: "Cat cat CAT" -> words 3, unique_words 1.
    characters counts every character in the original text, spaces too.
    Hint: re.findall(r"[a-z0-9]+", text.lower())
    This function becomes a FastAPI endpoint in part 2.
    """
    words_list = re.findall(r"[a-z0-9]+", text.lower())
    return {
        "words": len(words_list),
        "characters": len(text),
        "unique_words": len(set(words_list))
    }

