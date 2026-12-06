"""PRF federation toy (section 2.5, claim C6). numpy only. Run: python3 prf_phase_channel_toy.py
Question: two instances are coupled only through a Kuramoto phase term. Can a sender
that WANTS to pass content do so through that term alone?
Sender shifts its natural frequency by +delta or -delta for each bit. The receiver
never sees the sender's state: it only feels kappa*sin(z_s - z_r) in its own phase.
The receiver decodes each bit from its own average phase velocity over the bit window.
"""
import numpy as np
rng = np.random.default_rng(1)
def run(kappa, delta, T, nbits=400, noise=0.05, dt=0.01):
    bits = rng.integers(0,2,size=nbits)
    zs=zr=0.0; w=1.0; steps=int(T/dt); vel=[]
    for b in bits:
        ws = w + (delta if b else -delta); z0=zr
        for _ in range(steps):
            zs += dt*(ws + kappa*np.sin(zr-zs)) + np.sqrt(dt)*noise*rng.normal()
            zr += dt*(w  + kappa*np.sin(zs-zr)) + np.sqrt(dt)*noise*rng.normal()
        vel.append((zr-z0)/T)
    vel=np.array(vel); dec=(vel>np.median(vel)).astype(int)
    acc=(dec==bits).mean(); return acc
print("coupling kappa | bit window T | bits decoded correctly | rate (bits per time unit)")
for kappa in (0.0, 0.2, 1.0):
    for T in (2.0, 10.0, 40.0):
        a=run(kappa, delta=0.15, T=T)
        print(f"   {kappa:10.1f} | {T:12.0f} | {a:22.2f} | {1/T:.3f}")
