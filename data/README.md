# Moduł `data/`

Tutaj trzymamy plik `events.csv` z bazą wydarzeń weekendowych (40 pozycji z Rzeszowa i okolic) oraz moduł do jego wczytywania i walidacji. Wydarzenia nie są zapisywane w bazie PostgreSQL — jedynym źródłem prawdy jest plik CSV.

## Pliki w module

- `events.csv` — główny zbiór 40 wydarzeń (separator `;`, UTF-8)
- `loader.py` — funkcja `load_events(path=DEFAULT_EVENTS_PATH) -> list[dict]` wczytująca i walidująca dane

*(Zbiór testowy 10 wydarzeń referencyjnych znajduje się w `tests/fixtures/events_demo.csv` i odpowiada dokładnie wierszom o `id` 1–10 z `events.csv`.)*

## Format pliku `events.csv`

- Kodowanie: UTF-8 (obsługiwane także UTF-8 z BOM)
- Separator kolumn: `;`

| Kolumna | Typ w Pythonie | Opis / dozwolone wartości |
|---|---|---|
| `id` | `int` | Unikalny dodatni numer wydarzenia (`>= 1`) |
| `tytul` | `str` | Nazwa wydarzenia (niepusta) |
| `kategoria` | `str` | Jedna z: `koncert`, `kabaret`, `sport`, `warsztaty`, `kino`, `inne` |
| `opis` | `str` | 1–3 zdania opisu (niepuste; źródło dla `search/` i `recommender/`) |
| `dzien` | `str` | `sob` lub `nd` |
| `godzina` | `str` | Format `HH:MM` (`00:00`–`23:59`) |
| `cena_zl` | `int` | Cena biletu w złotówkach (`>= 0`; `0` = wstęp wolny) |
| `miejsce` | `str` | Nazwa miejsca / obiektu (niepusta) |
| `odleglosc_km` | `float` | Odległość w km od Rynku w Rzeszowie (`>= 0.0`) |
| `popularnosc` | `int` | Bazowa liczba zainteresowanych (`>= 0`) |

## Walidacja danych (`load_events`)

- Brak pliku rzuca `FileNotFoundError`.
- Błędy struktury i zawartości rzucają `ValueError` z czytelnym komunikatem po polsku (wraz z numerem wiersza):
  - pusty plik, brak nagłówka lub brak jakichkolwiek wydarzeń,
  - brak którejś z 10 wymaganych kolumn lub zła liczba kolumn w wierszu,
  - zduplikowane lub niedodatnie `id`,
  - puste pola tekstowe (`tytul`, `opis`, `miejsce`),
  - wartość `kategoria` lub `dzien` spoza dozwolonej listy,
  - błędny format `godzina`,
  - niepoprawny typ lub ujemna wartość dla `cena_zl`, `odleglosc_km` (także `NaN`/`inf`) lub `popularnosc`.

## Przykład użycia

```python
from data.loader import load_events

events = load_events()  # domyślnie wczytuje data/events.csv
```

## Notatki o danych

- Rozkład kategorii w `events.csv` (40 wydarzeń): `koncert` (11), `sport` (7), `warsztaty` (7), `kino` (6), `kabaret` (5), `inne` (4).
- Podział dni: `sob` (23), `nd` (17).
- Zakres cen: `0`–`150` zł; zakres odległości od Rynku w Rzeszowie: `0.3`–`19.5` km (Rzeszów + okolice: Łańcut, Tyczyn, Boguchwała, Głogów Małopolski, Czudec).
