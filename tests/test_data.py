"""Testy wczytywania i walidacji danych wydarzeń z plików CSV."""

from pathlib import Path

import pytest

from data.loader import (
    ALLOWED_CATEGORIES,
    ALLOWED_DAYS,
    DEFAULT_EVENTS_PATH,
    REQUIRED_COLUMNS,
    load_events,
)

DEMO_EVENTS_PATH = Path(__file__).resolve().parent / "fixtures" / "events_demo.csv"

HEADER = ";".join(REQUIRED_COLUMNS)
VALID_ROW = (
    "1;Wieczór jazzowy w piwnicy;koncert;"
    "Koncert jazzowego tria: fortepian, kontrabas i perkusja.;"
    "sob;20:00;40;Piwnica Pod Ratuszem;1.2;35"
)


def _write_csv(tmp_path: Path, content: str, filename: str = "events.csv") -> Path:
    file_path = tmp_path / filename
    file_path.write_text(content, encoding="utf-8")
    return file_path


def test_load_main_events_csv():
    events = load_events(DEFAULT_EVENTS_PATH)

    assert len(events) == 40
    assert [event["id"] for event in events] == list(range(1, 41))

    categories_found = {event["kategoria"] for event in events}
    assert categories_found == ALLOWED_CATEGORIES

    for event in events:
        assert set(event.keys()) == set(REQUIRED_COLUMNS)
        assert isinstance(event["id"], int)
        assert isinstance(event["tytul"], str) and event["tytul"]
        assert event["kategoria"] in ALLOWED_CATEGORIES
        assert isinstance(event["opis"], str) and event["opis"]
        assert event["dzien"] in ALLOWED_DAYS
        assert isinstance(event["godzina"], str) and len(event["godzina"]) == 5
        assert isinstance(event["cena_zl"], int) and event["cena_zl"] >= 0
        assert isinstance(event["miejsce"], str) and event["miejsce"]
        assert isinstance(event["odleglosc_km"], float) and event["odleglosc_km"] >= 0.0
        assert isinstance(event["popularnosc"], int) and event["popularnosc"] >= 0


def test_load_demo_fixture_matches_first_ten_events():
    all_events = load_events(DEFAULT_EVENTS_PATH)
    demo_events = load_events(DEMO_EVENTS_PATH)

    assert len(demo_events) == 10
    assert all_events[:10] == demo_events


def test_demo_fixture_reference_values():
    demo_events = load_events(DEMO_EVENTS_PATH)
    by_id = {event["id"]: event for event in demo_events}

    assert by_id[1]["tytul"] == "Wieczór jazzowy w piwnicy"
    assert by_id[1]["cena_zl"] == 40
    assert by_id[1]["odleglosc_km"] == pytest.approx(1.2)

    assert by_id[2]["cena_zl"] == 0
    assert by_id[2]["odleglosc_km"] == pytest.approx(0.5)

    assert by_id[5]["tytul"] == "Gala jazzowa w Łańcucie"
    assert by_id[5]["cena_zl"] == 150
    assert by_id[5]["odleglosc_km"] == pytest.approx(17.0)


def test_missing_file_raises_file_not_found(tmp_path: Path):
    with pytest.raises(FileNotFoundError):
        load_events(tmp_path / "nieistniejacy.csv")


def test_empty_file_raises_value_error(tmp_path: Path):
    csv_path = _write_csv(tmp_path, "")
    with pytest.raises(ValueError, match="pusty"):
        load_events(csv_path)


def test_header_only_raises_value_error(tmp_path: Path):
    csv_path = _write_csv(tmp_path, f"{HEADER}\n")
    with pytest.raises(ValueError, match="żadnych wydarzeń"):
        load_events(csv_path)


def test_missing_required_column_raises_value_error(tmp_path: Path):
    bad_header = ";".join(col for col in REQUIRED_COLUMNS if col != "odleglosc_km")
    csv_path = _write_csv(
        tmp_path,
        f"{bad_header}\n1;Tytuł;koncert;Opis;sob;20:00;40;Miejsce;35\n",
    )
    with pytest.raises(ValueError, match="odleglosc_km"):
        load_events(csv_path)


def test_duplicate_id_raises_value_error(tmp_path: Path):
    csv_path = _write_csv(tmp_path, f"{HEADER}\n{VALID_ROW}\n{VALID_ROW}\n")
    with pytest.raises(ValueError, match="zduplikowane id"):
        load_events(csv_path)


@pytest.mark.parametrize(
    ("bad_row", "expected_fragment"),
    [
        (
            "0;Tytuł;koncert;Opis;sob;20:00;40;Miejsce;1.2;35",
            "id",
        ),
        (
            "1;   ;koncert;Opis;sob;20:00;40;Miejsce;1.2;35",
            "tytul",
        ),
        (
            "1;Tytuł;teatr;Opis;sob;20:00;40;Miejsce;1.2;35",
            "nieznana kategoria",
        ),
        (
            "1;Tytuł;koncert;Opis;pt;20:00;40;Miejsce;1.2;35",
            "nieprawidłowy dzień",
        ),
        (
            "1;Tytuł;koncert;Opis;sob;25:00;40;Miejsce;1.2;35",
            "HH:MM",
        ),
        (
            "1;Tytuł;koncert;Opis;sob;20:00;-10;Miejsce;1.2;35",
            "cena_zl",
        ),
        (
            "1;Tytuł;koncert;Opis;sob;20:00;40;Miejsce;-0.5;35",
            "odleglosc_km",
        ),
        (
            "1;Tytuł;koncert;Opis;sob;20:00;40;Miejsce;1.2;-1",
            "popularnosc",
        ),
        (
            "1;Tytuł;koncert;Opis;sob;20:00;40;Miejsce;1.2",
            "liczba kolumn",
        ),
    ],
)
def test_invalid_row_values_raise_value_error(
    tmp_path: Path, bad_row: str, expected_fragment: str
):
    csv_path = _write_csv(tmp_path, f"{HEADER}\n{bad_row}\n")
    with pytest.raises(ValueError, match=expected_fragment):
        load_events(csv_path)
