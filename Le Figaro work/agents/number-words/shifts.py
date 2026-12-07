"""Test alphabet-position + k (26 / 25 letters, forward / backward) on the number-word ads."""
import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
sys.stdout.reconfigure(encoding="utf-8", errors="replace")
import figlib as F

# enciphered words, as lists of numbers (hand-tokenized from corpus.json)
ADS = {
    "18750826-Souci": "24.3.9.1|5.3.7|11.57.1.5.7.1.0|11.4.0|6.13.1.0",
    "18750923-5": "1.0.4.7|11.4.0.7|13.1.9.24.0.1.24.7|1.20.0.7|5.3.7|7.9.17.3.7.1.8|24.3.9.1|57.1|28|8.4.7.2.1",
    "18761114-DEFG": "19.14.2.4|15.7|16.12.5.4.7.8|24.7",
    "18770412-OPQ": "20.7.3.5.2.1|15.2.14.20.2|3.2.8.6.3.7.1.2.24|20.7.14|12.7.14.8|7.9|20.7.3.2",
    "18771006-OPQ": "19.24.7.4.2.7.8|5.8.2|6.13.7.3.6.1",
    "18771009-OPQ": "23.5.9.14|15.7.14.20.2",
    "18790819-CHARLES": "6.18.22|3.8.14.2|11|3.22.6.20.3.9.3.143.14|22.1.2.1.3|23|2|13|14|3",
    "18800807-7": "32.16.23.12.24|30.16.19.23|21.29.17.18.23|8.14.29|10.29.31|21.8.31.19|19.29.24|15.23",
    "18821010-LINETTE": "19.3.2.16.6.2.23.4.3.14.2.17.2.5.19.18.6.2.7.9.1.10.19.3.16",
    "18930317-EG": "29.14.7.18.27|29.19.28.26|29.19.14.25",
    "18980917": "24|19.25.6|17.9|24.25.9|13.17.20|26|13.18.23.13",
    "18990223": "18.14.7.23.20.7|3.24|22|22.3|5.10.7.20.11.22|21.17.23",
    "19000625-2": "2.7.15.7|9|2.1.8.2|17.10.9.4|9.13.17|8.6|4.5.5.9.2.13.7.5.9.2.17.9|17.10.4.13.17.9",
    "19000715": "23.9.4.7|1.7.10.17.7|7.5.7.2.21.7|2.8|5.7.17.4.2",
}


def words(ref):
    return [[int(x) for x in w.split(".")] for w in ADS[ref].split("|")]


def alph(n25):
    return "ABCDEFGHIJKLMNOPQRSTUVXYZ" if n25 else "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def dec(ws, k, n25, back, wrap):
    a = alph(n25)
    L = len(a)
    out = []
    for w in ws:
        s = ""
        for n in w:
            i = (n - k) if not back else (k - n)
            if wrap:
                i %= L
            s += a[i] if 0 <= i < L else "?"
        out.append(s)
    return out


if __name__ == "__main__":
    for ref in ADS:
        ws = words(ref)
        res = []
        for n25 in (0, 1):
            for back in (0, 1):
                for k in range(-30, 80):
                    for wrap in (0, 1):
                        d = dec(ws, k, n25, back, wrap)
                        if any("?" in x for x in d):
                            continue
                        txt = "".join(d)
                        sc = F.score(txt)
                        hits = sum(len(x) for x in d if F.is_word(x)) / len(txt)
                        res.append((sc + 40 * hits, sc, hits, n25, back, k, wrap, " ".join(d)))
        res.sort(reverse=True)
        print("=" * 20, ref)
        seen = set()
        for r in res[:6]:
            if r[-1] in seen:
                continue
            seen.add(r[-1])
            print(f"{r[0]:6.1f} sc={r[1]:5.1f} hits={r[2]:.2f} n25={r[3]} back={r[4]} k={r[5]} wrap={r[6]} | {r[7]}")
