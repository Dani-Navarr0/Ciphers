import sys
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

REFS = "18790603-NDJ 18790606-NDJ 18800322 18810414 18810424 18820211 18820405 18820407-2 18820415 18820812 18830327 18831115".split()


def body(ref, ct):
    ct = ct.replace("N. D. J. — ", "").replace("N. D. J. ", "")
    if ref == "18820211":
        ct = ct[2:]          # drop the uncertain initial 'M'
    if ref == "18820407-2":
        ct = ct[2:]          # drop the drop-cap heading '2'
    ct = ct.replace("dnDJA", "dn")
    ct = ct.replace(" J. ", " ")
    return ct


def texts(refs=REFS):
    return [body(a["ref"], a["ct"]) for a in F.ads(refs)]
