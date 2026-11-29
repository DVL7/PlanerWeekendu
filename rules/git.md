# Zasady pracy z Gitem i GitHub Projects

Ten dokument opisuje, jak wspólnie pracujemy na repozytorium `PlanerWeekendu`, żeby nie nadpisywać sobie nawzajem kodu i utrzymywać porządek przed obronami ISI i SR.

---

## 1. Złota zasada

**Nie robimy bezpośrednich pushów na gałąź `main`.**  
`main` zawsze powinno zawierać działający kod. Każdą nową rzecz (funkcję, poprawkę, testy, dokumentację) robimy na osobnym branchu i łączymy z `main` przez **Pull Request (PR)**.

---

## 1a. Jednorazowa konfiguracja i różnice macOS / Linux vs Windows

Wszystkie podstawowe komendy `git` (`git checkout`, `git pull`, `git add`, `git commit`, `git push`, `git fetch`, `git merge`) są **identyczne** na macOS, Linuxie i Windowsie (PowerShell, Git Bash, CMD). W `git add` na każdym systemie działa ukośnik `/` (np. `git add search/bm25.py`).

### Jednorazowe ustawienie autora commitów (raz na komputerze)
- **macOS / Linux / Windows:**
  ```bash
  git config --global user.name "Imię Nazwisko"
  git config --global user.email "twoj@email.com"
  ```

### Końce linii
Plik `.gitattributes` w repo automatycznie pilnuje końców linii `LF` na każdym systemie — nie trzeba tego ręcznie naprawiać przy commitach. Na Windowsie najwygodniej korzystać z **PowerShell** lub **Git Bash** (zainstalowanego razem z Git for Windows).

### Podgląd plików (w tym ukrytych, np. `.gitignore`, `.env`)
- **macOS / Linux (Terminal) i Windows (Git Bash):**
  ```bash
  ls -la
  ```
- **Windows (PowerShell):**
  ```powershell
  ls -Force
  ```
- **Windows (CMD):**
  ```cmd
  dir /a
  ```

---

## 2. Jak nazywać branche

Nazwy piszemy małymi literami, bez polskich znaków, słowa oddzielamy myślnikiem (`-`).  
Używamy prostego prefiksu na początku:

| Prefiks | Kiedy używać | Przykład |
|---|---|---|
| `feat/` | Nowa funkcja lub moduł | `feat/search-bm25`, `feat/data-events` |
| `fix/` | Poprawka błędu | `fix/empty-query-error` |
| `test/` | Dodanie lub poprawa testów | `test/fuzzy-coverage` |
| `docs/` | Zmiany w dokumentacji (`README`, `rules`, `PLAN`) | `docs/readme-demo` |
| `chore/` | Konfiguracja, zależności, porządki | `chore/update-requirements` |

**Zasada:** 1 zadanie (issue) = 1 branch.

---

## 3. Praca nad zadaniem — krok po kroku

### Krok 1: Zaktualizuj `main` i utwórz swój branch
Zanim zaczniesz pisać kod, zawsze pobierz najnowszą wersję projektu:
```bash
git checkout main
git pull origin main
git checkout -b feat/nazwa-zadania
```

### Krok 2: Pracuj i rób małe commity
Zanim zrobisz commit, sprawdź co dokładnie zmieniasz:
```bash
git status
git diff
```
Dodaj pliki i zrób commit:
```bash
git add ścieżka/do/pliku
git commit -m "feat: krótki opis zmiany"
```

### Krok 3: Wyślij branch na GitHuba
```bash
git push -u origin feat/nazwa-zadania
```
*(Przy kolejnych pushach na ten sam branch wystarczy samo `git push`.)*

### Krok 4: Otwórz Pull Request (PR) na GitHubie
1. Wejdź na GitHuba i kliknij **Compare & pull request** (baza: `main` ← Twój branch).
2. Napisz krótko:
   - co zostało zrobione,
   - jak to sprawdzić (np. jaką komendą odpalić testy),
   - dopisz `Closes #<numer-zadania>` (np. `Closes #4`), żeby GitHub sam zamknął powiązane issue po zmergowaniu.
3. Poproś jedną osobę z zespołu o szybkie sprawdzenie (review).
4. Po akceptacji i zielonych testach kliknij **Merge pull request**, a potem **Delete branch** na GitHubie.

### Krok 5: Posprzątaj lokalnie po mergu
```bash
git checkout main
git pull origin main
git branch -d feat/nazwa-zadania
```

---

## 4. Jak pisać dobre commity

- **Jeden commit = jedna logiczna zmiana.** Nie wrzucaj w jeden commit np. pliku CSV, wyszukiwarki i zmian w CSS.
- **Konkretny opis:** zamiast `fix`, `update` czy `działa`, napisz co faktycznie się zmieniło.
- **Prosty format:** `typ: krótki opis` (te same prefiksy co przy branchach):
  - `feat: add BM25 search index`
  - `feat: load and validate events.csv`
  - `fix: return 400 when search query is empty`
  - `test: add coverage test for fuzzy rules`
  - `docs: add demo steps to README`
  - `chore: add pytest to requirements.txt`
- **Nie commituj śmieci i sekretów:** nigdy nie dodawaj `.env`, `.venv/`, `__pycache__/`, `.DS_Store` ani plików IDE (pilnuje tego `.gitignore`, ale zawsze rzuć okiem na `git status`).

---

## 5. Praca z GitHub Projects (tablica zadań)

Wszystkie zadania trzymamy na tablicy **GitHub Projects**, żeby każdy wiedział, kto nad czym pracuje i żeby nie dublować pracy.

Przepływ karty zadania:
1. **`Todo`** — zadania gotowe do wzięcia.
2. **`In Progress`** — gdy zaczynasz pracę nad zadaniem:
   - przypisz się do niego (**Assignees** → Ty),
   - przesuń kartę do **`In Progress`**.
3. **`In Review`** — gdy otworzysz Pull Request:
   - wpisz `Closes #<numer>` w opisie PR,
   - przesuń kartę do **`In Review`** i daj znać zespołowi.
4. **`Done`** — po zmergowaniu PR do `main` zadanie przechodzi do **`Done`**.

**Wskazówka:** staraj się nie brać na raz 3 zadań do `In Progress` — lepiej skończyć i zmergować jedno, a potem wziąć kolejne.

---

## 6. Jak zaktualizować swój branch, gdy `main` poszedł do przodu

Jeśli podczas Twojej pracy ktoś inny zmergował zmiany do `main` (albo GitHub pokazuje konflikt w PR):
```bash
git fetch origin
git merge origin/main
```
- Jeśli nie ma konfliktów — odpal `pytest` i zrób `git push`.
- Jeśli pojawi się konflikt — otwórz plik w VS Code / PyCharm, wybierz poprawną wersję, zapisz plik, odpal `pytest`, a potem:
```bash
git add .
git commit -m "chore: resolve merge conflicts with main"
git push
```
Jeśli nie masz pewności, jak rozwiązać konflikt w cudzym pliku — napisz do autora tego pliku, zanim coś skasujesz.
