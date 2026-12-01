"""PRF order-tracking toy (section 2.9). numpy only. Run: python3 prf_order_toy.py
Three checks:
 A. An order-blind store (sees which events happened, not their order) on histories
    whose state is a product of permutations of 5 objects (the group S5).
 B. A bounded read (sees only the last k events, in order) on the same histories.
 C. A one-number gated update with no matrix (diagonal) on an order-sensitive
    'betrayal / repair' history of the kind the paper uses as its example.
"""
import numpy as np, itertools, collections
rng = np.random.default_rng(0)
gens = [np.array(p) for p in ([1,0,2,3,4],[1,2,3,4,0],[0,2,1,3,4],[4,0,1,2,3])]  # do not commute
def compose(seq):
    s = np.arange(5)
    for g in seq: s = g[s]
    return tuple(s)
def parity(p):
    p=list(p); n=0
    for i in range(5):
        while p[i]!=i:
            j=p[i]; p[i],p[j]=p[j],p[i]; n+=1
    return n%2
def best_guess_acc(key_fn, n, trials=300, resample=200):
    """Accuracy of the best possible answer given only key_fn(history)."""
    acc_state=acc_par=0
    for _ in range(trials):
        h = rng.integers(0,4,size=n)
        true = compose([gens[i] for i in h])
        # sample histories that look identical to the store
        outs=collections.Counter(); pars=collections.Counter()
        for _ in range(resample):
            h2 = key_fn(h)
            st = compose([gens[i] for i in h2]); outs[st]+=1; pars[parity(st)]+=1
        acc_state += outs.most_common(1)[0][0]==true
        acc_par   += pars.most_common(1)[0][0]==parity(true)
    return acc_state/trials, acc_par/trials
print("A. Order-blind store: best possible accuracy on the final state (chance = 1/120 = 0.008)")
print("   n events | full state | parity (does not depend on order)")
for n in (2,4,8,16,32):
    a,p = best_guess_acc(lambda h: rng.permutation(h), n)
    print(f"   {n:8d} | {a:10.2f} | {p:.2f}")
print("B. Bounded read of the last k=4 events, earlier events unknown")
print("   n events | full state")
for n in (4,6,8,16,32):
    k=4
    a,_ = best_guess_acc(lambda h: np.concatenate([rng.integers(0,4,size=len(h)-k), h[-k:]]), n)
    print(f"   {n:8d} | {a:10.2f}")
print("C. One gated number, no matrix: trust x, betrayal sets x to -1, repair sets x to +1, small talk leaves x")
ok=0; N=2000
for _ in range(N):
    ev = rng.choice(["b","r","s"], size=40, p=[.1,.1,.8])
    x=0.0
    for e in ev:
        gate = 1.0 if e=="s" else 0.0          # diagonal, input-dependent
        write = {"b":-1.0,"r":1.0,"s":0.0}[e]
        x = gate*x + write
    last = [e for e in ev if e!="s"]
    truth = 0.0 if not last else (-1.0 if last[-1]=="b" else 1.0)
    ok += (x==truth)
print(f"   correct on {ok}/{N} histories of 40 events; 'betrayal then repair' and 'repair then betrayal' end at {+1.0} and {-1.0}")
