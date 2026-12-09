# Vendredi 17.3.1893 — 18930317-EG

> **🚩 To be reported** — solved 09/12/2026, not yet reported to apprendre-en-ligne.net. **Verification pending:** independent checks of this reading are still running.

![18930317-EG](images/18930317-EG.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1893/18930317-EG.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

EG. — Merci de votre précieuse lettre. C'est entendu. Un ami 29.14.7.18.27 — 29.19.28.26 — 29.19.14.25. Demain.\nAdresser lettres à M. Gaston Calmette, au Figaro.

---

## Solution

**Cipher method:** Numbers for letters, increasing with the alphabet (straight alphabet with extra numbers for some letters); full stops join letters, dashes separate words; rest in clear

**Key:** E=7 I=14 N=18 O=19 R=25 S=26 T=27 U=28 V=29 (numbers increase with the alphabet)

**18930317-EG — alphabet numbered in order with extra numbers for some letters: E=7 I=14 N=18 O=19 R=25 S=26 T=27 U=28 V=29**

| Plain | E | I | N | O | R | S | T | U | V |
|---|---|---|---|---|---|---|---|---|---|
| Cipher | 7 | 14 | 18 | 19 | 25 | 26 | 27 | 28 | 29 |

Only these nine numbers occur; the other letters' numbers (and which letters own the extra numbers 1-6, 8-13, 15-17, 20-24) are not attested.

**Raw decryption**

> EG. — Merci de votre précieuse lettre. C'est entendu. Un ami VIENT — VOUS — VOIR. Demain. Adresser lettres à M. Gaston Calmette, au Figaro.

**Plaintext (French)**

> E G. — Merci de votre précieuse lettre. C'est entendu. Un ami vient vous voir. Demain. Adresser lettres à M. Gaston Calmette, au Figaro.

**English translation**

> E G. — Thank you for your precious letter. Agreed. A friend is coming to see you. Tomorrow. Address letters to M. Gaston Calmette, at the Figaro.

**Notes**

- Evidence (agents/number-words/mono_search.py, CCT French word list of 90,731 words): with a free substitution key the three words have more than 5,000 dictionary readings (capped), so a free key proves nothing; with the constraint that the key is order-preserving (numbers increase with the alphabet, homophones allowed) only 7 readings exist, four of them vient/viens vous voir/vois, and 'vient vous voir' is the only grammatical one ('Un ami vient vous voir. Demain.'). The other 3 are dictionary noise (SEDIN SION SIEN). English, German, Portuguese, Italian and Spanish lists give only noise under the same constraint (WECHT WHUP WHEN, TECHO TIPO TIEN ...).
- A random 9-letter assignment is monotonic in the alphabet with probability 1/9! = 1/362,880; the reading's key is strictly increasing, which is why it is reported although the key's full rule (which letters own the extra numbers 1-6, 8-13, 15-17, 20-24) is not recoverable from one ad; marked uncertain for that reason.
- Not the AVRIL word-initial system (numbers 27-29 exceed the 26 alphabet positions); no shift of the 26- or 25-letter alphabet reads it; keyword alphabets (65,416 keywords, bases 1 and 7) read nothing.
- Scan checked: transcription matches.

Solved by Daniel Navarro (dnl) - 09/12/2026
