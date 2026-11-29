# Planer weekendu

Aplikacja webowa (Python + Flask + PostgreSQL) przygotowywana na przedmioty **Inteligentne Systemy Internetowe** oraz **Systemy rozmyte**. Pozwala przeglądać wydarzenia weekendowe w Rzeszowie i okolicach, wyszukiwać je (BM25), dostawać rekomendacje na podstawie polubień i popularności (TF-IDF + hybryda) oraz oceniać ich dopasowanie do budżetu i odległości za pomocą sterownika rozmytego Mamdaniego (`scikit-fuzzy`).

**Zespół:** Dawid Deryło, Adrian Boroń, Vladyslav Denysiuk

## Struktura projektu

- `app/` - aplikacja Flask, API, baza PostgreSQL, widoki Jinja
- `data/` - plik `events.csv` (40 wydarzeń) i wczytywanie z walidacją
- `search/` - wyszukiwarka (indeks odwrócony + BM25)
- `recommender/` - rekomendacje (TF-IDF, profil użytkownika, popularność)
- `fuzzy/` - system rozmyty Mamdaniego w `scikit-fuzzy`
- `tests/` - testy `pytest` i dane testowe (`fixtures/`)
- `rules/` - zasady pracy w zespole ([git.md](rules/git.md), [project.md](rules/project.md))

Każdy folder modułu zawiera własny plik `README.md` do prowadzenia dokumentacji na bieżąco.

## Szybki start (lokalnie)

Wymagany Python 3.12 lub nowszy.

### macOS / Linux
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
pytest
```

### Windows (PowerShell)
```powershell
py -3 -m venv .venv
.\.venv\Scripts\Activate.ps1
python -m pip install -r requirements.txt
Copy-Item .env.example .env
pytest
```

Szczegółowe zasady pracy z Gitem, środowiskiem i bibliotekami znajdziesz w [rules/git.md](rules/git.md) oraz [rules/project.md](rules/project.md).
