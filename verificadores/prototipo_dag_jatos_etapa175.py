"""Etapa 175 — protótipo isolado de DAGs para coeficientes de jatos.

Não modifica Jet, Dual, PJet nem classes globais. A árvore própria só vira
expressão SymPy canônica na fronteira materialize(). Escopo: soma, produto,
convolução truncada, paridade e regra do produto dual em dados exatos.
"""
from dataclasses import dataclass
import importlib.util
import sys
from pathlib import Path
import sympy as sp

HERE = Path(__file__).resolve().parent
source = HERE / "jatos_formais_u_etapa151.py"
spec = importlib.util.spec_from_file_location("jet_reference_etapa175", source)
reference = importlib.util.module_from_spec(spec)
sys.modules[spec.name] = reference
spec.loader.exec_module(reference)
Jet = reference.Jet


@dataclass(frozen=True)
class Expr:
    op: str
    args: tuple

    @staticmethod
    def coerce(value):
        return value if isinstance(value, Expr) else Expr("const", (sp.sympify(value),))

    def __add__(self, other):
        other = Expr.coerce(other)
        if self.op == "const" and other.op == "const":
            return Expr.coerce(self.args[0] + other.args[0])
        return Expr("add", (self, other))

    __radd__ = __add__

    def __neg__(self):
        if self.op == "const":
            return Expr.coerce(-self.args[0])
        return Expr("neg", (self,))

    def __sub__(self, other):
        return self + (-Expr.coerce(other))

    def __rsub__(self, other):
        return Expr.coerce(other) + (-self)

    def __mul__(self, other):
        other = Expr.coerce(other)
        if self.op == "const" and other.op == "const":
            return Expr.coerce(self.args[0] * other.args[0])
        if self.op == "const" and self.args[0] == 0:
            return self
        if other.op == "const" and other.args[0] == 0:
            return other
        if self.op == "const" and self.args[0] == 1:
            return other
        if other.op == "const" and other.args[0] == 1:
            return self
        return Expr("mul", (self, other))

    __rmul__ = __mul__

    def __truediv__(self, other):
        return Expr("div", (self, Expr.coerce(other)))

    def sqrt(self):
        return Expr("sqrt", (self,))

    def materialize(self):
        if self.op == "const":
            return self.args[0]
        if self.op == "add":
            return self.args[0].materialize() + self.args[1].materialize()
        if self.op == "mul":
            return self.args[0].materialize() * self.args[1].materialize()
        if self.op == "neg":
            return -self.args[0].materialize()
        if self.op == "div":
            return self.args[0].materialize() / self.args[1].materialize()
        if self.op == "sqrt":
            return sp.sqrt(self.args[0].materialize())
        raise ValueError(self.op)


@dataclass(frozen=True)
class LazyJet:
    c: tuple

    def __post_init__(self):
        if not self.c:
            raise ValueError("jato vazio")
        object.__setattr__(self, "c", tuple(Expr.coerce(x) for x in self.c))

    @property
    def order(self):
        return len(self.c) - 1

    @classmethod
    def constant(cls, value, order):
        return cls((Expr.coerce(value),) + (Expr.coerce(0),) * order)

    @classmethod
    def from_reference(cls, jet):
        return cls(tuple(Expr.coerce(x) for x in jet.c))

    def coerce(self, other):
        if isinstance(other, LazyJet):
            if other.order != self.order:
                raise ValueError("ordens incompatíveis")
            return other
        return LazyJet.constant(other, self.order)

    def __add__(self, other):
        other = self.coerce(other)
        return LazyJet(tuple(a + b for a, b in zip(self.c, other.c)))

    __radd__ = __add__

    def __neg__(self):
        return LazyJet(tuple(-a for a in self.c))

    def __sub__(self, other):
        return self + (-self.coerce(other))

    def __mul__(self, other):
        other = self.coerce(other)
        out = []
        for k in range(self.order + 1):
            acc = Expr.coerce(0)
            for j in range(k + 1):
                acc = acc + self.c[j] * other.c[k-j]
            out.append(acc)
        return LazyJet(tuple(out))

    __rmul__ = __mul__

    def inverse(self):
        a = self.c
        if a[0].op == "const" and sp.simplify(a[0].args[0]) == 0:
            raise ZeroDivisionError("termo constante nulo")
        b = [Expr.coerce(1) / a[0]]
        for n in range(1, self.order + 1):
            acc = Expr.coerce(0)
            for k in range(1, n + 1):
                acc = acc + a[k] * b[n-k]
            b.append(-acc / a[0])
        return LazyJet(tuple(b))

    def __truediv__(self, other):
        return self * self.coerce(other).inverse()

    def sqrt(self):
        a = self.c
        if a[0].op == "const" and sp.simplify(a[0].args[0]) == 0:
            raise ValueError("termo constante nulo")
        b0 = a[0].sqrt()
        b = [b0]
        for n in range(1, self.order + 1):
            acc = Expr.coerce(0)
            for k in range(1, n):
                acc = acc + b[k] * b[n-k]
            b.append((a[n] - acc) / (2 * b0))
        return LazyJet(tuple(b))

    def derivative(self):
        if self.order == 0:
            return LazyJet((0,))
        return LazyJet(tuple((k+1) * self.c[k+1] for k in range(self.order)))

    def materialize(self):
        return Jet(tuple(x.materialize() for x in self.c))


@dataclass(frozen=True)
class LazyPJet:
    even: LazyJet
    odd: LazyJet

    @classmethod
    def constant(cls, value, order):
        return cls(LazyJet.constant(value, order), LazyJet.constant(0, order))

    def coerce(self, other):
        return other if isinstance(other, LazyPJet) else LazyPJet.constant(other, self.even.order)

    def __add__(self, other):
        other = self.coerce(other)
        return LazyPJet(self.even + other.even, self.odd + other.odd)

    __radd__ = __add__

    def __neg__(self):
        return LazyPJet(-self.even, -self.odd)

    def __sub__(self, other):
        return self + (-self.coerce(other))

    def __mul__(self, other):
        other = self.coerce(other)
        u = LazyJet((0, 1) + (0,) * (self.even.order - 1))
        return LazyPJet(self.even * other.even + u * self.odd * other.odd,
                        self.even * other.odd + self.odd * other.even)

    __rmul__ = __mul__

    def materialize(self):
        return (self.even.materialize(), self.odd.materialize())


@dataclass(frozen=True)
class LazyDual:
    value: LazyPJet
    derivative: LazyPJet

    @classmethod
    def constant(cls, value, order):
        return cls(LazyPJet.constant(value, order), LazyPJet.constant(0, order))

    def coerce(self, other):
        return other if isinstance(other, LazyDual) else LazyDual.constant(other, self.value.even.order)

    def __add__(self, other):
        other = self.coerce(other)
        return LazyDual(self.value + other.value, self.derivative + other.derivative)

    __radd__ = __add__

    def __mul__(self, other):
        other = self.coerce(other)
        return LazyDual(self.value * other.value,
                        self.derivative * other.value + self.value * other.derivative)

    __rmul__ = __mul__


def assert_same(actual, expected, label):
    a = actual.materialize().c if isinstance(actual, LazyJet) else actual.c
    b = expected.c
    diffs = tuple(sp.simplify(x-y) for x, y in zip(a, b))
    assert len(a) == len(b) and all(x == 0 for x in diffs), (label, diffs)


def assert_pjet_same(actual, expected, label):
    for name, a, b in (("par", actual[0], expected[0]), ("impar", actual[1], expected[1])):
        assert_same(a, b, f"{label}/{name}")


def main():
    eager_a = Jet((1, 2, 3, 4, 0))
    eager_b = Jet((2, -1, 3, 0, 1))
    lazy_a, lazy_b = LazyJet.from_reference(eager_a), LazyJet.from_reference(eager_b)
    assert_same(lazy_a + lazy_b, eager_a + eager_b, "soma")
    assert_same(lazy_a * lazy_b, eager_a * eager_b, "convolução")

    # Paridade: (a_e + z a_o)(b_e + z b_o), u=z².
    ae, ao = Jet((1, 2, 0, 1, 0)), Jet((2, 0, 1, 0, 0))
    be, bo = Jet((3, 1, 0, 0, 0)), Jet((-1, 2, 0, 0, 0))
    A = LazyPJet(LazyJet.from_reference(ae), LazyJet.from_reference(ao))
    B = LazyPJet(LazyJet.from_reference(be), LazyJet.from_reference(bo))
    got = (A * B).materialize()
    expected_even = ae * be + Jet((0, 1, 0, 0, 0)) * ao * bo
    expected_odd = ae * bo + ao * be
    assert_pjet_same(got, (expected_even, expected_odd), "produto paridade")

    # Regra do produto dual: comparar cada componente com referência eager.
    va, vb = LazyPJet(LazyJet.from_reference(ae), LazyJet.from_reference(ao)), LazyPJet.constant(2, 4)
    da, db = LazyPJet(LazyJet.from_reference(bo), LazyJet.from_reference(be)), LazyPJet.constant(3, 4)
    f, g = LazyDual(va, da), LazyDual(vb, db)
    product = f * g
    got_value = product.value.materialize()
    got_derivative = product.derivative.materialize()
    ref_value = (ae * Jet.constant(2,4) + Jet((0,1,0,0,0)) * ao * Jet.constant(0,4),
                 ao * Jet.constant(2,4))
    ref_derivative = (bo * Jet.constant(2,4) + Jet((0,1,0,0,0)) * be * Jet.constant(0,4)
                      + ae * Jet.constant(3,4) + Jet((0,1,0,0,0)) * ao * Jet.constant(0,4),
                      ao * Jet.constant(3,4) + be * Jet.constant(2,4))
    assert_pjet_same(got_value, ref_value, "dual valor")
    assert_pjet_same(got_derivative, ref_derivative, "dual derivada")

    # Recorrências formais lazy: inverso, divisão, raiz e derivada.
    f0 = Jet((2, 1, sp.sqrt(3), 2, 0, 1))
    lf0 = LazyJet.from_reference(f0)
    assert_same(lf0.inverse(), f0.inverse(), "inverso")
    assert_same(lf0 / LazyJet.constant(2, f0.order), f0 / 2, "divisão")
    g0 = Jet((2, 1 + sp.sqrt(3), 3 - sp.sqrt(3), 2, 0, 1))
    assert_same(LazyJet.from_reference(g0).sqrt(), g0.sqrt(), "raiz formal")
    assert_same(lf0.derivative(), f0.derivative(), "derivada formal")

    print("PASS: DAG independente — soma e convolução coincidem exatamente com Jet.")
    print("PASS: produto par/ímpar coincide exatamente com a álgebra de referência.")
    print("PASS: regra do produto Dual coincide exatamente em dados exatos.")
    print("PASS: inverso, divisão, raiz formal e derivada coincidem coeficiente a coeficiente.")
    print("Limite: sem integração cinemática, derivada angular ou vértices físicos; nenhum ganho de desempenho medido.")


if __name__ == "__main__":
    main()
