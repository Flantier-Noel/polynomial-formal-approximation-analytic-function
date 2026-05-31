from formal_calculator import*
from math import factorial as fact

a = lambda n :  fracF(1, fact(n))
defaultBase = lambda n : polynomialF([a(k) for k in range(n+1)])
R = 1

dotProduct = lambda u, v, bound : (u*v).integral(*bound)

def GramSchmidt(base, N, bound):
    def memoisation(i, mem):
        if i == N : return mem[-1]
        f_ = base[i]
        for k in range(i):
            f_ -= dotProduct(mem[k], base[i], bound)*mem[k]
        v = dotProduct(f_, f_, bound)
        mem.append(f_/(v**.5)) ## define sqrt !!!
        memoisation(i+1, mem)
    
    return memoisation(0, [])