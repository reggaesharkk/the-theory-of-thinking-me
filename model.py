"""Reference replay for the constant-input toy model (standard library only)."""
from dataclasses import dataclass
from math import isfinite, sqrt

@dataclass(frozen=True)
class Parameters:
    a: float = 1.2
    b: float = 0.35
    c: float = 1.0
    d: float = 0.30
    e: float = 0.55
    f: float = 0.25
    g: float = 0.45
    T: float = 1.0

    def __post_init__(self):
        if not all(isfinite(x) and x > 0 for x in vars(self).values()):
            raise ValueError("all parameters must be finite and positive")

def rhs(state, p):
    r, psi, gamma = state
    return (p.a*gamma*p.T*(1-r)-p.b*r,
            p.c*r*(1-psi)-p.d*psi,
            p.e*psi+p.f*p.T-p.g*gamma)

def equilibrium(p):
    A = p.c*(p.g*p.b+p.a*p.T*(p.e+p.f*p.T))
    B = p.g*p.b*p.d-p.a*p.T*(p.c*(p.e+p.f*p.T)-p.d*p.f*p.T)
    C = -p.a*p.f*p.T**2*p.d
    disc = sqrt(B*B-4*A*C)
    r = -2*C/(B+disc) if B >= 0 else (-B+disc)/(2*A)
    psi = p.c*r/(p.c*r+p.d)
    gamma = (p.e*psi+p.f*p.T)/p.g
    return r, psi, gamma

def simulate(p, dt=0.01, steps=4000, initial=(0.01,0.01,0.01)):
    if not isfinite(dt) or dt <= 0 or not isinstance(steps,int) or steps < 0:
        raise ValueError("invalid step size or count")
    state = tuple(initial)
    if len(state) != 3 or not all(isfinite(x) for x in state) or not (0<=state[0]<=1 and 0<=state[1]<=1 and state[2]>=0):
        raise ValueError("initial state outside domain")
    for _ in range(steps):
        state = tuple(x+dt*v for x,v in zip(state,rhs(state,p)))
        if not all(isfinite(x) for x in state) or not (0<=state[0]<=1 and 0<=state[1]<=1 and state[2]>=0):
            raise ArithmeticError("Euler step left domain; reduce dt")
    return state

def residual(state,p):
    return max(map(abs,rhs(state,p)))

if __name__ == "__main__":
    p = Parameters()
    state = simulate(p)
    print("Euler terminal state:", state)
    print("Analytic equilibrium:", equilibrium(p))
    print("Product proxy:", state[0]*state[1])
    print("Residual:", residual(state,p))
    print("a,c,R,Psi,product")
    for a in (0.2,1.2,2.5):
        for c in (0.2,1.0,2.5):
            r,psi,gamma=simulate(Parameters(a=a,c=c))
            print(f"{a},{c},{r:.6f},{psi:.6f},{r*psi:.6f}")

