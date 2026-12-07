import sys, time
sys.path.insert(0, r"C:\Users\daniel.navarro\Documents\Figaro_work")
import figlib as F

BODIES = {
    "18810816": "rianvmgitmrv4w3trtiuik;ao",
    "18810830": "tigik?etmrec2peivghwia;ac9vo",
    "18810918": "ontpn;zsq8eear9e25dw2?6ndtmeeivao",
    "18810928": "unpnz;tnzgitrianv?antdeivead4tao",
    "18811018": "w2o7l4t9b8eiv9otw4pasdde7btnte9vo",
    "18820702": "5uadliutdtync8wyremdwytwia6ivste3w3t",
}
mode = sys.argv[1] if len(sys.argv) > 1 else "simple"
texts = [" ".join(v.replace(";", " ").replace("?", " ")) for v in BODIES.values()]
t0 = time.time()
best = F.solve(texts, language="french", homophonic=(mode == "homo"), passes=int(sys.argv[2]) if len(sys.argv) > 2 else 4,
               steps=int(sys.argv[3]) if len(sys.argv) > 3 else 600_000)
for fit, key, plains, alphabet in best[:4]:
    print(round(fit, 2), F.key_table(alphabet, key))
    for p in plains:
        print("   ", p)
print("time", time.time() - t0)
