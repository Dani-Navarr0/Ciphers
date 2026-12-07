"""Is the new symbol set an image of the old key's symbol set under a shift / reflection of a
36-symbol sequence (digits+letters in several orders)?"""
OLD = set("0123456789abdghimnopqrstuy")
NEW = set("23456789abcdeghiklmnopqrstuvwyz")
cnt = {}
for c in "rianvmgitmrv4w3trtiuikaotigiketmrec2peivghwiaac9voontpnzsq8eear9e25dw26ndtmeeivaounpnztnzgitrianvantdeivead4taow2o7l4t9b8eiv9otw4pasdde7btnte9vo5uadliutdtync8wyremdwytwia6ivste3w3t":
    cnt[c] = cnt.get(c, 0) + 1
orders = {
    "d+l": "0123456789abcdefghijklmnopqrstuvwxyz",
    "l+d": "abcdefghijklmnopqrstuvwxyz0123456789",
    "l+d1": "abcdefghijklmnopqrstuvwxyz1234567890",
    "d1+l": "1234567890abcdefghijklmnopqrstuvwxyz",
}
res = []
for name, A in orders.items():
    n = len(A)
    for refl in (False, True):
        for k in range(n):
            bad = 0
            for c, m in cnt.items():
                i = A.index(c)
                j = ((n - 1 - i) + k) % n if refl else (i - k) % n
                if A[j] not in OLD:
                    bad += m
            res.append((bad, name, refl, k))
res.sort()
print(res[:10])
