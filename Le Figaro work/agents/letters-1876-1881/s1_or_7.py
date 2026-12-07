from lib import *

ct = F.ads(["18790915-OR"])[0]["ct"]
print(ct)
for t in toks(ct):
    print(t, caesar(t, -9), F.is_word(caesar(t, -9)))
print()
ct = F.ads(["18801125-7"])[0]["ct"]
print(ct)
for t in toks(ct):
    print(t, atbash(t), F.is_word(atbash(t)))
