"""Indeks odwrócony i ranking BM25 dla wyszukiwania wydarzeń po tytule i opisie."""

import math
from collections import Counter

from search.tokenizer import tokenize

K1 = 1.2
B = 0.75


class BM25Index:
    """Indeks odwrócony zbudowany z listy wydarzeń (słowniki z kluczami id, tytul, opis)."""

    def __init__(self, events: list[dict], k1: float = K1, b: float = B):
        self.k1 = k1
        self.b = b
        # słowo -> {id wydarzenia: liczba wystąpień słowa w dokumencie}
        self.index: dict[str, dict[int, int]] = {}
        # id wydarzenia -> długość dokumentu w tokenach
        self.doc_lengths: dict[int, int] = {}

        for event in events:
            tokens = tokenize(f"{event['tytul']} {event['opis']}")
            self.doc_lengths[event["id"]] = len(tokens)
            for term, count in Counter(tokens).items():
                self.index.setdefault(term, {})[event["id"]] = count

        self.doc_count = len(self.doc_lengths)
        total_length = sum(self.doc_lengths.values())
        self.avg_doc_length = total_length / self.doc_count if self.doc_count else 0.0

    def idf(self, term: str) -> float:
        """IDF w wersji BM25 (z +1 w logarytmie, więc zawsze dodatnie)."""
        df = len(self.index.get(term, {}))
        return math.log((self.doc_count - df + 0.5) / (df + 0.5) + 1)

    def search(self, query: str, limit: int | None = None) -> list[dict]:
        """Zwraca wydarzenia pasujące do zapytania: [{"id", "score"}] od najlepszego."""
        scores: dict[int, float] = {}

        # set(...) - powtórzone słowo w zapytaniu liczymy tylko raz
        for term in set(tokenize(query)):
            postings = self.index.get(term)
            if not postings:
                continue
            idf = self.idf(term)
            for doc_id, tf in postings.items():
                length_norm = 1 - self.b + self.b * self.doc_lengths[doc_id] / self.avg_doc_length
                term_score = idf * tf * (self.k1 + 1) / (tf + self.k1 * length_norm)
                scores[doc_id] = scores.get(doc_id, 0.0) + term_score

        # sortowanie: najwyższy wynik pierwszy, przy remisie mniejsze id
        ranking = sorted(scores.items(), key=lambda item: (-item[1], item[0]))
        if limit is not None:
            ranking = ranking[:limit]
        return [{"id": doc_id, "score": round(score, 4)} for doc_id, score in ranking]
