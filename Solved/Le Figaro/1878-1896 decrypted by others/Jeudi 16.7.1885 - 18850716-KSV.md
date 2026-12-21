# Jeudi 16.7.1885 — 18850716-KSV

![18850716-KSV](images/18850716-KSV.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1885/18850716-KSV.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

KSV. Pndbofpsvvtvkcrvtwqnvdffipskcufgfguvupgtftffqtofft.

---

## Solution

**Cipher method:** transposition of adjacent letter pairs plus a Caesar shift that alternates every ten letters. The reading and the method are Anxo's (*jgs*): on checked on 21/12/2026 this ad is no longer on Müller's list of ads not yet decrypted and is in his list of [decrypted ads](https://apprendre-en-ligne.net/crypto/Figaro/annonces.php) (year 1885). Method as given there: drop the "b", swap each pair of adjacent letters, then move back one letter in the alphabet for the first ten positions, two for the next ten, and so on, alternating.

**Key:** drop the (first) b; swap adjacent letters in pairs; shift −1 for letters 1-10, −2 for 11-20, −1 for 21-30, −2 for 31-40, −1 for 41-50

**Check (run in this repo):** applying the method to the transcription gives exactly *moncoeursuitpartoutlecherobjetdesestendrespensees* (all 50 letters).

| Step | First ten letters |
|---|---|
| Printed, b dropped | PNDOFPSVVT |
| Pairs swapped | NPODPFVSTV |
| Shift −1 | MONCOEURSU |

**Raw decryption**

> MONCOEURSUITPARTOUTLECHEROBJETDESESTENDRESPENSEES

**French plaintext (Anxo, jgs)**

> KSV — Mon cœur suit partout le cher objet de ses tendres pensées.

**English translation**

> KSV — My heart follows everywhere the dear object of its tender thoughts.

**Notes**

- The ciphertext was checked letter by letter against the reading (script output above), so the transcription matches the scan for every enciphered letter.

Solved by Anxo (jgs), from Müller's database; not a solution of this repo and not to be reported.
