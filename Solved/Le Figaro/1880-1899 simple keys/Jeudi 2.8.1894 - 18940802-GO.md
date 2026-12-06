# Jeudi 2.8.1894 — 18940802-GO

![18940802-GO](images/18940802-GO.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1894/18940802-GO.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

G. O. — Zplt ljp ot fjdssgt lzpf z ejp ijdg ozlzpf.

---

## Solution

**Cipher method:** Reversed alphabet with an offset (Atbash shifted by two): cipher letter = 23 − plain letter (A=0 … Z=25), so E↔T, I↔P, O↔J, U↔D, S↔F, R↔G, M↔L. The letter A is written as Z (the rule would give X). The same rule turns the header *G. O.* into *R. J.*, which may be the writer's initials.

**Key:** cipher = (23 − plain) mod 26, with A written as Z

| Plain | A | E | I | J | M | O | P | R | S | T | U |
|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | Z | T | P | O | L | J | I | G | F | E | D |

**Raw decryption**

> Aime moi je souffre mais a toi pour jamais.

**Plaintext (French)**

> G. O. — Aime-moi, je souffre, mais à toi pour jamais.

**English translation**

> G. O. — Love me, I am suffering, but I am yours forever.

**Notes**

- Applying the rule mechanically turns every A into Y (*Yime … myis y toi … jymyis*); every other letter follows the rule exactly.

Solved by Daniel Navarro (dnl) - 06/12/2026
