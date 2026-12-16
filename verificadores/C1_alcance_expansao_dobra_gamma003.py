#!/usr/bin/env python3
"""Testa o alcance local da expansão de dobra C1 por raízes diretas de F."""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq

GAMMA = 0.03
EPS_C = 0.712075729483388
OMEGA_C = 0.638124856774669
C = 0.05725133012512
D = -0.08995695476375
DELTAS = (2.7329112e-8, 1.0e-7, 2.0e-7, 5.0e-7,
          1.0e-6, 2.0e-6, 5.0e-6, 1.0e-5)
CONFIGS = (
    (2.3e-13, 2.3e-14),
    (5.75e-14, 5.75e-15),
    (1.0e-13, 1.0e-14),
)
MAX_REL_CORRECTED_ERROR = 1.0e-4
MIN_IMPROVEMENT_FACTOR = 50.0
MAX_ROOT_CONFIG_DRIFT = 2.0e-9


def monodromy_trace_function(eps, omega, rtol, atol):
    def rhs(tau, state):
        m = state.reshape(2, 2)
        a = np.array([
            [0.0, 1.0],
            [-(1.0 + eps*np.cos(tau)), -2.0*GAMMA],
        ]) / omega
        return (a @ m).ravel()

    sol = solve_ivp(
        rhs, (0.0, 2.0*np.pi), np.eye(2).ravel(),
        method="DOP853", rtol=rtol, atol=atol,
        max_step=2.0*np.pi/80.0,
    )
    if not sol.success:
        raise RuntimeError(sol.message)
    m = sol.y[:, -1].reshape(2, 2)
    z = np.exp(-4.0*np.pi*GAMMA/omega)
    f = float(np.trace(m) + 1.0 + z)
    det_error = abs(float(np.linalg.det(m)) - z)
    return f, det_error


def locate_root(eps, sign, config):
    rtol, atol = config
    delta = eps - EPS_C
    predicted = OMEGA_C + sign*C*np.sqrt(delta) + D*delta
    radius = max(0.08*C*np.sqrt(delta), 2.0e-9)

    def scalar(omega):
        return monodromy_trace_function(eps, omega, rtol, atol)[0]

    for _ in range(12):
        left, right = predicted-radius, predicted+radius
        f_left, f_right = scalar(left), scalar(right)
        if f_left == 0.0:
            root = left
            break
        if f_right == 0.0:
            root = right
            break
        if f_left*f_right < 0.0:
            root = brentq(scalar, left, right, xtol=5.0e-15,
                          rtol=1.0e-14, maxiter=100)
            break
        radius *= 2.0
    else:
        raise AssertionError(
            f"sem bracket para epsilon={eps:.15g}, ramo={sign:+d}"
        )

    f_root, det_error = monodromy_trace_function(eps, root, rtol, atol)
    one_term = OMEGA_C + sign*C*np.sqrt(delta)
    two_term = predicted
    half_width = C*np.sqrt(delta)
    err_one = abs(root-one_term)
    err_two = abs(root-two_term)
    rel_two = err_two/half_width
    print(
        f"ROOT eps={eps:.13f}; delta={delta:.9e}; branch={sign:+d}; "
        f"omega={root:.15f}; err_one={err_one:.6e}; "
        f"err_two={err_two:.6e}; rel_two={rel_two:.6e}; "
        f"F={f_root:.3e}; det={det_error:.3e}"
    )
    if rel_two > MAX_REL_CORRECTED_ERROR:
        raise AssertionError(
            f"erro relativo corrigido excessivo: {rel_two:.3e}"
        )
    return root, err_one, err_two, rel_two, det_error


def main():
    roots_by_config = []
    all_rel = []
    all_one = []
    all_two = []
    all_det = []
    for ci, config in enumerate(CONFIGS, start=1):
        rows = []
        for delta in DELTAS:
            eps = EPS_C + delta
            for sign in (-1, +1):
                row = locate_root(eps, sign, config)
                rows.append(row[0])
                all_one.append(row[1])
                all_two.append(row[2])
                all_rel.append(row[3])
                all_det.append(row[4])
        roots_by_config.append(np.array(rows))
        print(f"CONFIG index={ci}; roots={len(rows)}")

    root_drift = float(np.max(np.ptp(np.vstack(roots_by_config), axis=0)))
    max_rel = max(all_rel)
    max_one = max(all_one)
    max_two = max(all_two)
    max_det = max(all_det)
    improvement = max_one/max_two if max_two > 0.0 else float("inf")
    print(
        f"SUMMARY deltas={len(DELTAS)}; branches=2; configs={len(CONFIGS)}; "
        f"roots={len(all_rel)}; max_corrected_relative_error={max_rel:.6e}; "
        f"max_one_term_error={max_one:.6e}; max_two_term_error={max_two:.6e}; "
        f"improvement_factor={improvement:.6e}; "
        f"root_config_drift={root_drift:.6e}; max_liouville_error={max_det:.6e}"
    )
    if improvement < MIN_IMPROVEMENT_FACTOR:
        raise AssertionError(
            f"ganho da correção D insuficiente: fator {improvement:.3e}"
        )
    if root_drift > MAX_ROOT_CONFIG_DRIFT:
        raise AssertionError(f"raízes não convergiram: {root_drift:.3e}")
    print(
        "LIMIT: oito amplitudes acima do ponto crítico, dois ramos e três "
        "configurações; validação numérica amostrada, sem raio rigoroso "
        "de convergência ou completude global."
    )


if __name__ == "__main__":
    main()
