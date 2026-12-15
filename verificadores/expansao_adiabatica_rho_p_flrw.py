#!/usr/bin/env python3
"""Explicit adiabatic 0/2/4 stress-energy kernels and conservation checks.

Reference model: free massive minimally coupled scalar in spatially flat FLRW.
Tests use a(eta)=eta^2, m=1, plus a local derivative-scaling family.
This is a kernel-level verification, not a full UV/IR-regulated renormalized
stress tensor calculation.
"""
import mpmath as mp

mp.mp.dps = 30
MASS = mp.mpf("1")


def background(eta):
    return eta**2


def w2(eta, kval, a_func=background):
    om = lambda x: mp.sqrt(kval**2 + MASS**2 * a_func(x)**2)
    return (
        -mp.diff(a_func, eta, 2) / a_func(eta) / (2 * om(eta))
        - mp.diff(om, eta, 2) / (4 * om(eta)**2)
        + 3 * mp.diff(om, eta)**2 / (8 * om(eta)**3)
    )


def w4(eta, kval, a_func=background):
    om = lambda x: mp.sqrt(kval**2 + MASS**2 * a_func(x)**2)
    z = lambda x: w2(x, kval, a_func)
    o, o1, o2 = om(eta), mp.diff(om, eta), mp.diff(om, eta, 2)
    z0, z1, z2 = z(eta), mp.diff(z, eta), mp.diff(z, eta, 2)
    return (
        -z0**2 / (2 * o)
        - z2 / (4 * o**2)
        + o2 * z0 / (4 * o**3)
        + 3 * o1 * z1 / (4 * o**3)
        - 3 * o1**2 * z0 / (4 * o**4)
    )


def adiabatic_parts(eta, kval, a_func=background):
    a = a_func(eta)
    h = mp.diff(a_func, eta) / a
    omf = lambda x: mp.sqrt(kval**2 + MASS**2 * a_func(x)**2)
    om = omf(eta)
    z = w2(eta, kval, a_func)
    z4 = w4(eta, kval, a_func)
    A = h + mp.diff(omf, eta) / (2 * om)
    B = mp.diff(lambda x: w2(x, kval, a_func), eta) / (2 * om) \
        - mp.diff(omf, eta) * z / (2 * om**2)
    C = kval**2 / 3 + MASS**2 * a**2

    rho0 = om
    rho2 = A**2 / (2 * om)
    rho4 = z**2 / (2 * om) + A * B / om - A**2 * z / (2 * om**2)

    p0 = (om - C / om) / 2
    p2 = z * (1 + C / om**2) / 2 + A**2 / (2 * om)
    p4 = (
        z4 * (1 + C / om**2) / 2
        - C * z**2 / (2 * om**3)
        + A * B / om
        - A**2 * z / (2 * om**2)
    )
    return (rho0, rho2, rho4), (p0, p2, p4)


def conservation_defect(order, eta, kval):
    def rho(x):
        return adiabatic_parts(x, kval)[0][order]

    def pressure(x):
        return adiabatic_parts(x, kval)[1][order]

    h = mp.mpf(2) / eta
    return mp.diff(rho, eta) - h * rho(eta) + 3 * h * pressure(eta)


def scaled_raw_difference(lam, kval, eta0=mp.mpf("1")):
    a0 = eta0**2
    a1 = 2 * eta0
    a2 = mp.mpf(2)

    def a_func(x):
        dx = x - eta0
        return a0 + lam * a1 * dx + lam**2 * a2 * dx**2 / 2

    a = a_func(eta0)
    h = mp.diff(a_func, eta0) / a
    omf = lambda x: mp.sqrt(kval**2 + MASS**2 * a_func(x)**2)
    om = omf(eta0)
    C = kval**2 / 3 + MASS**2 * a**2
    Wf = lambda x: omf(x) + w2(x, kval, a_func) + w4(x, kval, a_func)
    W = Wf(eta0)
    Wprime = mp.diff(Wf, eta0)
    D = h + Wprime / (2 * W)
    raw_rho = (W + (D**2 + om**2) / W) / 2
    raw_pressure = (W + (D**2 - C) / W) / 2

    rho_parts, p_parts = adiabatic_parts(eta0, kval, a_func)
    return abs(raw_rho - sum(rho_parts)), abs(raw_pressure - sum(p_parts))


def main():
    print("Adiabatic conservation defects (brackets; common a^-4 prefactor omitted)")
    print("eta     k      order-0       order-2       order-4")
    max_defect = mp.mpf("0")
    for eta in (mp.mpf("0.8"), mp.mpf("1.0"), mp.mpf("1.2")):
        for kval in (mp.mpf("3"), mp.mpf("8"), mp.mpf("16")):
            vals = [abs(conservation_defect(n, eta, kval)) for n in range(3)]
            max_defect = max(max_defect, *vals)
            print(f"{float(eta):.1f}   {float(kval):.0f}   " +
                  "   ".join(f"{float(v):.3e}" for v in vals))
    if max_defect > mp.mpf("1e-10"):
        raise AssertionError(f"Adiabatic-order conservation defect too large: {max_defect}")

    print("\nRaw WKB kernel minus explicit 0+2+4 expansion")
    print("lambda       density remainder      pressure remainder")
    diffs = []
    for lam in (mp.mpf("0.4"), mp.mpf("0.2"), mp.mpf("0.1"), mp.mpf("0.05")):
        dr, dp = scaled_raw_difference(lam, mp.mpf("8"))
        diffs.append((dr, dp))
        print(f"{float(lam):.2f}        {float(dr):.6e}          {float(dp):.6e}")
    rho_ratio = diffs[-2][0] / diffs[-1][0]
    p_ratio = diffs[-2][1] / diffs[-1][1]
    print(f"Last-step halving ratios: rho={float(rho_ratio):.3f}, p={float(p_ratio):.3f}")
    if rho_ratio < 45 or p_ratio < 45:
        raise AssertionError("Remainder does not show the expected sixth-order scaling")
    print("PASS: order-by-order conservation and sixth-order truncation remainder.")
    print("LIMIT: no k-integral, infrared prescription, or renormalization conditions are implemented.")


if __name__ == "__main__":
    main()
