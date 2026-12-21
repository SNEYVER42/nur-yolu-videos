"""Stil kodu -> (ad, setup, draw, post). R1-R5 referanslar, A/B/C/D: 4 liste (85'lik katalogdaki adlarıyla). E01-E40: eski 40'lık siyer kataloğu."""
import importlib

ESKI = ["stil_a", "stil_b", "stil_c", "stil_d", "stil_e"]
YENI = ["st_0_ref", "st_1_a", "st_2_b", "st_3_c", "st_4_d"]

# Kullanıcının seçtiği tarzlar (21.12.2026). Videolarda yalnız bunlar + Gemini görselleri kullanılır.
SECILI = [  # eski 40'lık katalog (siyer, E01-E40) + 85'lik katalog kodları
    "E01", "E02", "E03", "E04", "E05", "E07", "E11", "E15", "E17", "E21", "E22", "E28", "E30", "E31", "E34", "E38", "E39", "E40",
    "R2", "R4", "R5", "A5", "B5", "B6", "B8", "B9", "B13", "B14", "B16", "B19", "B20", "C1", "C2", "C18"]

_K = {}


def _yukle():
    i = 0
    for m in ESKI:
        for s in importlib.import_module(m).STYLES:
            i += 1
            _K[f"E{i:02d}"] = s
    r = 0
    for m in YENI:
        for s in importlib.import_module(m).STYLES:
            kod = s[0].split(" ")[0]
            if kod == "Ref":
                r += 1
                kod = f"R{r}"
            _K[kod] = s


def stil(kod):
    if not _K:
        _yukle()
    if kod not in _K:
        raise KeyError(f"Bilinmeyen stil kodu: {kod}")
    return _K[kod]


if __name__ == "__main__":
    _yukle()
    for k in SECILI:
        print(k, _K[k][0])
