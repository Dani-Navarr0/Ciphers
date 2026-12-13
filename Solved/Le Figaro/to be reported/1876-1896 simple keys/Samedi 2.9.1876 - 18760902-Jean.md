# Samedi 2.9.1876 — 18760902-Jean

> **🚩 To be reported** — solved 13/12/2026 (probable reading, verification pending), not yet reported to apprendre-en-ligne.net.

![18760902-Jean](images/18760902-Jean.jpg)

Source: https://apprendre-en-ligne.net/crypto/Figaro/1876/18760902-Jean.jpg (listed as not decrypted at https://apprendre-en-ligne.net/crypto/Figaro/annonces.php)

**Ciphertext**

Jean X. Z. rempla. acc. aigu par f grave par a. Zaev 7q m46qn m646mvqvafv 7n 7nqfm 46qvaqscm5z.

---

## Solution

**Cipher method:** substitution with digits and letters. It is the key of the reply ad 18760907-DIX (DIX PAUL, 7.9.1876, decrypted by Didier Müller; system 2138 *DIX* on his [systems page](https://apprendre-en-ligne.net/crypto/Figaro/codes.php)), with three differences:
- cipher *v* stands for both S and D;
- *s* = G and *5* = Z, letters that do not occur in the DIX ad;
- the word breaks are not where the words end, as in the M ads of the same weeks (*Ecrisp, arisp, asenco* = *Écris Paris pas encore*).

The heading *Jean X. Z. rempla. acc. aigu par f grave par a.* (replace acute accent by f, grave by a) is in clear; it is an instruction about the key, not part of the message.

**Key (cipher → plain):**

| Cipher | 4 | 5 | 6 | 7 | a | c | e | f | m | n | q | s | v | z |
|---|---|---|---|---|---|---|---|---|---|---|---|---|---|---|
| Plain | C | Z | R | A | O | N | U | L | E/É | T | I | G | S, D | V |

5 = Z, s = G and v = D are not in the DIX ad; all other values are the DIX key (from DIX's ad: a=7 c=4 d=u e=m i=q l=f n=c o=a p=3 q=i r=6 s=v t=n u=e v=z, plain → cipher).

| Cipher (regrouped) | Plain |
|---|---|
| Zaev | VOUS |
| 7q | AI |
| m46qn | ÉCRIT |
| m646mvq | [M]ERCREDI |
| vafv7n | SOLDAT |
| 7nqf | A-T-IL |
| m46q | ÉCRI[T] |
| vaqscm5 | SOIGNEZ |
| z | V[OUS] |

**Raw decryption**

> JEAN X. Z. REMPLA. ACC. AIGU PAR F GRAVE PAR A. VOUS AI ECRIT ERCREDI SOLDAT A T IL ECRI SOIGNEZ V.

**French plaintext**

> Jean X. Z. Rempla[cez] acc[ent] aigu par f, grave par a. [Je] vous ai écrit [m]ercredi. [Le] soldat a-t-il écri[t] ? Soignez-v[ous].

**English translation**

> Jean X. Z. Replace acute accent by f, grave by a. [I] wrote to you on Wednesday. Has the soldier written? Take care of yourself.

**Notes**

- The reply settles it. DIX's ad of 7.9.1876 begins *Pas vous inquiéter. Soldat écrivant paraît rien savoir* ("Don't worry. The soldier who is writing seems to know nothing"). That answers *Soldat a-t-il écrit ? Soignez-vous* point by point, and uses the same word *soldat* (DIX writes it *vafu7n*, Jean *vafv7n*).
- DIX's ad continues *re[m]pla[ce] 1er 5 1er v par autres parce que répètes*: "replace the first 5 and the first v by other signs, because you repeat". That matches what the reading needs: Jean's *v* serves for both S (*vous*, *soldat*, *soignez*) and D (*mercredi*, *soldat*).
- With the DIX key alone, the ad reads *vous ai écrit ercresisols at atile crisoisne?v*. Taking v = S or D, s = G and 5 = Z, and ignoring the printed word breaks, it becomes the text above. French quadgram score: −4.01, against −4.37 for the DIX-only decoding and −3.91 for DIX's own plaintext.
- *[m]ercredi*: the M is missing in the print (*m646m* = ERCRE). *écri[t]* is shortened, like DIX's *re[m]pla*.
- Scan checked (enlarged): transcription matches.

Solved by Daniel Navarro (dnl) - 13/12/2026
