"""Check of objection P3 of the review of 11 December 2026. numpy only. Run: python3 prf_pull_check.py
Escape time from a double well WITH the quadratic allostatic pull of section 2.11:
  dx = [-k x (x^2-1) - p x] dt + sqrt(2D) dW,  reference target h = 0.
Compares a simulation with two formulas:
  isolated well (printed in v6 and v7):  pi*sqrt(2)/k     * exp(k/(4D))
  with the pull (corrected):             pi*sqrt(2)/(k-p) * exp((k-p)^2/(4kD))
"""
import numpy as np
rng=np.random.default_rng(0); dt=0.01
def esc(k,p,D,n=600,tmax=4000.0):
    w=np.sqrt(1-p/k); x=np.full(n,w); t=np.zeros(n); alive=np.ones(n,bool); s=0.0
    while alive.any() and s<tmax:
        m=alive.sum(); xa=x[alive]
        x[alive]=xa+(-k*xa*(xa**2-1)-p*xa)*dt+np.sqrt(2*D*dt)*rng.standard_normal(m)
        s+=dt; done=alive&(x<-0.5*w); t[done]=s; alive&=~done
    return t[~alive].mean(), (~alive).mean()
print(" k    p     D   | simulated (escaped) | isolated formula | formula with pull")
for k,p,D in ((1,0.0,0.08),(1,0.2,0.08),(1,0.2,0.06),(1,0.5,0.06)):
    sim,fr=esc(k,p,D)
    iso=np.pi*np.sqrt(2)/k*np.exp(k/(4*D)); pull=np.pi*np.sqrt(2)/(k-p)*np.exp((k-p)**2/(4*k*D))
    print(f" {k}  {p:.1f}  {D:.2f} | {sim:9.1f} ({fr:.0%})     | {iso:12.1f}     | {pull:10.1f}")
