"""Etapa 151 — aritmética exata de jatos formais.

Representa A(u)=sum(a_n*u^n), n=0..N, com coeficientes SymPy.
Implementa soma, produto, inverso, divisão, raiz quadrada e derivada.
As operações são locais e truncadas; não expandem globalmente o vértice.

Executar:
    python verificadores/jatos_formais_u_etapa151.py

Requer sympy.
"""
from dataclasses import dataclass
import sympy as sp

@dataclass(frozen=True)
class Jet:
    c: tuple

    def __post_init__(self):
        if not self.c:
            raise ValueError("Um jato precisa ter pelo menos um coeficiente.")

    @property
    def order(self):
        return len(self.c)-1

    @classmethod
    def constant(cls, value, order):
        return cls((sp.sympify(value),)+(sp.S.Zero,)*order)

    @classmethod
    def variable(cls, order):
        return cls((sp.S.Zero, sp.S.One)+(sp.S.Zero,)*max(0,order-1))

    def _coerce(self, other):
        if isinstance(other, Jet):
            if other.order != self.order:
                raise ValueError("Ordens incompatíveis.")
            return other
        return Jet.constant(other, self.order)

    def __add__(self, other):
        other=self._coerce(other)
        return Jet(tuple(sp.expand(a+b) for a,b in zip(self.c,other.c)))

    __radd__=__add__

    def __neg__(self):
        return Jet(tuple(-a for a in self.c))

    def __sub__(self, other):
        return self + (-self._coerce(other))

    def __rsub__(self, other):
        return self._coerce(other) + (-self)

    def __mul__(self, other):
        other=self._coerce(other)
        n=self.order
        return Jet(tuple(sp.expand(sum(self.c[j]*other.c[k-j]
                         for j in range(k+1))) for k in range(n+1)))

    __rmul__=__mul__

    def inverse(self):
        a=self.c
        if sp.simplify(a[0]) == 0:
            raise ZeroDivisionError("Termo constante nulo: inverso formal inexistente.")
        b=[1/a[0]]
        for n in range(1,self.order+1):
            b.append(sp.simplify(-sum(a[k]*b[n-k] for k in range(1,n+1))/a[0]))
        return Jet(tuple(b))

    def __truediv__(self, other):
        return self*self._coerce(other).inverse()

    def sqrt(self):
        a=self.c
        if sp.simplify(a[0]) == 0:
            raise ValueError("Esta rotina requer termo constante não nulo.")
        b0=sp.sqrt(a[0])
        b=[b0]
        for n in range(1,self.order+1):
            b.append(sp.simplify((a[n]-sum(b[k]*b[n-k]
                       for k in range(1,n)))/(2*b0)))
        return Jet(tuple(b))

    def derivative(self):
        # Derivada formal d/du, reduzindo a ordem por um.
        if self.order == 0:
            return Jet((sp.S.Zero,))
        return Jet(tuple(sp.expand((k+1)*self.c[k+1])
                         for k in range(self.order)))

    def truncate(self, order):
        if order<0 or order>self.order:
            raise ValueError("Ordem de truncagem inválida.")
        return Jet(self.c[:order+1])


def assert_zero(jet):
    assert all(sp.simplify(x)==0 for x in jet.c), jet.c

if __name__ == "__main__":
    u=Jet.variable(6)
    one=Jet.constant(1,6)
    # (1+u)^(-1)*(1+u)=1
    inv=(one+u).inverse()
    assert_zero((one+u)*inv-one)

    # sqrt((1+u)^2)=1+u in the formal branch with positive constant.
    root=((one+u)*(one+u)).sqrt()
    assert_zero(root-(one+u))

    # Exact coefficient field Q(sqrt(3)).
    r=sp.sqrt(3)
    f=Jet((1+r, 2-r, 3+2*r, -r, 5, 0, 1))
    assert_zero(f/f-one)

    # Derivative agrees with coefficient rule.
    df=f.derivative()
    assert df.c == tuple(sp.expand((k+1)*f.c[k+1])
                         for k in range(6))

    # Verify square-root recurrence on a nontrivial algebraic series.
    g=Jet((2, 1+r, 3-r, 2, 0, 1, -2))
    h=g.sqrt()
    assert_zero(h*h-g)

    print("PASS: soma/produto, inverso, divisão, raiz e derivada formal.")
    print("PASS: coeficientes exatos em Q(sqrt(3)); ordem 6.")
    print("Nota: esta etapa valida o motor de jatos, não deriva ainda c4/c6.")
