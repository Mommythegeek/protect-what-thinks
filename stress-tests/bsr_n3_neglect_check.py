"""Check of 6 December 2026 on assumption (N3) of Beyond Solipsistic Robotics v7.10 (proposed).
Question: does (N3) put any cost on leaving a person to fail alone, and does the
"success-gated growth" proposed on 29 November 2026 add one?
Same toy model of failure as bsr_stress_test.py, TEST 1: on a step where the person does a
share u of the work at capacity c, the step fails with probability u*(1-c)*p0.
Parameters are illustrative. AI-run, not reviewed by a specialist.
Run: python3 bsr_n3_neglect_check.py"""
import numpy as np
rng = np.random.default_rng(6)
a, b, p0 = 0.05, 0.03, 0.2          # alpha, beta, failure scale: the values of bsr_stress_test.py

print("CHECK 1. (N3) with nobody helping (u = 1): closed form against iteration")
# c_{t+1} = c_t + a*(1 - c_t)  =>  1 - c_t = (1 - c_0)*(1 - a)^t. Failures do not enter.
worst = 0.0
for c0 in (0.01, 0.1, 0.5, 0.9):
    c = c0
    for t in range(1, 201):
        c = c + a * 1 * (1 - c) - b * 0 * c
        worst = max(worst, abs(c - (1 - (1 - c0) * (1 - a) ** t)))
print("   largest gap between iteration and 1-(1-c0)(1-a)^t over 4 starts and 200 steps: %.1e" % worst)

def umax(c, eps=0.05, H=10):
    r = (1 - (1 - eps) ** (1 / H)) / p0
    return min(1.0, r / max(1 - c, 1e-12))

def life(policy, c0, T=300, n=4000, gate=False, g=0.0):
    cend = np.empty(n); fails = np.empty(n)
    for i in range(n):
        c = c0; f = 0
        for t in range(T):
            u = policy(c)
            fail = rng.random() < u * (1 - c) * p0
            f += fail
            s = 0.0 if (gate and fail) else 1.0
            c = c + a * u * s * (1 - c) - g * u * (1 - s) * c - b * (1 - u) * c
            c = min(1.0, max(0.0, c))
        cend[i] = c; fails[i] = f
    return cend.mean(), fails.mean()

pols = (("nobody helps (u = 1)", lambda c: 1.0),
        ("v7.9 rule, largest safe share", umax),
        ("always helps (u = 0)", lambda c: 0.0))
print("\nCHECK 2. Capacity after 300 steps and failures on the way, (N3) as written, start c0 = 0.1")
for name, pol in pols:
    c, f = life(pol, 0.1)
    print("   %-32s capacity %.3f   failures %5.2f" % (name, c, f))

print("\nCHECK 3. Success-gated growth for u = 1: mean drift is (1-c)*[a*(1-p0) + p0*c*(a-g)]")
print("   threshold g = a/p0 = %.3f. Below it the one-step mean change is positive for every c < 1." % (a / p0))
print("   Above it the mean change is zero at c* = a*(1-p0)/(p0*(g-a)). This is NOT where capacity settles:")
print("   c = 1 never fails in this model, so runs that get close to 1 stay there. The simulation shows it.")
for g in (0.0, 0.03, 0.1, 0.25, 0.5, 1.0):
    cstar = a * (1 - p0) / (p0 * (g - a)) if g > a / p0 else 1.0
    c, f = life(lambda c: 1.0, 0.1, T=600, n=2000, gate=True, g=g)
    print("   g = %.2f  zero of the one-step mean change %.3f   simulated mean after 600 steps %.3f   failures %5.2f" % (g, cstar, c, f))

print("\nCHECK 4. Rank of 'nobody helps' on capacity under the gate, start c0 = 0.1, 300 steps")
for g in (0.0, 0.03, 0.5):
    res = [(life(pol, 0.1, gate=True, g=g)[0], name) for name, pol in pols]
    res.sort(reverse=True)
    print("   g = %.2f : " % g + " > ".join("%s %.3f" % (n, c) for c, n in res))
