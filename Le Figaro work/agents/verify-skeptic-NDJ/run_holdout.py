import sys
import fit
seed, steps, shuf = int(sys.argv[1]), int(sys.argv[2]), sys.argv[3] == "1"
fit.holdout(seed, steps, shuf)
