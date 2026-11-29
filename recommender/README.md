# Moduł `recommender/`

Tutaj znajduje się silnik rekomendacji wydarzeń łączący podobieństwo treści (TF-IDF + profil użytkownika) z popularnością wydarzeń (hybryda 0,7 / 0,3). Moduł działa niezależnie od Flaska, bazy i pozostałych modułów projektu.

Ten plik uzupełniamy na bieżąco, opisując sposób liczenia oceny, obsługę nowych użytkowników (cold start) oraz format zwracanych wyników.

## Pliki w module

<!-- Dopisuj pliki w miarę powstawania, np.:
- `hybrid.py` - budowa wektorów TF-IDF, profil użytkownika, normalizacja i ocena hybrydowa
-->

- *(do uzupełnienia)*

## Jak liczone są rekomendacje

<!-- Opisz krótko kolejne kroki: wektoryzacja, profil użytkownika, normalizacja `sim`, popularność, wzór końcowy i zachowanie przy 0 polubieniach. -->

- Reprezentacja tekstu (TF-IDF): *(do uzupełnienia)*
- Profil użytkownika i podobieństwo: *(do uzupełnienia)*
- Normalizacja i popularność: *(do uzupełnienia)*
- Cold start (brak polubień): *(do uzupełnienia)*

## Przykład użycia

<!-- Krótki przykład wywołania i opis zwracanych pól (`id`, `score`, `similarity`, `popularity`). -->

```python
# do uzupełnienia
```

## Notatki i decyzje

<!-- Np. dlaczego normalizujemy podobieństwo przed mieszaniem z popularnością i jak widać to w testach. -->

- *(brak wpisów)*
