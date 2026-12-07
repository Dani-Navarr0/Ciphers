"""Side checks: weekdays, all keys on azkzi / rue / lux / j, 18860415-ArH with Caesar +1, claimed keys verbatim."""
import datetime
import re

A25 = "ABCDEFGHIJKLMNOPQRSTUVXYZ"
A26 = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"


def atb25(w):
    return "".join(A25[24 - A25.index(c)] if c in A25 else c for c in w.upper())


def sh25(w, s):  # plain = cipher + s
    return "".join(A25[(A25.index(c) + s) % 25] if c in A25 else c for c in w.upper())


def sh26(w, s):
    return "".join(A26[(A26.index(c) + s) % 26] if c in A26 else c for c in w.upper())


for d in [(1882, 4, 6), (1882, 4, 13), (1882, 4, 18), (1882, 4, 21), (1882, 4, 28), (1882, 5, 5), (1882, 5, 12),
          (1884, 5, 20), (1884, 5, 25), (1884, 8, 6), (1883, 7, 25)]:
    print(d, datetime.date(*d).strftime("%A"))

print("\nazkzi all shifts 25:", [sh25("azkzi", s) for s in range(25)])
print("azkzi all shifts 26:", [sh26("azkzi", s) for s in range(26)])
print("azkzi atbash25:", atb25("azkzi"))
print("\nAtbash25: rue ->", atb25("rue"), "| lux ->", atb25("lux"), "| j ->", atb25("j"), "| chan ->", atb25("chan"),
      "| jam ->", atb25("jam"), "| Rap ->", atb25("Rap"), "| vs ->", atb25("vs"), "| lett ->", atb25("lett"))
print("lux all shifts 25:", [sh25("lux", s) for s in range(25)])
print("\n18860415-ArH words, Caesar -1 (plain = cipher - 1) on 25:")
for w in "Merci d. v. sou. m. bnpres n'éta. dc p. q. kfrepr v.? Ar H".replace("'", " ").split():
    w = re.sub(r"[^A-Za-z]", "", w)
    if w:
        print("  ", w, "->", sh25(w, -1), sh25(w, 1), atb25(w))
print("\nclaimed:")
print(" 06", atb25("jqfqu"), atb25("lux"), atb25("j"))
print(" 13", atb25("qlef"), atb25("uxhqh"))
print(" 18", [atb25(t) for t in "ke jz lq jnefk zdzl rue".split()])
print(" AZ15", [sh25(t, 8) for t in "dvlj R Navff hgmj Egkrjl Ct".split()])
print(" ArH", [sh25(t, -1) for t in "gpvx qpvx bmmfs nfsdsf AH".split()])
print(" 0725", [sh25(t, -4) for t in "Aszhvemx ehvixxi azkzi Alberti".split()])
