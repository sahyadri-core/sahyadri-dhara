import sys, math
sys.path.insert(0, "/estimator")
from sage.all import oo
from estimator import SIS, schemes

Q = (1 << 64) - (1 << 32) + 1
D = 54
KAPPA = 16
N = KAPPA * D
B_TERM = 16384
M_WITNESS = 1 << 16

print("=" * 72)
print("SAHYADRI DHARA - OFFICIAL malb/lattice-estimator MODULE-SIS AUDIT")
print("=" * 72)
print(f"Ring degree D       = {D}")
print(f"Modulus q           = {Q} (2^64 - 2^32 + 1)")
print(f"Commitment rank k   = {KAPPA}  =>  SIS dimension n = k*D = {N}")
print(f"TERMINAL_NORM_BOUND = {B_TERM} (2^14)")
print("=" * 72)
print()

d5 = schemes.Dilithium5_MSIS_WkUnf
print("[0] NIST Category 5 Reference: Dilithium5_MSIS_WkUnf")
print("    Params:", d5)
try:
    print("    Rough (Core-SVP):", SIS.estimate.rough(d5))
except Exception as e:
    print("    Rough error:", e)
print()

cases = [
    ("Dhara-Binding-Linf (2*B_term = 2^15)", SIS.Parameters(n=N, q=Q, length_bound=2 * B_TERM, m=M_WITNESS, norm=oo)),
    ("Dhara-Binding-L2 (sqrt(m)*2*B_term)", SIS.Parameters(n=N, q=Q, length_bound=int(math.sqrt(M_WITNESS) * 2 * B_TERM), m=M_WITNESS, norm=2)),
    ("Dhara-Slack-Linf (16*B_term)", SIS.Parameters(n=N, q=Q, length_bound=16 * B_TERM, m=M_WITNESS, norm=oo)),
    ("Dhara-Slack-L2 (sqrt(m)*16*B_term)", SIS.Parameters(n=N, q=Q, length_bound=int(math.sqrt(M_WITNESS) * 16 * B_TERM), m=M_WITNESS, norm=2)),
]

for label, params in cases:
    print(f"[{label}]")
    print("    Params:", params)
    try:
        print("    Rough (Core-SVP):", SIS.estimate.rough(params))
    except Exception as e:
        print("    Rough error:", e)
    try:
        print("    Full estimate:", SIS.estimate(params))
    except Exception as e:
        print("    Full error:", e)
    print()
