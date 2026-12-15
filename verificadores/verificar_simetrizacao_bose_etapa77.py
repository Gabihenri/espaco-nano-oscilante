"""Etapa 77 — projetores de Bose na base helicoidal ordenada de dois fônons.
Convenção Jacob–Wick para excitações vetoriais de spin 1:
a troca de partículas em J produz (-1)^J vezes a troca dos rótulos helicoidais.
Este script verifica a álgebra dos projetores; não calcula amplitudes.
"""
import sympy as sp
from itertools import product

helicities = (+1, 0, -1)
channels = list(product(helicities, repeat=2))
index = {state: i for i, state in enumerate(channels)}
P = sp.zeros(9)
for state, i in index.items():
    P[index[(state[1], state[0])], i] = 1

I = sp.eye(9)
P_even = (I + P) / 2
P_odd = (I - P) / 2

assert P**2 == I
assert P_even**2 == P_even
assert P_odd**2 == P_odd
assert P_even * P_odd == sp.zeros(9)
assert P_even + P_odd == I
assert P_even.rank() == 6
assert P_odd.rank() == 3

even_states, odd_states = [], []
for a, b in [(+1,+1),(+1,0),(+1,-1),(0,+1),(0,0),(0,-1),(-1,+1),(-1,0),(-1,-1)]:
    if a == b:
        v = sp.zeros(9,1); v[index[(a,b)]] = 1
        even_states.append(v)
    elif a < b:
        v = sp.zeros(9,1)
        v[index[(a,b)]] = sp.sqrt(2)/2
        v[index[(b,a)]] = sp.sqrt(2)/2
        even_states.append(v)
        w = sp.zeros(9,1)
        w[index[(a,b)]] = sp.sqrt(2)/2
        w[index[(b,a)]] = -sp.sqrt(2)/2
        odd_states.append(w)

B_even = sp.Matrix.hstack(*even_states)
B_odd = sp.Matrix.hstack(*odd_states)
assert B_even.T * B_even == sp.eye(6)
assert B_odd.T * B_odd == sp.eye(3)
assert B_even * B_even.T == P_even
assert B_odd * B_odd.T == P_odd

print("Ordered channels:", channels)
print("Bose-even dimension:", P_even.rank())
print("Bose-odd dimension:", P_odd.rank())
print("Even basis: |++>, |00>, |-->, and three symmetric mixed pairs.")
print("Odd basis: three antisymmetric mixed pairs.")
print("PASS: exchange involution, orthogonal projectors, ranks, completeness.")
print("Scope: kinematic state-space algebra only; no partial-wave amplitudes.")
