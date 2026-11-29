# Moduł `tests/`

Tutaj trzymamy testy jednostkowe i integracyjne uruchamiane przez `pytest` oraz niewielki plik z danymi testowymi (`fixtures/events_demo.csv`). Każdy nowy moduł i większa poprawka powinny mieć tu swój test.

Ten plik uzupełniamy o listę nowych plików testowych i ewentualne wymagania do ich uruchomienia.

## Pliki z testami

<!-- Dopisuj kolejne pliki testowe i krótko opisuj, co sprawdzają, np.:
- `test_data.py` - wczytywanie i walidacja CSV
- `test_search.py` - tokenizacja i wyniki BM25
- `test_recommender.py` - cold start, hybryda i normalizacja
- `test_fuzzy.py` - punkty kontrolne i pokrycie reguł
- `test_api.py` - endpointy Flask API
-->

- *(do uzupełnienia)*

## Dane testowe (`fixtures/`)

<!-- Krótki opis zestawu referencyjnego (10 wydarzeń) używanego w testach. -->

- *(do uzupełnienia)*

## Uruchamianie testów

W aktywnym venv z głównego katalogu repozytorium:

```bash
# wszystkie testy
pytest

# jeden wybrany plik
pytest tests/nazwa_pliku.py
```

*(Jeśli na Windowsie lub macOS komenda `pytest` nie jest rozpoznawana, użyj `python -m pytest` albo `python3 -m pytest`.)*

## Notatki

<!-- Przypadki brzegowe lub rzeczy, które warto jeszcze pokryć testami. -->

- *(brak wpisów)*
