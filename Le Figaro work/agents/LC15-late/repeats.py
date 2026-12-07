import collections, math
BODIES = {
    "A1": "rianvmgitmrv4w3trtiuik;ao",
    "A2": "tigik?etmrec2peivghwia;ac9vo",
    "A3": "ontpn;zsq8eear9e25dw2?6ndtmeeivao",
    "A4": "unpnz;tnzgitrianv?antdeivead4tao",
    "A5": "w2o7l4t9b8eiv9otw4pasdde7btnte9vo",
    "A6": "5uadliutdtync8wyremdwytwia6ivste3w3t",
}
for strip in (False, True):
    B = {k: (v.replace(";", "").replace("?", "") if strip else v) for k, v in BODIES.items()}
    pos = collections.defaultdict(list)
    for k, s in B.items():
        for n in (3, 4, 5):
            for i in range(len(s) - n + 1):
                pos[s[i:i + n]].append((k, i))
    print("strip" if strip else "keep punct")
    for g, L in sorted(pos.items(), key=lambda x: (-len(x[0]), x[0])):
        if len(L) > 1 and len(g) >= 3:
            print("  ", g, L, "mod2", [i % 2 for _, i in L], "mod3", [i % 3 for _, i in L])
