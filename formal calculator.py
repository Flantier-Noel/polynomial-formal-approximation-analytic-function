from math import gcd

class _const():
    ...

class fracF():
    autoSimplify = True

    def simplify(self):
        g = gcd(self.up, self.down)
        self.up //= g
        self.down //= g

    def __init__(self, p:int, q:int):
        if q == 0 : raise ZeroDivisionError

        self.up = p
        self.down = q

        if fracF.autoSimplify : self.simplify()

    def __str__(self): 
        if self.down == 1 : return str(self.up)
        return str(self.up)+'/'+str(self.down)
    __repr__ = __str__

    __neg__ = lambda self : fracF(-self.up, self.down)

    def __add__(self, other):
        p = self.up*other.down + other.up*self.down
        q = self.down*other.down
        return fracF(p, q)
    __sub__ = lambda self, other : self+(-other)

    def __mul__(self, other):
        p = self.up*other.up
        q = self.down*other.down
        return fracF(p, q)

    def __truediv__(self, other):
        p = self.up*other.down
        q =self.down*other.up
        return fracF(p, q)

    __eq__ = lambda self, other : (self.up*other.down == other.up*self.down)

    def eval(self, digit=3):
        true_val = self.up/self.down
        return round(true_val, digit)

class polynomialF():
    def __init__(self, coeffs:[fracF]):
        self.coeffs = {i:coeffs[i] for i in range(len(coeffs)) if coeffs[i]!=fracF(0, 1)}

    def degree(self):
        nn_coeffs = [i for i in self.coeffs.keys() if self[i]!=fracF(0, 1)]
        return max(nn_coeffs)

    def __getitem__(self, index):
        if index in self.coeffs.keys() : return self.coeffs[index]
        return fracF(0, 1)

    def __setitem__(self, index, value):
        self.coeffs[index]=value

    def __str__(self):
        str_coeffs = [str(self[i])+"X^"+str(i) for i in self.coeffs.keys() if self[i] != fracF(0, 1) if i!=0]
        if self[0] != fracF(0, 1): str_coeffs = [str(self[0])] + str_coeffs
        return ' + '.join(str_coeffs)
    __repr__ = __str__

    def __neg__(self):
        new = polynomialF([])
        for i in self.coeffs.keys(): new[i] = -self[i]
        return new

    def __add__(self, other):
        new = polynomialF([])
        new.coeffs = self.coeffs.copy()
        for i in other.coeffs.keys(): new[i] += other[i]
        return new
    __sub__ = lambda self, other : self+(-other)

    def __mul__(self, other):
        new = polynomialF([])
        d = self.degree()+other.degree()
        for l in range(d+1):
            s = fracF(0, 1)
            for m in range(l+1):
                s += self[m]*other[l-m]
            if s != fracF(0, 1) : new[l] = s
        return new

    def antiderivative(self):
        new = polynomialF([])
        for i in self.coeffs.keys():
            new[i+1] = self[i]*fracF(1, i+1)
        return new
    
    def eval(self, X):
        val = fracF(0, 1)
        i = self.degree()
        while i > 0 :
            val = val*X + self[i]
            i -= 1
        return val

    def integral(self, a, b):
        ad = self.antiderivative()
        return ad.eval(b)-ad.eval(a)