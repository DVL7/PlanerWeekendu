# Zasady pracy nad projektem (Planer weekendu)

Ten dokument zbiera najważniejsze zasady techniczne, żeby kod działał tak samo u każdego (macOS, Windows, Linux; VS Code i PyCharm) i żebyśmy bez stresu przeszli obrony z ISI oraz SR.

---

## 1. Środowisko lokalne (`venv`)

Każdy pracuje w swoim lokalnym środowisku wirtualnym `.venv` (Python 3.12 lub 3.13). Nie instalujemy bibliotek projektu globalnie i nigdy nie commitujemy folderu `.venv/`.

### macOS / Linux (Terminal)
```bash
# 1. Utworzenie środowiska (tylko raz po git clone)
python3 -m venv .venv

# 2. Aktywacja środowiska (przy każdym otwarciu terminala)
source .venv/bin/activate

# 3. Instalacja bibliotek (na start oraz po każdym git pull ze zmianą requirements.txt)
pip install -r requirements.txt
```

### Windows (PowerShell — zalecane)
```powershell
# 1. Utworzenie środowiska (tylko raz po git clone)
py -3 -m venv .venv

# 2. Aktywacja środowiska (przy każdym otwarciu terminala)
.\.venv\Scripts\Activate.ps1

# 3. Instalacja bibliotek
python -m pip install -r requirements.txt
```
*(Jeśli PowerShell zablokuje uruchomienie skryptu aktywacji, wykonaj jednorazowo: `Set-ExecutionPolicy -Scope CurrentUser RemoteSigned` i powtórz krok 2.)*

### Windows (CMD / Wiersz poleceń)
```cmd
py -3 -m venv .venv
.venv\Scripts\activate.bat
python -m pip install -r requirements.txt
```
*(Jeśli na Windowsie komenda `py -3` nie działa, użyj po prostu `python -m venv .venv`.)*

### Wyjście ze środowiska (wszystkie systemy)
```bash
deactivate
```

---

## 2. Dodawanie nowej biblioteki

1. **Sprawdź listę dozwolonych bibliotek.** W projekcie korzystamy z prostego, ustalonego zestawu:
   - `flask`, `python-dotenv`, `psycopg[binary]`
   - `scikit-learn`, `scikit-fuzzy`, `scipy`, `networkx`, `pandas`, `numpy`
   - `pytest`
2. **Chcesz dodać coś spoza listy?** Najpierw napisz na grupie zespołu i upewnij się, że naprawdę jest potrzebne. Trzymamy się zasady: zero zbędnych narzędzi (bez ORM, bez Elasticsearcha, bez LLM, bez frameworków JS).
3. **Jak zapisać bibliotekę do `requirements.txt`:**
   - Zainstaluj paczkę lokalnie w aktywnym `.venv`:
     - **macOS / Linux:** `pip install nazwa-paczki`
     - **Windows (PowerShell / CMD):** `python -m pip install nazwa-paczki`
   - **NIE uruchamiaj `pip freeze > requirements.txt`!** `pip freeze` wrzuca dziesiątki podzależności i paczek specyficznych dla jednego systemu (np. samego Windowsa albo macOS), przez co instalacja potrafi się wywalić u reszty zespołu albo w Dockerze.
   - Zamiast tego **dopisz ręcznie jedną linijkę** z nazwą głównej biblioteki (ew. minimalną wersją) do `requirements.txt`, np.:
     ```txt
     python-dotenv>=1.0
     ```
   - Wspomnij w opisie Pull Requesta, że doszła nowa paczka — wtedy reszta zespołu wie, że po `git pull` trzeba uruchomić `pip install -r requirements.txt` (lub `python -m pip install -r requirements.txt` na Windowsie).

---

## 3. Język nazw w kodzie i danych

Trzymamy się jednej, spójnej konwencji:
- **Po angielsku:** nazwy plików, folderów, klas, funkcji i zmiennych  
  *(np. `load_events`, `bm25_score`, `hybrid_recommender`, `WeekendFuzzyEngine`)*.
- **Po polsku:** komentarze w kodzie, teksty na stronie (UI), nazwy kolumn w CSV, parametry URL i klucze JSON  
  *(np. `tytul`, `cena_zl`, `budzet`, `start`, `dopasowanie`, `dlaczego`)*.

---

## 4. Granice między modułami (ważne!)

Struktura projektu dzieli kod na niezależne moduły:
- `data/` — wczytywanie i walidacja `events.csv`
- `search/` — wyszukiwarka BM25
- `recommender/` — polecajka TF-IDF + hybryda
- `fuzzy/` — system rozmyty (`scikit-fuzzy`)
- `app/` — Flask API, baza PostgreSQL, strony Jinja

**Kluczowa zasada:** moduły `search/`, `recommender/` i `fuzzy/` **nie importują się nawzajem** oraz nie importują Flaska ani bazy danych. Łączy je dopiero warstwa API w `app/`.  
Dzięki temu każdy może rozwijać i testować swój moduł niezależnie od reszty.

---

## 5. Prostota kodu (pod obrony ISI i SR)

- Kod ma być prosty i czytelny — każda osoba z zespołu musi rozumieć swój kod i umieć go wytłumaczyć na obronie.
- Nie używamy zbędnych wzorców i „magicznych” abstrakcji. Jeśli coś da się napisać w 15 czytelnych linijkach — piszemy prosto.
- Algorytmy na ISI (indeks odwrócony, BM25, profil użytkownika, normalizacja i hybryda) piszemy sami.
- Moduł SR (`fuzzy/`) piszemy czytelnie w `scikit-fuzzy`, z osobnymi plikami na zmienne, reguły, silnik i wyjaśnienia — żeby na obronie SR łatwo zmienić np. zakres zmiennej albo kształt funkcji przynależności w jednej linijce.

---

## 6. Testy przed wysłaniem zmian

- Przed otwarciem Pull Requesta zawsze uruchom testy w aktywnym `.venv`:
  - **macOS / Linux:** `pytest` *(lub `python3 -m pytest`)*
  - **Windows (PowerShell / CMD):** `pytest` *(lub `python -m pytest`)*
- Nie otwieramy PR z niedziałającymi (czerwonymi) testami.
- Gdy dodajesz nową funkcję lub naprawiasz błąd, dopisz krótki test w folderze `tests/` (dla szybkich testów korzystamy z małego zestawu `tests/fixtures/events_demo.csv`).

---

## 7. Sekrety, hasła i plik `.env`

- **Nigdy** nie wpisuj haseł do bazy ani `FLASK_SECRET_KEY` na sztywno w kodzie i **nigdy** nie commituj pliku `.env`.
- Lokalnie kopiujesz `.env.example` → `.env` i tam ustawiasz swoje wartości:
  - **macOS / Linux:** `cp .env.example .env`
  - **Windows (PowerShell):** `Copy-Item .env.example .env`
  - **Windows (CMD):** `copy .env.example .env`
- Jeśli dodajesz w kodzie nową zmienną środowiskową, dopisz ją też (z przykładową, fałszywą wartością) do pliku `.env.example`, żeby reszta zespołu wiedziała, co ustawić.

---

## 8. Kodowanie znaków i praca na różnych systemach

- Wszystkie pliki (szczególnie `data/events.csv` z polskimi znakami) zapisujemy w **UTF-8**.
- Końce linii w repo to zawsze **LF** — pilnuje tego plik `.gitattributes`.
- Ścieżki do plików w Pythonie budujemy przez `pathlib.Path` (np. `Path("data") / "events.csv"`), a nie przez ręczne sklejanie z `\` lub `/`, żeby kod działał identycznie na Windowsie, macOS i Linuxie.
- Nie zmieniamy ustawień repo pod konkretny edytor — foldery `.vscode/` i `.idea/` są ignorowane w `.gitignore`, więc każdy może używać VS Code lub PyCharma ze swoją konfiguracją.
