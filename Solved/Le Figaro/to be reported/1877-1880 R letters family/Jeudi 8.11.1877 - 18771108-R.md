# Jeudi 8.11.1877 — 18771108-R

> **🚩 To be reported** — solved 07/12/2026, not yet reported to apprendre-en-ligne.net.

![18771108-R](images/18771108-R.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1877/18771108-R.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

R. 4. Uml, lvclm, bfvn, nvcf, mdsxvsf, vt, Bevc, rygf, vlsy, ckmagbxsn.

---

## Solution

**Cipher method:** Simple substitution of letters by letters (R letters mixed alphabet). The comma-separated groups are not word breaks; the letters run on. Capitals are ordinary cipher letters.

**Key:** R letters key, 1877 variant: P = k, x = G; cipher letters e, r, y unread

| Plain | A | B | C | D | E | G | H | I | L | M | N | O | P | R | S | T | U | V | X | Y |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Cipher | s | u | t | r | v | x (1877) | h | i | n | o | l | m | k (1877), j (1879) | a | c | g | b | f | x (1879) | d |

Unread cipher letters: e (1877 and 1880), y (1877), and r in the 1877 ad (r = D in 1879-1880).

**Raw decryption**

> R. 4. BON, NESNO, UVEL, LESV, OYAGEAV, EC, U?ES, ??TV, ENA?, SPORTUGAL.

**Plaintext (French)**

> R. 4. Bonnes nouvelles. Voyage avec ?…? Portugal.

**English translation**

> R. 4. Good news. Journey with [unread passage] Portugal.

**Notes**

- Read: BONNES NOUVELLES, VOYAGE AVEC ... PORTUGAL. The unread passage is Bevc rygf vlsy (+ the c of ckmagbxsn) = U e E S r y T V E N A y S. e, r and y are the only cipher letters of the ad not fixed by a solved word.
- Search 1: I filled e, r and y with all 26 letters each (17,576 keys) and ranked the results by word segmentation with the CCT French list (90,731 words, frequency-ranked) and by 5-gram score. The best are UNE SOIT VENAIS, UNE SAIT VENAIS and UNE SUIT VENAIS PORTUGAL. All of them need y = I, although i is already the cipher for I, and none makes sense.
- Search 2: the capital B also free (in case of a misread capital), and e, r, y allowed to be nulls (about 531,000 combinations). Best: QUE SOIT VENAIS, TRES DIT VENAIS, LES DIT VENAIS. No convincing text.
- Search 3: t also free, because t = C rests only on AVEC (about 457,000 combinations). Best: AVEZ UNE SOIT VENAIS, A VECU DE SOIT VENAIS. No convincing text. With r = D, as in the 1879-1880 ads, the passage gives U?ES D?T VENA?S, which reads as nothing either.
- f = V is certain in this ad (nouVelles, les Voyage), so the passage really contains ...T V E N A..., i.e. a word ending in T followed by VENA?.
- I checked the scan at 3x zoom: Bevc, rygf, vlsy and ckmagbxsn are printed as transcribed. The capital B and U are ordinary cipher letters (U = B in BON).
- P is k here but j in 1879, and x is G here but X in 1879 (unchanged from the family entry).

Solved by Daniel Navarro (dnl) - 07/12/2026
