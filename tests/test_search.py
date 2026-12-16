"""Testy tokenizacji i wyszukiwarki BM25."""

import math
from pathlib import Path

import pytest

from data.loader import load_events
from search.bm25 import BM25Index
from search.tokenizer import tokenize

DEMO_EVENTS_PATH = Path(__file__).resolve().parent / "fixtures" / "events_demo.csv"


@pytest.fixture(scope="module")
def demo_index():
    return BM25Index(load_events(DEMO_EVENTS_PATH))


def test_tokenize_lowercase_polish_letters_and_punctuation():
    assert tokenize("Wieczór JAZZOWY, w piwnicy!") == ["wieczór", "jazzowy", "piwnicy"]


def test_tokenize_drops_stop_words_and_short_tokens():
    assert tokenize("Koncert i jam session na Rynku") == ["koncert", "jam", "session", "rynku"]


def test_tokenize_splits_on_underscore_and_keeps_digits():
    assert tokenize("bieg_na 5 km") == ["bieg", "km"]
    assert tokenize("Bieg 10 km") == ["bieg", "10", "km"]


def test_index_statistics(demo_index):
    assert demo_index.doc_count == 10
    assert demo_index.avg_doc_length == pytest.approx(10.6)
    assert demo_index.index["jazz"] == {2: 1, 3: 1}
    assert set(demo_index.index["improwizacja"]) == {1, 3, 4}


def test_idf_values(demo_index):
    assert demo_index.idf("jazz") == pytest.approx(math.log(4.4))
    assert demo_index.idf("improwizacja") == pytest.approx(math.log(7.5 / 3.5 + 1))


def test_jazz_improwizacja_ranking(demo_index):
    results = demo_index.search("jazz improwizacja")

    assert [r["id"] for r in results] == [3, 2, 4, 1]
    expected_scores = [2.80, 1.46, 1.05, 1.01]
    for result, expected in zip(results, expected_scores):
        assert result["score"] == pytest.approx(expected, abs=0.01)


def test_search_limit(demo_index):
    results = demo_index.search("jazz improwizacja", limit=2)
    assert [r["id"] for r in results] == [3, 2]


def test_query_is_case_insensitive_and_repeated_words_count_once(demo_index):
    assert demo_index.search("JAZZ jazz Jazz") == demo_index.search("jazz")


@pytest.mark.parametrize("query", ["", "   ", "i w na", "opera"])
def test_query_without_matches_returns_empty_list(demo_index, query):
    assert demo_index.search(query) == []


def test_empty_event_list():
    assert BM25Index([]).search("jazz") == []
