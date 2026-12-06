# Dimanche 9.9.1894 — 18940909-25

> **🚩 To be reported** — solved 06/12/2026, not yet reported to apprendre-en-ligne.net.

![18940909-25](images/18940909-25.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1894/18940909-25.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

25. Ci hocfjdv elgq hlplg x'cloh olmog ecluhtv.

---

## Solution

**Cipher method:** Vigenère cipher with a two-letter key, *CD*: the letters are shifted by 2 and by 3 alternately along the 25-letter alphabet without W (A→c, B→d ... then A→d, B→e ...). The alternation runs through the whole message, across spaces and apostrophes; word breaks are kept. A few letters are wrong, and in 18940909 the alternation slips once.

**Key:** Vigenère, key CD (shifts 2, 3 alternately) on the 25-letter alphabet without W

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Odd letters (+2) | c | d | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z | a | b |
| Even letters (+3) | d | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z | a | b | c |

**Raw decryption**

> 25. AF FLACHAT CIEN FINIE T'AIME MIKLE BAISERS.

**Plaintext (French)**

> 25. Af[faire] Flachat bien finie. T'aime, mille baisers.

**English translation**

> 25. The Flachat business is well finished. Love you, a thousand kisses.

**Notes**

- The alternation of the shifts slips once, before *elgq*; `elgq` decrypts to *cien* (*bien*) and `olmog` to *mikle* (*mille*).
- *Af.* is read as *affaire*; *Flachat* is a name.
- One of 5 ads headed *25.*, September-October 1894, with this key: a husband writing to his wife about their children.

Solved by Daniel Navarro (dnl) - 06/12/2026
