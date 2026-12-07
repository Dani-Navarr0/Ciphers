# Le Figaro cipher ads — brief for solver and verifier agents (2026-12-07)

> Paths: `<repo>` is your local clone of the Ciphers repo; this brief and the tools live in `<repo>\Le Figaro work`. The CCT clone is expected next to it (`<repo>\..\Cipher-Cracker-Toolkit-CCT-`, or set `CCT_DIR`). On the original computer Python with numpy was `C:\Python314\python.exe`; use any Python 3.10+ with numpy, and build the CCT C engines first (CCT menu 91).

## Goal
The user's repo `<repo>` keeps personal-column cipher ads from *Le Figaro*
(1875-1900) listed as not decrypted on apprendre-en-ligne.net. 300 are already solved (see
`Solved\Le Figaro\README.md` for the 18 solved families and their keys: digit/letter substitutions, vowels as
digits, Caesar on the 25-letter alphabet without W, Vigenère key CEAD/CD, numbers = alphabet position + k,
Atbash, reversed alphabets). 896 remain in `Le Figaro Unsolved\` (one `.md` per ad + `images\<ref>.jpg`).
We want NEW, CORRECT decryptions. A wrong "solution" is far worse than none: the user reports them to the site.

## Files
- Corpus: `<repo>\Le Figaro work\corpus.json` (ref, date, ct, file, ymd) and
  `corpus.txt` (one line per ad). Transcriptions were made by hand: `[?]` = unsure character. ALWAYS check the
  scan (`Le Figaro Unsolved\images\<ref>.jpg`, open it with the Read tool, it shows the image) for any symbol
  your reading depends on; printers also confused o/0, l/1, q/9.
- Helper library: `<repo>\Le Figaro work\figlib.py` (read its docstring): corpus access,
  French+English word set, French/English 5-gram score, and `solve()` = the CCT C substitution annealer
  (simple or homophonic, several ads with ONE key, symbols = letters/digits/signs/numbers).
  Measured: it recovers the solved B-family key from 6 ads in 2 s (2 passes x 600k steps).
- Python: `C:\Python314\python.exe` (numpy available). `python` on PATH is 3.15 WITHOUT numpy.
- Write your scripts with the Write tool (backslashes inside Bash heredocs get mangled on this machine).
- Your scratch folder: `<repo>\Le Figaro work\agents\<your cluster name>\`.
  Do NOT modify the Ciphers repo or the CCT repo.

## CPU rule
The machine is shared with other agents: run at most ONE heavy process at a time (no multiprocessing pools),
and keep each run under ~3 minutes. Estimate runtime before launching anything bigger.

## Method expectations
- Ads mix clear French (abbreviated, telegram style) with enciphered words; a heading (initials/number) and a
  signature are often in clear. Decide which tokens are enciphered before solving.
- Ads of one writer usually share one key: solve them jointly; a key that reads ALL of them is strong evidence.
- Look for 19th-century schemes first: Caesar/Atbash on 26 or 25 letters (no W), letters as numbers (A=1+k,
  forward/backward), vowels as digits + consonants shifted, keyword/mixed alphabets, short Vigenère keys, word
  or text reversal, straddling-checkerboard-like digit codes (single digits + 0-prefixed pairs), transposition.
- Some ads are CODES (numbers pointing into a book or a list of agreed phrases: page,line pairs; 5-digit
  dictionary codes; "111.555" signals). Those are not solvable without the book: say so, do not force them.
- Language is mostly French, sometimes English (or other). Plaintext is telegraphic with abbreviations.

## Evidence standard (both solvers and verifiers)
A reading is "solved" only if: (1) one explicit key (or one rule) produces it mechanically from the
transcription (allowing only documented printer errors), (2) it reads as meaningful text in context, and (3) the
key is not fitted to noise: count free key choices vs enciphered symbols; for short single ads a homophonic or
free substitution key can make anything "read" — require a simple rule (shift, known family key, keyword) or
support from other ads with the same key. Mark uncertain words `(?)`, added letters/words `[...]`, unreadable
passages `?...?` (site convention: errors in parentheses, missing letters in brackets).

## Report conventions (for the final files)
- raw_decryption: the whole ad as printed, with every enciphered token replaced by its UPPER-CASE decryption,
  clear words kept as printed. Example: `Louis. LETTREADOU.AI REPONDEZLONGLET.`
- plaintext: the readable text in the original language with accents, word breaks and punctuation restored,
  expansions in [ ], e.g. `Louis. Lettre à Douai. Répondez long[ue] let[tre].`
- translation_en: English translation.
- key_summary: one short line, e.g. `Caesar -9 on the 25-letter alphabet without W` or
  `A=o, B-K = 9 8 7 6 5 4 3 2 1 0, L-W = m l k j i h g f e d c b, Z=q (reversed alphabet through the digits)`.
- key_table_md: a markdown table `| Plain | A | B | ... |` / `|---|...` / `| Cipher | ... |` like the solved READMEs.
- notes: short bullets (printer errors, uncertain words, links to other ads/families).

## Keys found on 2026-12-07 (this round) — test them on your ads too
- R family 1879 (digits, words kept, signed R.): prefix code with 0 as escape digit: 1=C 2=D 3=A 5=B 6=O 7=I
  8=F 9=E; 01=G 02=J 03=L 04=M 05=N 06=P 07=Q 08=R 09=S; 001=T 002=U 003=V; h and x printed in clear.
- L. C. 15 family 1879-1881 (digits + lower-case letters, words run together): A-Z → 3 s h p m 4 b r 7 u · 2 y g
  t 8 a 6 0/o 9 d 5 · q · n (A=3 B=s C=h ... Z=n), OU = i, EU = 1. Its 1881-1882 ads use OTHER symbols.
- N. D. J. family 1879-1883 (digits + n d j): polyphonic: 1=E/V 2=L/T 3=N/H 4=C 5=I 6=U/F 7=D/P 8=O/J 9=B/Q 0=R
  n=A d=M j=S; commas/spaces/stops are nulls.
- Jane 1886 (numbers): B-Y = 1-24 (position from A=0); A = 25 or 30-39, E = 4 or 40-49, I = 8 or 50-59, O = 14 or
  60-69, U = 20 or 70-79.
- R letters 1877-1880: mixed alphabet A=s B=u C=t D=r E=v G=x H=h I=i L=n M=o N=l O=m P=k/j R=a S=c T=g U=b V=f
  X=x Y=d (cipher letters given for each plain letter).
- Atbash on the 25-letter alphabet without W (one writer 1880-1881: 18801125-7, 18811016-J, solved 18801203-EFGH);
  Caesar 9 without W (18790915-OR); word reversal (SALAM 1878, A. B. M. 1900); Polish syllable key
  MA-GE-RO-LI-PU-TY (pairs swapped, 18770621-LABUNOW).

## CCT (Cipher Cracker Toolkit) capability list — for flagging missing use cases
Caesar/Affine also for numbers = letters (A=1, shifted, backward; 26/25 letters); Substitution Solver 13
(simple/homophonic, any symbols, several texts one key); Word Pattern Attack 14; Vigenère auto-solver 21;
Vigenère/Beaufort/Porta/Gronsfeld 22-25; Quagmire 26; Autokey 31; Running key 32; Crib drag 33; Gromark 34;
Playfair/Four-square/Bifid/Trifid/Hill 51-54; Rail fence 41; Scytale 42; Routes 43; Columnar 44-45;
Analyzer 1; IoC/frequency/Kasiski/Friedman 2-5; Two-layer 61; Crib columnar 62; Text formatter 81 (can reverse
each word, numbers<->letters with offset). Limits: numbers written without separators cannot be split; word
list English only; only English has n-gram sizes other than 5. If you needed something CCT cannot do (e.g. a
straddling-checkerboard / variable-length digit-code solver, partially enciphered ads, Vigenère on the
25-letter alphabet), report it in `cct_gaps`.
