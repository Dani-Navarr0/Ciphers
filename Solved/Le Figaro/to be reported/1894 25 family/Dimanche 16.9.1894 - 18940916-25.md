# Dimanche 16.9.1894 — 18940916-25

> **🚩 To be reported** — solved 06/12/2026, not yet reported to apprendre-en-ligne.net.

![18940916-25](images/18940916-25.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1894/18940916-25.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

25. Gv vy yvclofpy udif? vrxv dlgq, gqhdpxu vxegudhu, mg x'cloh gx v'hpzqlg ecluhtv.

---

## Solution

**Cipher method:** Vigenère cipher with a two-letter key, *CD*: the letters are shifted by 2 and by 3 alternately along the 25-letter alphabet without W (A→c, B→d ... then A→d, B→e ...). The alternation runs through the whole message, across spaces and apostrophes; word breaks are kept. A few letters are wrong, and in 18940909 the alternation slips once.

**Key:** Vigenère, key CD (shifts 2, 3 alternately) on the 25-letter alphabet without W

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Odd letters (+2) | c | d | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z | a | b |
| Even letters (+3) | d | e | f | g | h | i | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z | a | b | c |

**Raw decryption**

> 25. ES TU VSAIMCNU SAGC? TOUS BIEN, ENFANTS SUBERBES, JE T'AIME ET T'ENVOIE BAISERS.

**Plaintext (French)**

> 25. Es-tu vraiment(?) sage(?) ? Tous bien, enfants superbes, je t'aime et t'envoie baisers.

**English translation**

> 25. Are you really(?) good(?)? All are well, the children are splendid, I love you and send you kisses.

**Notes**

- `yvclofpy udif` decrypts to *vsaimcnu sagc*: read *vraiment sage* with three wrong letters. `vxegudhu` is *suberbes* (*superbes*).
- One of 5 ads headed *25.*, September-October 1894, with this key: a husband writing to his wife about their children.

Solved by Daniel Navarro (dnl) - 06/12/2026
