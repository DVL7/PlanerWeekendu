# Moduł `app/`

Tutaj znajduje się główna aplikacja Flask: endpointy API, połączenie z bazą PostgreSQL, obsługa kont oraz szablony stron (Jinja + CSS). To jedyne miejsce w projekcie, które łączy moduły `data/`, `search/`, `recommender/` i `fuzzy/`.

Ten plik uzupełniamy na bieżąco w trakcie pisania kodu, żeby każdy w zespole wiedział, jakie trasy działają i jak uruchomić aplikację.

## Pliki w module

<!-- Dopisuj tu kolejne pliki w miarę powstawania, np.:
- `__init__.py` - tworzenie aplikacji (`create_app`) i rejestracja tras
- `routes_api.py` - endpointy `/api/...`
- `db.py` - zapytania SQL przez `psycopg`
-->

- *(do uzupełnienia)*

## Endpointy API

| Metoda i ścieżka | Logowanie | Opis |
|---|---|---|
| *(np. `GET /api/events`)* | *(nie)* | *(lista wydarzeń z CSV)* |

## Baza danych

<!-- Opisz krótko tabele z `schema.sql` oraz jak uruchomić bazę lokalnie lub przez Docker Compose. -->

- *(do uzupełnienia)*

## Uruchomienie

<!-- Wpisz komendę uruchomienia serwera deweloperskiego Flaska (macOS/Linux i Windows). -->

```bash
# do uzupełnienia
```

## Notatki i decyzje

<!-- Krótkie notatki z prac, np. kody błędów, zmiany w sesjach lub formularzach. -->

- *(brak wpisów)*
