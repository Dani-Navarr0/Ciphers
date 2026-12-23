# Paradigm CTF PK6 Solution

**Ciphertext:**

>BXFIVOAJFNMLKEVEHDFJQCMVLMGNVOHCJNBOAEVRRWIJFMCWMNOOMMOSRNKYOCFRYWKHBNMYCYHDECQCFNTOXNOBKBHWBOMNHFIIZDBJRNXBABFRCBLIIBLDCINOHNLXSBKVMSBNVOFVNBFYDJEVUGMNOBMLCQACBLGNABEBCJXBEYUIBDTFOSOULYCQHBXUHSEYMCBJIIHWDCFSEVLDMMUOVFADHUMKXCGUCQIRGBCEIJFYIXOEJYHDJHMXTDIEXNDAFBMOJMYAEYBVYNFSCXBWNYOVFDXDHWFCERDEBWZUKDIJTUGCJMMVQII

## Encryption

Three layers, applied in this order:

1. **Columnar Transposition**, 9 columns: the plaintext is written in rows of 9 and the columns are read in the order 1, 3, 0, 4, 8, 2, 6, 7, 5 (columns numbered from 0). As a key string in the toolkit's keyword form: **205138674**
2. **Columnar Transposition**, 9 columns again, on the result: columns read in the order 4, 2, 8, 1, 6, 7, 0, 3, 5. Key string: **631708452**
3. **Vigenère** (KRYPTOS alphabet), key **PORTAL**

**Plaintext:**
>THE WHITESMITHS WORKSHOP IS FILLED WITH THE OLD TOOLS OF HIS TRADE MY EYES ARE DRAWN TO THE GUTTER ALONG THE WALL WHICH IS STREWN WITH EXQUISITE NEEDLES THE WHITESMITH SAYS HE MAKES ONE EVERY DAY AND LOST COUNT LONG AGO I ASK WHAT HE DOES WITH THEM AND HE SAYS THEY ARE ONLY THE RESIDUE OF HIS PRACTICE HE TELLS ME THAT IF I STUDY UNDER HIM FOR TEN YEARS HE WILL LET ME TAKE ONE OF MY OWN MAKING

>The Whitesmith's workshop is filled with the old tools of his trade. My eyes are drawn to the gutter along the wall, which is strewn with exquisite needles. The Whitesmith says he makes one every day, and lost count long ago. I ask what he does with them, and he says they are only the residue of his practice. He tells me that if I study under him for ten years, he will let me take one of my own making.

## How it was found

1. Unknown Cipher Analyzer (using CCT): period 6 passes clearly (z = 11.5, column IoC 0.0698), and the KRYPTOS-tableau attack gives the key PORTAL. The result has English letter frequencies but does not read: a transposition was applied before the key.
2. On the PORTAL-stripped text: no columnar up to width 8, route or rail fence reads as English; annealing a single columnar of every width 9-45 in the four layouts does not either (best fitness 152).
3. Double columnar, every pair of widths 5-12 (Two-Layer Solver engine, transposition + transposition): widths 9 and 9 stand out (fitness 160, mostly readable; every other pair below 113). A focused 9 x 9 search reaches fitness 213.2, "reads as English".
4. Checked by re-encrypting the plaintext (first columnar, second columnar, then PORTAL): the result equals the ciphertext exactly.
