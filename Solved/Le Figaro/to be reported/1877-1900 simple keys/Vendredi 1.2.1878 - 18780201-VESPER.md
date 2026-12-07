# Vendredi 1.2.1878 — 18780201-VESPER

> **🚩 To be reported** — solved 07/12/2026, not yet reported to apprendre-en-ligne.net. **Verification pending:** independent checks of this reading are still running.

![18780201-VESPER](images/18780201-VESPER.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1878/18780201-VESPER.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

VESPER. 3 déçu buff. 56v8639469u8t6769t12f83.

---

## Solution

**Cipher method:** Keyword-numbered digits: the 9 different letters of LANDRECIES become 1-9, and the letters V, U, T, F stay in clear.

**Key:** Digits 1-9 = L A N D R E C I S (keyword LANDRECIES, the town in the Nord). All other letters are in clear.

**18790915-OR — Caesar +9 on the 25-letter alphabet without W**

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | j | k | l | m | n | o | p | q | r | s | t | u | v | x | y | z | a | b | c | d | e | f | g | h | i |

**18801125-7 and 18811016-J — Atbash on the 25-letter alphabet without W**

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | z | y | x | v | u | t | s | r | q | p | o | n | m | l | k | j | i | h | g | f | e | d | c | b | a |

**18770621-LABUNOW — pairs MA GE RO LI PU TY swapped**

| Plain | A | B | C | D | E | F | G | H | I | J | K | L | M | N | O | P | Q | R | S | T | U | V | W | X | Y | Z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | m | b | c | d | g | f | e | h | l | j | k | i | a | n | r | u | q | o | s | y | p | v | w | x | t | z |

**Raw decryption**

> VESPER. 3 déçu buff. REVIENSDESUITECESTLAFIN.

**Plaintext (French)**

> Vesper. 3 déçu buff[et] (?). Reviens de suite, c'est la fin.

**English translation**

> Vesper. 3 [times?] disappointed [at the] buffet (?). Come back at once, it is the end.

**Notes**

- All 23 symbols are read by one rule, and the keyword gives exactly the 9 digits 1-9 (LANDRECIES has 9 different letters).
- French 5-gram score of the plaintext: 107.1, compared with about 95 for an ordinary French sentence (figlib.score). Decoding all other mixed digit-letter ads of the corpus with the same digits gives at most 69, so no other ad fits this key.
- '3 déçu buff.' is left as printed. Under the key, 3 would be N; reading it as a clear number ('3 fois déçu au buffet'?) is an interpretation.

Solved by Daniel Navarro (dnl) - 07/12/2026
