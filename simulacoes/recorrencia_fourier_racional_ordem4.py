#!/usr/bin/env python3
"""Exact rational Fourier perturbation recurrence for the k=3,4 gap branches.

No floating-point arithmetic or third-party dependencies are used.  The
Fourier class is n_j = 1 + j*k, with v_0(epsilon)=1.  Coefficients are
computed recursively from N(epsilon)v = lambda(epsilon)M(epsilon)v.
"""
from __future__ import annotations

from fractions import Fraction
from math import factorial


def fourier_coefficient(a: int, q: int, order: int) -> Fraction:
    """[epsilon**order] exp(a*epsilon*cos(k*x)) at Fourier offset q."""
    q = abs(q)
    if order < q or (order - q) % 2:
        return Fraction(0)
    r = (order - q) // 2
    return Fraction(a**order, 2**order * factorial(r) * factorial(r + q))


def gap_branch_coefficients(k: int, cutoff: int = 4, order: int = 4) -> tuple[Fraction, ...]:
    """Return lambda_0,...,lambda_order for the branch from mode n=1.

    The recurrence assumes the unperturbed eigenvalue 1 is simple inside
    this Fourier congruence class.  For k=1,2 the +/-1 degeneracy requires
    a separate degenerate perturbation treatment and is intentionally refused.
    """
    if type(k) is not int or k < 3:
        raise ValueError("this nondegenerate recurrence is restricted to integer k >= 3")
    if type(cutoff) is not int or cutoff < order:
        raise ValueError("cutoff must be an integer at least as large as order")
    if type(order) is not int or order < 1:
        raise ValueError("order must be a positive integer")

    modes = list(range(-cutoff, cutoff + 1))
    frequencies = {j: 1 + j * k for j in modes}
    index = {j: i for i, j in enumerate(modes)}
    center = index[0]
    size = len(modes)

    N = {
        p: [[Fraction(frequencies[j] * frequencies[l]) *
             fourier_coefficient(1, j - l, p) for l in modes] for j in modes]
        for p in range(order + 1)
    }
    M = {
        p: [[fourier_coefficient(3, j - l, p) for l in modes] for j in modes]
        for p in range(order + 1)
    }

    # v[mode_index][epsilon_order], with the central Fourier coefficient fixed.
    v = [[Fraction(0) for _ in range(order + 1)] for _ in modes]
    v[center][0] = Fraction(1)
    lam = [Fraction(0) for _ in range(order + 1)]
    lam[0] = Fraction(1)

    for p in range(1, order + 1):
        # Noncentral equations determine v_{j,p}; N_0-lambda_0 M_0 is diagonal.
        for j in modes:
            if j == 0:
                continue
            i = index[j]
            residual = Fraction(0)
            for t in range(1, p + 1):
                for ell in modes:
                    residual += N[t][i][index[ell]] * v[index[ell]][p - t]
            for a in range(p + 1):
                for t in range(p - a + 1):
                    if a == 0 and t == 0:
                        continue
                    for ell in modes:
                        residual -= (
                            lam[a] * M[t][i][index[ell]]
                            * v[index[ell]][p - a - t]
                        )
            denominator = frequencies[j] ** 2 - 1
            if denominator == 0:
                raise ValueError("unperturbed eigenvalue is degenerate in this truncation")
            v[i][p] = -residual / denominator

        # The central equation determines lambda_p; its unknown term is -lambda_p.
        residual = Fraction(0)
        for t in range(1, p + 1):
            for ell in modes:
                residual += N[t][center][index[ell]] * v[index[ell]][p - t]
        for a in range(p):
            for t in range(p - a + 1):
                if a == 0 and t == 0:
                    continue
                for ell in modes:
                    residual -= (
                        lam[a] * M[t][center][index[ell]]
                        * v[index[ell]][p - a - t]
                    )
        lam[p] = residual

    return tuple(lam)


if __name__ == "__main__":
    for k in (3, 4):
        coeffs = gap_branch_coefficients(k, cutoff=4, order=4)
        print(f"k={k}: " + ", ".join(str(value) for value in coeffs))
