from __future__ import annotations


def exact_match(expected: str, actual: str) -> bool:
    return expected.strip().lower() == actual.strip().lower()


def contains_all(keywords: list[str], actual: str) -> bool:
    a = actual.lower()
    return all(k.lower() in a for k in keywords)


def keyword_recall(keywords: list[str], actual: str) -> float:
    if not keywords:
        return 1.0
    a = actual.lower()
    return sum(1 for k in keywords if k.lower() in a) / len(keywords)
