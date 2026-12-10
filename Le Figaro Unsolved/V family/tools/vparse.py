"""Shared parser for the V ads (design / morphology study).

Every printed token is classified as:
  WDAY  first-word weekday a?o (Abo..Ako)            NUM   a?o number in the body (1-17)
  DATE  b+V1+C+V2 with (V1,V2) in (a,o)(e,a)(i,u)(o,i) day = 18+17*V1+C
  CODE  stem + slot consonant + ending vowel (+ optional plural s)
  CLEAR clear French word / abbreviation            SHIFT  +6 Caesar word (read in evidence.md)
  UNK   anything else (unread)

Two modes:
  printed  : tokens exactly as transcribed in v_ads.txt (only the obvious word split ad.lardo).
  emended  : the misprint emendations listed in EMEND applied (each is flagged; see report).

Code-word shape: the stem is given by STEMS; ca?ro and di?ro put the slot consonant BEFORE the 'r'.
Slot numbers 1-17 in the order b c d f g j k l m n p r s t v x z (CONS).
"""
import os
import re

CONS = "bcdfgjklmnprstvxz"
HERE = os.path.dirname(os.path.abspath(__file__))
ADS = os.path.join(HERE, "v_ads.txt")

STEMS = ["lar", "dri", "fra", "fle", "gal", "des", "mi", "nu", "ru", "du", "er", "es", "ga", "to",
         "ce", "co", "da", "or", "ar"]
INFIX = ["ca", "di"]          # ca?ro, di?ro

SHIFT6 = {"yhliony", "muay", "hycay", "lyjim", "vihbyom", "zuvly", "pcyh", "zyl", "zlcmyol", "wbuox",
          "xicanm", "utay", "lhoay", "mudy", "nloyf", "licm"}
# Unread non-code words (fail +6; see structure.md) - kept as UNK
UNREAD = {"zionaly", "myvyl", "nbyke", "insals", "nyvro", "lafcc", "rhhm", "tarco", "joc", "nlea",
          "pot", "mir", "kleur", "galua", "franta", "arejo", "joc"}

# Emendations (misprints): printed -> list of intended tokens, with a reason. Applied only in 'emended' mode.
EMEND = {
    "anodrilo": (["ano", "drilo"], "missing space (scan 0809 shows one word)"),
    "alepo": (["flepo"], "frame 'drito larso _ ca?ro' (0806, 0830 flebo; 0903 flepo)"),
    "hrada": (["frada"], "h for f; frada is frequent (9x)"),
    "mjpo": (["mipo"], "j for i"),
    "mijs": (["mijo"], "s for o (0902 scan)"),
    "galbe": (["galbo"], "e for o (0902 scan)"),
    "erdc": (["erdo"], "c for o (1015-A scan)"),
    "diriko": (["driko"], "extra i (0814 scan)"),
    "galkio": (["galko"], "extra i"),
    "tjo": (["ajo"], "0920 is a Sunday: Ajo expected as first word"),
    "flézo": (["flezo"], "accent"),
    "ézi": (["ezi"], "accent"),
    "bign": (["bigu"], "turned u (n); 0912 = Sat 12 Sept = bigu (new reading)"),
    "bijo": (["biju"], "o for u; biju = 13 Sept, the day after (new reading)"),
    "tonj": (["touj"], "turned u (n); TOUJ[OURS] in clear 3x elsewhere"),
    "tarco": (["larco"], "t for l; 'tarco frada' (0819) ~ 'larco frada' (1016-A)"),
    "mufa": (["nufa"], "m for n; 'flebo mufa' (0821) ~ 'flezo nufa' (0825)"),
    "ergoe": (["ergo"], "extra e (0910)"),
}


def parse_word(w, first=False):
    """Return dict(kind, stem, slot, end, plural, num) for one lowercase word."""
    d = dict(kind="UNK", stem=None, slot=None, end=None, plural=False, num=None)
    if re.fullmatch(r"a[bcdfgjklmnprstvxz][oa]", w):
        d.update(kind="WDAY" if first else "NUM", stem="a", slot=CONS.index(w[1]) + 1, end=w[2],
                 num=CONS.index(w[1]) + 1)
        return d
    m = re.fullmatch(r"b([aeiou])([bcdfgjklmnprstvxz])([aeiou])", w)
    if m and (m.group(1), m.group(3)) in {("a", "o"), ("e", "a"), ("i", "u"), ("o", "i")}:
        d.update(kind="DATE", stem="b" + m.group(1), slot=CONS.index(m.group(2)) + 1, end=m.group(3),
                 num=18 + 17 * "aeio".index(m.group(1)) + CONS.index(m.group(2)))
        return d
    if w in SHIFT6:
        d.update(kind="SHIFT")
        return d
    if w in UNREAD:
        return d
    if w in ("midi",):          # 'après midi' (0808), clear
        d.update(kind="CLEAR")
        return d
    for s in INFIX:
        m = re.fullmatch(s + r"([bcdfgjklmnprstvxz])r([aeiou])(s?)", w)
        if m:
            d.update(kind="CODE", stem=s + "·r", slot=CONS.index(m.group(1)) + 1, end=m.group(2),
                     plural=bool(m.group(3)))
            return d
    for s in sorted(STEMS, key=len, reverse=True):
        m = re.fullmatch(s + r"([bcdfgjklmnprstvxz])([aeiou])(s?)", w)
        if m:
            d.update(kind="CODE", stem=s, slot=CONS.index(m.group(1)) + 1, end=m.group(2),
                     plural=bool(m.group(3)))
            return d
    # e?o / e?i style words without inserted letter (eno, ezi), mi?o with h (miho)
    m = re.fullmatch(r"(e|mi)([bcdfghjklmnprstvxz])([aeiou])", w)
    if m:
        c = m.group(2)
        d.update(kind="CODE", stem=m.group(1), slot=(CONS.index(c) + 1) if c in CONS else None,
                 end=m.group(3))
        return d
    d.update(kind="CLEAR")
    return d


def load(mode="emended"):
    """List of (ref, [token dict]) for the 56 ads. Token dict has printed, word, pos, n, emended + parse."""
    out = []
    for line in open(ADS, encoding="utf-8"):
        ref, ct = line.rstrip("\n").split(" | ", 1)
        raw = re.findall(r"[A-Za-zÀ-ÿ']+", ct)
        # drop the V heading and V signature; keep 'A'-ad first words as printed
        if raw and raw[0] == "V":
            raw = raw[1:]
        if raw and raw[-1] == "V":
            raw = raw[:-1]
        toks = []
        for p in raw:
            w = p.lower()
            if mode == "emended" and w in EMEND:
                for x in EMEND[w][0]:
                    toks.append((p, x, True))
            else:
                toks.append((p, w, False))
        n = len(toks)
        res = []
        for i, (p, w, em) in enumerate(toks):
            d = parse_word(w, first=(i == 0))
            d.update(printed=p, word=w, pos=i, n=n, emended=em, ref=ref)
            res.append(d)
        out.append((ref, res))
    return out


def label(t):
    """Short label for context printing."""
    if t["kind"] == "CODE":
        return t["word"]
    if t["kind"] in ("NUM", "WDAY"):
        return f"{t['word']}#{t['num']}"
    if t["kind"] == "DATE":
        return f"{t['word']}@{t['num']}"
    if t["kind"] == "SHIFT":
        return t["word"] + "+6"
    return t["word"].upper()


if __name__ == "__main__":
    import collections
    import sys
    sys.stdout.reconfigure(encoding="utf-8")
    for mode in ("printed", "emended"):
        ads = load(mode)
        c = collections.Counter(t["kind"] for _, ts in ads for t in ts)
        print(mode, sum(c.values()), "tokens", dict(c))
    ads = load("emended")
    print("\nUNK and CLEAR tokens:")
    cc = collections.Counter((t["kind"], t["word"]) for _, ts in ads for t in ts if t["kind"] in ("UNK", "CLEAR"))
    print(sorted(cc.items()))
