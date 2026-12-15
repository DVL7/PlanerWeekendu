"""Wczytywanie i walidacja pliku CSV z wydarzeniami weekendowymi."""

import csv
import math
import re
from pathlib import Path

DEFAULT_EVENTS_PATH = Path(__file__).resolve().parent / "events.csv"

REQUIRED_COLUMNS = (
    "id",
    "tytul",
    "kategoria",
    "opis",
    "dzien",
    "godzina",
    "cena_zl",
    "miejsce",
    "odleglosc_km",
    "popularnosc",
)

ALLOWED_CATEGORIES = {"koncert", "kabaret", "sport", "warsztaty", "kino", "inne"}
ALLOWED_DAYS = {"sob", "nd"}
TIME_PATTERN = re.compile(r"^([01]\d|2[0-3]):[0-5]\d$")


def _parse_non_empty_text(value: str, field_name: str, row_number: int) -> str:
    """Usuwa skrajne spacje i sprawdza, czy pole tekstowe nie jest puste."""
    cleaned = value.strip()
    if not cleaned:
        raise ValueError(f"Wiersz {row_number}: pole '{field_name}' nie może być puste.")
    return cleaned


def _parse_int(value: str, field_name: str, row_number: int, minimum: int = 0) -> int:
    """Konwertuje tekst na liczbę całkowitą i sprawdza dolne ograniczenie."""
    cleaned = value.strip()
    try:
        parsed = int(cleaned)
    except ValueError as exc:
        raise ValueError(
            f"Wiersz {row_number}: pole '{field_name}' musi być liczbą całkowitą (otrzymano: '{value}')."
        ) from exc

    if parsed < minimum:
        raise ValueError(
            f"Wiersz {row_number}: pole '{field_name}' musi być >= {minimum} (otrzymano: {parsed})."
        )
    return parsed


def _parse_float(value: str, field_name: str, row_number: int, minimum: float = 0.0) -> float:
    """Konwertuje tekst na liczbę zmiennoprzecinkową i sprawdza jej poprawność."""
    cleaned = value.strip()
    try:
        parsed = float(cleaned)
    except ValueError as exc:
        raise ValueError(
            f"Wiersz {row_number}: pole '{field_name}' musi być liczbą (otrzymano: '{value}')."
        ) from exc

    if not math.isfinite(parsed) or parsed < minimum:
        raise ValueError(
            f"Wiersz {row_number}: pole '{field_name}' musi być skończoną liczbą >= {minimum} (otrzymano: {value})."
        )
    return parsed


def _validate_row(raw_row: dict[str, str | None], row_number: int, seen_ids: set[int]) -> dict:
    """Waliduje pojedynczy wiersz z pliku CSV i rzutuje pola na docelowe typy."""
    if None in raw_row or any(raw_row.get(col) is None for col in REQUIRED_COLUMNS):
        raise ValueError(f"Wiersz {row_number}: nieprawidłowa liczba kolumn.")

    event_id = _parse_int(raw_row["id"], "id", row_number, minimum=1)
    if event_id in seen_ids:
        raise ValueError(f"Wiersz {row_number}: zduplikowane id wydarzenia ({event_id}).")
    seen_ids.add(event_id)

    title = _parse_non_empty_text(raw_row["tytul"], "tytul", row_number)
    description = _parse_non_empty_text(raw_row["opis"], "opis", row_number)
    place = _parse_non_empty_text(raw_row["miejsce"], "miejsce", row_number)

    category = _parse_non_empty_text(raw_row["kategoria"], "kategoria", row_number)
    if category not in ALLOWED_CATEGORIES:
        allowed = ", ".join(sorted(ALLOWED_CATEGORIES))
        raise ValueError(
            f"Wiersz {row_number}: nieznana kategoria '{category}' (dozwolone: {allowed})."
        )

    day = _parse_non_empty_text(raw_row["dzien"], "dzien", row_number)
    if day not in ALLOWED_DAYS:
        allowed = ", ".join(sorted(ALLOWED_DAYS))
        raise ValueError(
            f"Wiersz {row_number}: nieprawidłowy dzień '{day}' (dozwolone: {allowed})."
        )

    time_str = _parse_non_empty_text(raw_row["godzina"], "godzina", row_number)
    if not TIME_PATTERN.match(time_str):
        raise ValueError(
            f"Wiersz {row_number}: pole 'godzina' musi mieć format HH:MM (otrzymano: '{time_str}')."
        )

    price = _parse_int(raw_row["cena_zl"], "cena_zl", row_number, minimum=0)
    distance_km = _parse_float(raw_row["odleglosc_km"], "odleglosc_km", row_number, minimum=0.0)
    popularity = _parse_int(raw_row["popularnosc"], "popularnosc", row_number, minimum=0)

    return {
        "id": event_id,
        "tytul": title,
        "kategoria": category,
        "opis": description,
        "dzien": day,
        "godzina": time_str,
        "cena_zl": price,
        "miejsce": place,
        "odleglosc_km": distance_km,
        "popularnosc": popularity,
    }


def load_events(path: str | Path = DEFAULT_EVENTS_PATH) -> list[dict]:
    """Wczytuje i waliduje listę wydarzeń z pliku CSV (separator ';', UTF-8)."""
    file_path = Path(path)
    events: list[dict] = []
    seen_ids: set[int] = set()

    with file_path.open("r", encoding="utf-8-sig", newline="") as csv_file:
        reader = csv.DictReader(csv_file, delimiter=";")

        if not reader.fieldnames:
            raise ValueError("Plik CSV jest pusty lub nie zawiera nagłówka.")

        missing_columns = [col for col in REQUIRED_COLUMNS if col not in reader.fieldnames]
        if missing_columns:
            raise ValueError(
                f"Brak wymaganych kolumn w pliku CSV: {', '.join(missing_columns)}."
            )

        for row_number, raw_row in enumerate(reader, start=2):
            events.append(_validate_row(raw_row, row_number, seen_ids))

    if not events:
        raise ValueError("Plik CSV nie zawiera żadnych wydarzeń.")

    return events
