# Moduł `search/`

Tutaj znajduje się własna wyszukiwarka wydarzeń po tytule i opisie oparta na indeksie odwróconym i algorytmie BM25. Moduł nie importuje Flaska, bazy danych ani pozostałych modułów (`recommender/`, `fuzzy/`), więc można go testować osobno.

Ten plik służy do zapisania, jak działa tokenizacja, jakie parametry BM25 są ustawione i jak wywołać wyszukiwarkę z reszty projektu.

## Pliki w module

- `tokenizer.py` - tokenizacja tekstu (`tokenize`) i lista polskich stop-słów (`STOP_WORDS`)
- `bm25.py` - klasa `BM25Index`: indeks odwrócony, IDF i ranking BM25

## Jak działa wyszukiwanie

1. Dla każdego wydarzenia sklejamy `tytul` i `opis` w jeden dokument.
2. Tokenizacja: zamiana na małe litery, wyciągnięcie słów wyrażeniem `[^\W_]+` (litery i cyfry, także polskie znaki), odrzucenie słów krótszych niż 2 znaki.
3. Stop-słowa: odrzucamy częste polskie słowa bez treści (`na`, `do`, `dla`, `się`, `oraz`...) - pełna lista w `STOP_WORDS` w `tokenizer.py`.
4. Indeks odwrócony: `słowo -> {id wydarzenia: liczba wystąpień}` oraz długość każdego dokumentu w tokenach.
5. Ranking: dla każdego słowa z zapytania (powtórzenia liczone raz) sumujemy wynik BM25:

```
idf(t)        = ln((N - df + 0.5) / (df + 0.5) + 1)
score(d, t)   = idf(t) * tf * (k1 + 1) / (tf + k1 * (1 - b + b * |d| / avgdl))
```

- Parametry BM25: `k1 = 1.2`, `b = 0.75` (stałe `K1` i `B` w `bm25.py`).
- Wyniki sortujemy malejąco po `score`, przy remisie rosnąco po `id`. Wydarzenia bez żadnego wspólnego słowa z zapytaniem nie trafiają do wyników.

## Przykład użycia

```python
from data.loader import load_events
from search.bm25 import BM25Index

index = BM25Index(load_events())
index.search("jazz improwizacja", limit=5)
# [{"id": 3, "score": 6.1476}, {"id": 2, "score": 3.0603}, ...]
```

`search()` zwraca listę słowników `{"id": int, "score": float}` (wynik zaokrąglony do 4 miejsc). Puste zapytanie lub zapytanie z samych stop-słów zwraca `[]`.

## Notatki i decyzje

- Wynik referencyjny na `tests/fixtures/events_demo.csv` dla zapytania „jazz improwizacja”: id `3` (2,80), `2` (1,46), `4` (1,05), `1` (1,01) - sprawdzane w `tests/test_search.py` z tolerancją ±0,01.
- Brak stemmingu: „jazz” nie łapie „jazzowy” / „jazzowa”. Ewentualny stemming z flagą to zadanie opcjonalne (#12).
