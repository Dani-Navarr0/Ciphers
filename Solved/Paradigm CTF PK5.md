# Paradigm CTF PK5 Solution

**Ciphertext:**

>IJQUVJJINKWMJBNJHKZZMTVTUBFHXZJIUHOVONZNXKFUALEMYWTNNNILTRNVSXIXIQCLOSFZVZGTHQKZFJJHJMJTSEPAMKNMTGPVFWSWSBSIHOJWNFXDIJPJNOVBWWXJYUVVAFTIDZISJNCIGHXKLNFEQRDVYIXUXQIZFNXAKYXIUEVGRBMHWRFDZSMMDPMKIZNUQUJNXVZTGHCNAUVIYZCLRAVMJKAOIBOPZTJUPACSTFFLERTGBFFNCYTAVIRXXYOXHCDWHWWKAMQO

## Encryption

Two layers, applied in this order:

1. **Columnar Transposition**, 8 columns: the plaintext is written in rows of 8 and the columns are read in the order 5, 4, 2, 6, 7, 0, 1, 3 (columns numbered from 0). As a key string in the toolkit's keyword form: **56271034**
2. **Vigenère** (KRYPTOS alphabet) whose key is the **whole plaintext of PK4** (224 letters, TWOYEARSINTHENEEDLESTRAIL...IHAVEBEGUNTOWORK), repeated from its start for the last 48 letters.

**Plaintext:**
>FOURTEEN DAYS IN THE BARN I WORKED IN THE MANNER OF AN ARCHIVIST LIFTING EACH BALE ONTO A CLOTH AND EXAMINING THE STRAWS IN ROWS THE WHITESMITH BROUGHT FOOD AND WATER BUT NO COUNSEL THIS MORNING I FELT THE NEEDLE PRICK MY FINGER SO FINE THAT IT DREW NO BLOOD I CARRIED IT TO THE WHITESMITH AND HE TOOK IT FROM ME AND OPENED THE INNER DOOR

>Fourteen days in the barn, I worked in the manner of an archivist, lifting each bale onto a cloth and examining the straws in rows. The Whitesmith brought food and water but no counsel. This morning I felt the needle prick my finger, so fine that it drew no blood. I carried it to the Whitesmith, and he took it from me and opened the inner door.

## How it was found

1. Unknown Cipher Analyzer (using the CCT): IoC 0.0406 (flat), no period from 2 to 68, no instant attack reads as English. Stacked keys, with or without a columnar transposition of up to 9 columns, were searched and ruled out.
2. The word NEEDLE occurs in every solved text from PK2 on, and WHITESMITH in PK4 and PK6, so the solved plaintexts were tried as running keys at every offset on both tableaux: PK4's plaintext at offset 0 on the KRYPTOS tableau ranked first.
3. Subtracting PK4's plaintext leaves a text with IoC 0.067 and English letter counts over the 224 letters it covers; for the last 48 letters the same key repeated from its start is the only continuation tried that keeps English letter counts (chi-squared 23; next candidate 64).
4. Unknown Cipher Analyzer on that text: exhaustive columnar, width 8, order [5, 4, 2, 6, 7, 0, 1, 3], Write Rows / Read Columns, fitness 209.3, "reads as English".
5. Checked by re-encrypting the plaintext (columnar, then the PK4 plaintext as key): the result equals the ciphertext exactly.
