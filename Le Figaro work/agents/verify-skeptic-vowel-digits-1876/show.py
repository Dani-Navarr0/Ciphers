import sys, io, contextlib
buf = io.StringIO()
with contextlib.redirect_stdout(buf):
    src = open("test_key.py").read().split('print("\n== 1. claimed key ==")')[0]
    exec(src)
for ks in ["AIEOUHJKLRSTV", "AEIOUBCDFRSTV"]:
    k = dict(zip("123456789abcd", ks))
    out = []
    for t in ALLTOK:
        p = dec_token(t, k)
        tag = "W" if (len(p) >= 3 and p in WORDS) else ("P" if len(p) >= 4 and p in PREFIX else "")
        out.append(p + ("/" + tag if tag else ""))
    print(ks, " ".join(out))
