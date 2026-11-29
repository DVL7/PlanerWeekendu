# Moduł `data/`

Tutaj trzymamy plik `events.csv` z bazą wydarzeń weekendowych (40 pozycji z Rzeszowa i okolic) oraz skrypt do jego wczytywania i walidacji. Wydarzenia nie są zapisywane w bazie PostgreSQL - jedynym źródłem jest plik CSV.

Ten plik uzupełniamy przy zmianach w strukturze danych lub zasadach walidacji, żeby pozostałe moduły wiedziały, jakich pól się spodziewać.

## Pliki w module

<!-- Dopisuj pliki w miarę powstawania, np.:
- `events.csv` - 40 wydarzeń (separator `;`, UTF-8)
- `loader.py` - wczytywanie CSV i sprawdzanie poprawności wierszy
-->

- *(do uzupełnienia)*

## Format pliku `events.csv`

- Kodowanie: UTF-8
- Separator kolumn: `;`

| Kolumna | Typ | Opis / dozwolone wartości |
|---|---|---|
| *(np. `id`)* | *(int)* | *(unikalny numer wydarzenia)* |

## Walidacja danych

<!-- Wypisz, co sprawdza `loader.py` (brakujące kolumny, złe typy, puste pola, zakres cen itp.) i jaki wyjątek rzuca przy błędzie. -->

- *(do uzupełnienia)*

## Notatki

<!-- Miejsce na uwagi o danych, np. rozkład kategorii albo skąd brane były współrzędne. -->

- *(brak wpisów)*
