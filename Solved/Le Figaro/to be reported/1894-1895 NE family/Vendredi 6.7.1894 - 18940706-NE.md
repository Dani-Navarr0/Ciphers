# Vendredi 6.7.1894 — 18940706-NE

> **🚩 To be reported** — solved 21/12/2026, not yet reported to apprendre-en-ligne.net.

![18940706-NE](images/18940706-NE.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1894/18940706-NE.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

NE. Irai G. Ple. hki. wsl. yfs. kcu. pba. nwd. kjc. zxl. mks. zzl. oez. izt. lmp. anc. gps. jz.

---

## Solution

**Cipher method:** shift cipher with a repeating key of 37 shifts, the key of the CRAD ad of 10.9.1896 (18960910-CRAD, read by *mh* in Müller's database; key table worked out in this repo, see [1878-1896 decrypted by others](<../../1878-1896 decrypted by others/Jeudi 10.9.1896 - 18960910-CRAD.md>)). *Irai G.* is in clear. The enciphered part starts at *Ple* with the first shift of the key, and each letter is moved forward by the shift at its position. The three-letter groups do not follow word breaks.

**Key:** the 37 shifts below, from shift 1 at the *P* of *Ple*; 50 letters, so the key runs once and then restarts at shift 1 for letter 38.

| Position | 1-10 | 11-20 | 21-30 | 31-37 |
|---|---|---|---|---|
| Shift (forward, to decrypt) | 5 2 3 7 2 4 8 12 2 4 | 2 8 5 2 6 5 2 4 2 4 | 5 1 2 2 1 5 3 8 7 2 | 4 5 6 3 4 5 9 |

| Cipher | Ple | hki | wsl | yfs | kcu | pba | nwd | kjc | zxl | mks | zzl | oez | izt | lmp | anc | gps | jz |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Plain | UNH | OMM | EEN | CHA | PEA | UDE | PAI | LLE | ACO | URU | DER | RIE | REV | OTR | EVO | ITU | RE |

**Raw decryption**

> NE. IRAI G. UNHOMMEENCHAPEAUDEPAILLEACOURUDERRIEREVOTREVOITURE

**French plaintext**

> NE. Irai G. — Un homme en chapeau de paille a couru derrière votre voiture.

**English translation**

> NE. Will go G. — A man in a straw hat ran after your carriage.

**Notes**

- All 50 enciphered letters decrypt with no exception. Quadgram score −4.43 per quadgram (French text about −3.5 to −4.5; the other 73 key offsets and directions give −6.7 or worse).
- **Transcription corrected:** the earlier transcription had *Imp*; the scan has a lower-case *lmp* (the *l* has a serif). With *lmp* the group reads *OTR* (*v-otr-e*).
- *Irai G.* is not enciphered: decrypted with the five shifts before the start of the key it gives *OUEN P*, which means nothing. *G.* is not expanded (a place or a person).
- The same key, at another starting point, reads 18950803-NE. The CRAD ad of 1896 uses it too, so the NE and CRAD ads are probably one correspondence.
- Scan checked: transcription matches, except *lmp* (corrected above).

Solved by Daniel Navarro (dnl) - 21/12/2026, with the key of 18960910-CRAD (reading credited to *mh* in Müller's database)
