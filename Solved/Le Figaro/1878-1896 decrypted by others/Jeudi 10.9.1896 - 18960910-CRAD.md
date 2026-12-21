# Jeudi 10.9.1896 — 18960910-CRAD

![18960910-CRAD](images/18960910-CRAD.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1896/18960910-CRAD.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

CRAD.—1—Agdtpkeonlpw—13—ibfzenyrz—22—dtcmzjwgrod—33—yqanrkyobqrg—8—iqoshkjczkajayhpc—25—dogakyeyypqdkzalfnnw—8—bbncrxmgwgalfzcc—24—qhmbnlnwmfbnevqmr—4—lyeesbargprynjaq—20—bjqacrybehlwhy—34—aahfialxsnwhbakgicm—17—kper.

---

## Solution

**Cipher method:** shift cipher with a repeating key of 37 shifts. The reading is credited *mh* in Müller's database: on checked on 21/12/2026 this ad is no longer on his list of ads not yet decrypted and is in his list of [decrypted ads](https://apprendre-en-ligne.net/crypto/Figaro/annonces.php) (year 1896). The database gives no method or key.

**Key (worked out in this repo from mh's reading):** each cipher letter is the plaintext letter moved back by the shifts below, repeated every 37 letters from the first letter of *Agdtpkeonlpw*. To decrypt, move each cipher letter forward by the same shift. The numbers printed between the groups (1, 13, 22, 33, 8, 25, 8, 24, 4, 20, 34, 17) are not part of the letter stream; their role was not found.

| Position | 1-10 | 11-20 | 21-30 | 31-37 |
|---|---|---|---|---|
| Shift back | 5 2 3 7 2 4 8 12 2 4 | 2 8 5 2 6 5 2 4 2 4 | 5 1 2 2 1 5 3 8 7 2 | 4 5 6 3 4 5 9 |

**Check (run in this repo):** with this key all 167 enciphered letters match mh's reading, provided the cipher has *vs* (not *vous*) in *désire vs parler*, as Müller's brackets v[ou]s already suggest. A key that fits with no exception over 167 letters (more than four full periods) confirms the reading and the transcription.

**Raw decryption**

> FIGAROMAPPRENDLEGRAVEEVENEMENTSIETESAPARISVOUSSUPPLIEMELEDIREETJIRAIDESUITECOMPRENDREZCOMBIENJEDESIREVSPARLERJEVOUSAIMEDETOUTESLESFORCESDEMONAMEDEMONCOEURETDEMONESPRIT

**French plaintext (mh)**

> CRAD — Figaro m'apprend le grave événement. Si êtes à Paris, vous supplie me le dire et j'irai de suite. Comprendrez combien je désire v[ou]s parler. Je vous aime de toutes les forces de mon âme, de mon cœur et de mon esprit.

**English translation**

> CRAD — Le Figaro tells me of the grave event. If you are in Paris, I beg you to tell me and I will come at once. You will understand how much I wish to speak with you. I love you with all the strength of my soul, my heart and my mind.

**Notes**

- The 37 shifts are small (1 to 12); how they were chosen (a key phrase or a number sequence) was not found.
- The same key reads two unsolved ads headed *NE* (18940706-NE, 18950803-NE), solved in this repo on 21/12/2026 and in [to be reported](<../to be reported/1894-1895 NE family/README.md>).

Solved by *mh*, from Müller's database; not a solution of this repo and not to be reported. The key table above was derived here from mh's reading.
