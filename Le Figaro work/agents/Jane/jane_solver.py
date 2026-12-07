"""Jane family, Le Figaro 6 and 8 September 1886 - self-contained decryptor (no dependencies).

Key: every letter is its alphabet position counted from A = 0 (B = 1, C = 2 ... Y = 24); the
vowels have extra homophones by tens: A = 25 or 30-39, E = 40-49, I = 50-59, O = 60-69,
U = 70-79 (A is never written 0). Doubled letters are written once.

Reading of the transcription:
- numbers are the maximal digit runs; dots, spaces and hyphens between them are separators;
- 18860906: words separated by ' - ' / '—' (and one broken-type block printed as '|');
- 18860908: words separated by spaces (with a few slips: JOURN AL, N E, SUF I-RE, ENVELOP ER,
  CARES ESTOUS); its first number is 11: drop-cap '1' printed against a small '1.46.'
  (the corpus transcription '1 1.46.' splits it);
- '1925' at the end of 18860906 is an undotted 4-digit block: kept in clear.
"""
import re

ALPHA = "ABCDEFGHIJKLMNOPQRSTUVWXYZ"
RANGES = ((25, 25, "A"), (30, 39, "A"), (40, 49, "E"), (50, 59, "I"), (60, 69, "O"), (70, 79, "U"))

CT = {
    "18860906-Jane": "9. 48 - 19 - 33. 55. 12. 44 - 4. 19 - 21. 59. 18 - 3. 37. 13. 18 — 19. 30 - 15. 4. 13. 18. 42 - "
                     "12. 62. 13 - 2. 14. 4. 71. 17 - 18. 25. 8. 6. 13 42 - 43. 19 - 18. 62. 72. 5 - 17. 4 - 3. 48 - "
                     "13. 14. 19. 17. 48 - 18. 4. 15. 31. 17. - 32. 19. 8. 14. 13 - 39 - 15. 43. 17. 15. 42. 19. 74. "
                     "55. 19. 4 - 6. 70. 40. 17. 8. 18 - 19. 62. 52 - 18. 4. 17. 25 | 2. 63. 13. 18. 14. 11. 36. 19. "
                     "53. 13 - 34 - 1925. — Jane.",
    "18860908-Jane": "1 1.46. 5.62.17.12.35.19 3.47 2.48 9.14.70.17.13 25.11 13 44 15.42.71.19 18.73.5 8-17.4 37 "
                     "4.13.21.43.11. 63.15 49.17 11.41.18 4.15.31.13.18 3.47 12.14.13 2.14. 4.20.17 11.4.18 "
                     "1.25.8.18.4.17.18 11.4.18 2.35.17.43.18 49.18.19.14.20.18 11.42.18 18.4.13.19.8.12.4.13.19.18 "
                     "3.47 12.14.13 37.12.62.74.17 16.70.4 9 47.13.21.63.8.4 7.14.19.4.11 3.45 6.4.13.4.21.4 "
                     "38.12.33. — Jane.",
}
FIXES = {"18860908-Jane": [("1 1.46.", "11.46.")]}  # drop cap + small digit = one number (scan checked)
CLEAR = {"1925"}


def num2letter(n):
    if 1 <= n <= 24:
        return ALPHA[n]
    for lo, hi, v in RANGES:
        if lo <= n <= hi:
            return v
    raise ValueError(f"number {n} outside the key")


def words(ref):
    ct = CT[ref]
    for a, b in FIXES.get(ref, []):
        ct = ct.replace(a, b, 1)
    body = ct.rpartition("—")[0]          # drop the clear signature '— Jane.'
    sep = r"\s*[-—|]\s*" if ref == "18860906-Jane" else r"[\s-]+"
    out = []
    for w in re.split(sep, body):
        nums = re.findall(r"\d+", w)
        if not nums:
            continue
        out.append(" ".join(nums) if len(nums) == 1 and nums[0] in CLEAR
                   else "".join(num2letter(int(x)) for x in nums))
    return out


if __name__ == "__main__":
    for ref in CT:
        print(ref, ":", " ".join(words(ref)), "— Jane.")
