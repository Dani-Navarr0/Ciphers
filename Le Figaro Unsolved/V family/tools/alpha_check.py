"""Is V's codebook alphabetical? Consistency check of the V anchors under two models.
python -I v_alpha_check.py
Model A (dictionary): each stem is a page holding a contiguous alphabetical run of the vocabulary; the slot
  (b c d f g j k l m n p r s t v x z = 1..17) is the alphabetical rank on the page. Constraints: on one page, slot order
  = alphabetical order; across pages, a word of page Q may not lie alphabetically between two words of page P.
Model B (initial pages): each stem holds the words with one initial letter (alphabetical within the page).
Anchors: P = proven (code/clear swap), M = medium/low hypotheses from structure.md / codes.md.
Accents are folded (ÊTRE = ETRE)."""
import itertools, sys
sys.stdout.reconfigure(encoding="utf-8")
CONS = "bcdfgjklmnprstvxz"
ANCH = [  # code, stem, meaning, level
    ("drizo", "dri", "etre", "P"), ("flebo", "fle", "retour", "P"),
    ("frapa", "fra", "amour", "M"), ("miro", "mi", "mon", "M"), ("miso", "mi", "ton", "M"),
    ("galda", "gal", "tout", "M"), ("larco", "lar", "soir", "M"), ("drilo", "dri", "sois", "M"),
    ("drivo", "dri", "veux", "M"), ("milo", "mi", "toi", "M"), ("mijo", "mi", "moi", "M"),
    ("drijo", "dri", "suis", "M"), ("mico", "mi", "tien", "M"),
]
def slot(code, stem): return CONS.index(code[len(stem)]) + 1
A = [(c, s, slot(c, s), m, l) for c, s, m, l in ANCH]
def conflicts(sub, model):
    out = []
    for x, y in itertools.combinations(sub, 2):
        if x[1] == y[1]:
            if (x[2] < y[2]) != (x[3] < y[3]) and x[3] != y[3]:
                out.append(f"same page {x[1]}: {x[0]}(slot {x[2]})={x[3].upper()} vs {y[0]}(slot {y[2]})={y[3].upper()} - slot order != alphabetical order")
            if model == "B" and x[3][0] != y[3][0]:
                out.append(f"same page {x[1]}: {x[0]}={x[3].upper()} and {y[0]}={y[3].upper()} have different initials")
    if model == "A":
        for x, y in itertools.combinations(sub, 2):
            if x[1] != y[1]: continue
            lo, hi = sorted((x[3], y[3]))
            for z in sub:
                if z[1] != x[1] and lo < z[3] < hi:
                    out.append(f"page {x[1]} holds {lo.upper()} and {hi.upper()} ({x[0]}, {y[0]}), but {z[3].upper()} ({z[0]}) on page {z[1]} lies between")
    return out
for model in ("A", "B"):
    print(f"===== model {model} =====")
    proven = [a for a in A if a[4] == "P"]
    print("proven anchors only:", conflicts(proven, model) or "consistent")
    print("each medium anchor added to the proven ones:")
    for a in A:
        if a[4] == "M":
            c = conflicts(proven + [a], model)
            print(f"  {a[0]}={a[3].upper():6} {'CONFLICT: ' + '; '.join(c) if c else 'ok'}")
    print("all conflicts with every anchor:")
    for c in sorted(set(conflicts(A, model))): print("  ", c)
    # largest consistent subsets containing the proven anchors
    med = [a for a in A if a[4] == "M"]
    best = 0; sets = []
    for k in range(len(med), 0, -1):
        for comb in itertools.combinations(med, k):
            if not conflicts(proven + list(comb), model):
                sets.append(comb)
        if sets: best = k; break
    print(f"largest consistent sets of medium anchors (size {best} of {len(med)}): {len(sets)}")
    for s in sets[:6]:
        dropped = [a[0] + '=' + a[3].upper() for a in med if a not in s]
        print("   drop:", ", ".join(dropped))
print()
print("Under model A, what the proven drizo = ETRE (slot 17 = last entry of the dri page) forces on the other dri words:")
print("  every dri word with slot < 17 must sort before ETRE: drilo(8), drijo(6), drivo(15), drixo(16), driso(13), drito(14) ...")
for w in ["sois", "suis", "es", "est", "etais", "veux", "espere", "dois", "aime", "attends", "desire", "crois", "adore"]:
    print(f"   {w.upper():8} {'< ETRE (allowed)' if w < 'etre' else '> ETRE (excluded)'}")
