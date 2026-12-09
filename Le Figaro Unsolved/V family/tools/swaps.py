"""List places where the same neighbouring words surround a code word in one V ad and a clear word in another.
python -I swaps.py [-n]  (reads v_ads.txt next to this file; -n first replaces proven code words and
                         abbreviations by their clear form: drizo -> etre, flebo -> retour, touj -> toujours ...)
Output: left-context size, right-context size, context, then the (word, ad) fillers."""
import collections, os, re, sys
EQ = {"drizo": "etre", "être": "etre", "flebo": "retour", "ret": "retour", "touj": "toujours", "tonj": "toujours",
      "att": "attends", "av": "avec", "enc": "encore", "supp": "supplie", "suppl": "supplie", "pr": "pour",
      "abs": "absolument", "absol": "absolument", "alepo": "flepo", "muay": "sage", "mudy": "sage", "utay": "ange",
      "maint": "maintenant"}
NORM = "-n" in sys.argv[1:]
HERE = os.path.dirname(os.path.abspath(__file__))
CODE = re.compile(r"(lar|dri|fra|gal|ga|fle|nu|mi|er|es|des|ca.r|di.r|ru|du|to|ce|co|da|or|ar|b[aeiou]|a)"
                  r"[bcdfgjklmnprstvxz][oaiue]s?")
ads = []
for line in open(os.path.join(HERE, "v_ads.txt"), encoding="utf8"):
    ref, text = line.split("|", 1)
    words = [w.strip(".,;:!?—-").lower() for w in text.split()]
    words = [w for w in words if w and w != "v"]
    ads.append((ref.strip()[4:8], [EQ.get(w, w) for w in words] if NORM else words))
for left, right in ((1, 0), (0, 1), (1, 1), (2, 0), (0, 2), (2, 1), (1, 2)):
    ctx = collections.defaultdict(list)
    for ref, w in ads:
        for i in range(left, len(w) - right):
            ctx[(tuple(w[i - left:i]), tuple(w[i + 1:i + 1 + right]))].append((w[i], ref))
    for (l, r), fill in ctx.items():
        kinds = {bool(CODE.fullmatch(x)) for x, _ in fill}
        if kinds == {True, False} and len({x for x, _ in fill}) <= 4:
            print(left, right, " ".join(l), "_", " ".join(r), "|", sorted(fill))
