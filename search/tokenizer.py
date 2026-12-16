"""Tokenizacja tekstu wydarzeń i zapytań dla wyszukiwarki BM25."""

import re

# Słowo = ciąg liter lub cyfr (bez podkreślnika), także z polskimi znakami.
TOKEN_PATTERN = re.compile(r"[^\W_]+")

# Minimalna długość tokenu - krótsze słowa (np. "w", "z", "i") odrzucamy.
MIN_TOKEN_LENGTH = 2

# Najczęstsze polskie słowa, które nie niosą treści.
STOP_WORDS = {
    "ale", "by", "być", "bez", "czy", "dla", "do", "go", "ich", "im", "jak",
    "jest", "jego", "jej", "już", "ma", "mi", "na", "nad", "nie", "niż", "od",
    "oraz", "po", "pod", "przed", "przez", "przy", "się", "są", "ta", "tak",
    "te", "tej", "ten", "to", "tu", "tym", "we", "za", "ze", "że", "co", "lub",
    "albo", "też", "także", "który", "która", "które", "jako", "aby", "gdy",
    "bo", "tylko", "każdego", "wszystkie",
}


def tokenize(text: str) -> list[str]:
    """Zamienia tekst na listę tokenów: małe litery, bez stop-słów i krótkich słów."""
    words = TOKEN_PATTERN.findall(text.lower())
    return [word for word in words if len(word) >= MIN_TOKEN_LENGTH and word not in STOP_WORDS]
