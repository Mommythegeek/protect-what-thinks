"""Does Mitra's memory field (rotalabs-fieldmem 1.1.0, arXiv:2602.21220) keep the ORDER of events?

PRF stream, January 2027 feed step. Runs Mitra's own MemoryField class (fields/memory_field.py,
loaded from the unpacked wheel; nothing in it is modified) and asks one question:
after a sequence of events has been written into the field, can a trained readout of the
field recover a quantity that depends on the order of the events and not only on how many
of each occurred or on which came last?

Events: two generators of the permutation group S5, a = (1 2 3 4 5) and b = (1 2), each
written at its own position. Target: the composed permutation (order-dependent; PRF v7 §2.9
calls this dependence of kind 3, composition).

Baselines computed on the same sequences:
  counts      best accuracy possible knowing only how many a and how many b occurred
  last-m      best accuracy possible knowing counts and the last m events (m = 2, 4)
  exact       a state that applies each event as it arrives (always 100%)

Usage: python3 -I prf_fieldmem_order_check.py /path/to/unpacked/wheel
"""
import sys, importlib.util, itertools, collections
import numpy as np

root = sys.argv[1]
spec = importlib.util.spec_from_file_location("mf", root + "/rotalabs_fieldmem/fields/memory_field.py")
mf = importlib.util.module_from_spec(spec); spec.loader.exec_module(mf)
import jax.numpy as jnp
from sklearn.linear_model import LogisticRegression
from sklearn.neural_network import MLPClassifier

A = (1, 2, 3, 4, 0)          # 5-cycle
B = (1, 0, 2, 3, 4)          # transposition
def compose(p, q):            # apply p, then q
    return tuple(q[i] for i in p)
IDX = {p: i for i, p in enumerate(itertools.permutations(range(5)))}

SHAPE = (48, 48)
POS = {0: (12, 12), 1: (36, 36)}
ONES = jnp.ones(SHAPE[0])

def run_sequence(seq, steps_between=1):
    f = mf.MemoryField(mf.FieldConfig(shape=SHAPE))   # package defaults for every other setting
    for e in seq:
        f.field = f.inject(f.field, ONES, POS[int(e)], 1.0)
        for _ in range(steps_between):
            f.step()
    return np.asarray(f.field)[::4, ::4].ravel()      # 144 numbers read from the field

def best_given(keys, ys):
    """Accuracy of the best guess of y from key, measured on the sample itself (an upper bound)."""
    d = collections.defaultdict(collections.Counter)
    for k, y in zip(keys, ys): d[k][y] += 1
    return sum(c.most_common(1)[0][1] for c in d.values()) / len(ys)

rng = np.random.default_rng(0)
N = 1200
print("n   chance  counts  last-2  last-4  field(linear)  field(MLP)  exact")
for n in (2, 4, 8, 12):
    seqs = rng.integers(0, 2, size=(N, n))
    ys, X = [], []
    for s in seqs:
        p = tuple(range(5))
        for e in s: p = compose(p, A if e == 0 else B)
        ys.append(IDX[p]); X.append(run_sequence(s))
    X = np.array(X); ys = np.array(ys)
    X = (X - X.mean(0)) / (X.std(0) + 1e-9)
    tr, te = slice(0, 900), slice(900, N)
    lin = LogisticRegression(max_iter=2000).fit(X[tr], ys[tr]).score(X[te], ys[te])
    mlp = MLPClassifier(hidden_layer_sizes=(256, 256), max_iter=600, random_state=0).fit(X[tr], ys[tr]).score(X[te], ys[te])
    counts = best_given([int(s.sum()) for s in seqs], ys)
    l2 = best_given([(int(s.sum()), tuple(s[-2:])) for s in seqs], ys)
    l4 = best_given([(int(s.sum()), tuple(s[-4:])) for s in seqs], ys)
    chance = collections.Counter(ys).most_common(1)[0][1] / N
    print(f"{n:<3} {chance:6.2f}  {counts:6.2f}  {l2:6.2f}  {l4:6.2f}  {lin:13.2f}  {mlp:10.2f}  {1.0:5.2f}")
