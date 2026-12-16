#!/usr/bin/env python3
"""Localiza uma dobra da condição antiperiódica C1 por sensibilidades variacionais.

A integração usa a fase tau=Omega*t em [0, 2*pi], de modo que o domínio
não depende de Omega. Integra M, dM/deps, dM/dOmega e d²M/dOmega².
O teste é local e não certifica a completude global da fronteira.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import root

GAMMA = 0.03
TWO_PI = 2.0 * np.pi
# Candidato obtido na exploração numérica anterior; root deve refiná-lo.
INITIAL_GUESS = np.array([0.7120757295, 0.6381248567])
CONFIGS = (
    (2.3e-13, 2.3e-14, 3000),
    (5.75e-14, 5.75e-15, 5000),
    (1.0e-13, 1.0e-14, 8000),
)
ROOT_TOL = 1.0e-10
OMEGA_EQUATION_SCALE = 1.0e-2
MAX_CRITICAL_POINT_DRIFT = 2.0e-9
MIN_ABS_FE = 1.0e-4
MIN_ABS_FWW = 1.0e-2
MAX_WIDTH_COEFFICIENT_RELERR = 1.0e-5

# Five previously refined neutral-boundary pairs, independent of this solve.
BOUNDARIES = (
    (0.7120757568125, 0.638115389800634, 0.638134318831805),
    (0.7120757812250, 0.638111829283100, 0.638137874957222),
    (0.7120758056375, 0.638109050824825, 0.638140649023045),
    (0.7120758300500, 0.638106692045759, 0.638143003410261),
    (0.7120758544625, 0.638104605816882, 0.638145085247088),
)


def integrate_sensitivities(eps, omega, rtol, atol, subdivisions):
    """Return F, F_eps, F_omega, F_omegaomega, Liouville residual."""
    def rhs(tau, state):
        m = state[0:4].reshape(2, 2)
        me = state[4:8].reshape(2, 2)
        mw = state[8:12].reshape(2, 2)
        mww = state[12:16].reshape(2, 2)

        b = np.array([
            [0.0, 1.0],
            [-(1.0 + eps * np.cos(tau)), -2.0 * GAMMA],
        ])
        a = b / omega
        a_eps = np.array([
            [0.0, 0.0],
            [-np.cos(tau), 0.0],
        ]) / omega
        a_omega = -a / omega
        a_omegaomega = 2.0 * a / (omega * omega)

        dm = a @ m
        dme = a @ me + a_eps @ m
        dmw = a @ mw + a_omega @ m
        dmww = a @ mww + 2.0 * a_omega @ mw + a_omegaomega @ m
        return np.concatenate((dm.ravel(), dme.ravel(),
                               dmw.ravel(), dmww.ravel()))

    initial = np.concatenate((np.eye(2).ravel(),
                              np.zeros(12, dtype=float)))
    solution = solve_ivp(
        rhs, (0.0, TWO_PI), initial, method="DOP853",
        rtol=rtol, atol=atol, max_step=TWO_PI / subdivisions,
    )
    if not solution.success:
        raise RuntimeError(solution.message)

    state = solution.y[:, -1]
    m = state[0:4].reshape(2, 2)
    me = state[4:8].reshape(2, 2)
    mw = state[8:12].reshape(2, 2)
    mww = state[12:16].reshape(2, 2)

    exponent = -4.0 * np.pi * GAMMA / omega
    z = np.exp(exponent)
    z_w = z * (4.0 * np.pi * GAMMA / omega**2)
    z_ww = z * (
        (4.0 * np.pi * GAMMA / omega**2)**2
        - 8.0 * np.pi * GAMMA / omega**3
    )

    f = float(np.trace(m) + 1.0 + z)
    f_eps = float(np.trace(me))
    f_omega = float(np.trace(mw) + z_w)
    f_omegaomega = float(np.trace(mww) + z_ww)
    liouville = abs(float(np.linalg.det(m)) - z)
    return f, f_eps, f_omega, f_omegaomega, liouville


def solve_fold(config, guess):
    rtol, atol, subdivisions = config

    def equations(x):
        f, _, f_omega, _, _ = integrate_sensitivities(
            x[0], x[1], rtol, atol, subdivisions
        )
        return np.array([f, OMEGA_EQUATION_SCALE * f_omega])

    result = root(equations, guess, method="hybr",
                  options={"xtol": ROOT_TOL, "maxfev": 80})
    if not result.success and np.linalg.norm(equations(result.x), ord=np.inf) > 1e-10:
        raise AssertionError(f"root failure: {result.message}")
    eps_c, omega_c = map(float, result.x)
    f, f_eps, f_omega, f_omegaomega, liouville = integrate_sensitivities(
        eps_c, omega_c, rtol, atol, subdivisions
    )
    if abs(f) > 5e-10:
        raise AssertionError(f"|F| excessivo: {f:.3e}")
    if abs(f_omega) > 5e-8:
        raise AssertionError(f"|F_omega| excessivo: {f_omega:.3e}")
    if abs(f_eps) < MIN_ABS_FE:
        raise AssertionError(f"F_eps degenerado: {f_eps:.3e}")
    if abs(f_omegaomega) < MIN_ABS_FWW:
        raise AssertionError(f"F_omegaomega degenerado: {f_omegaomega:.3e}")
    if liouville > 2e-10:
        raise AssertionError(f"Liouville residual excessivo: {liouville:.3e}")
    ratio = -2.0 * f_eps / f_omegaomega
    if ratio <= 0.0:
        raise AssertionError(f"forma normal não real: -2 F_eps/F_ww={ratio:.9e}")
    coefficient = float(np.sqrt(ratio))
    print(
        f"FOLD eps={eps_c:.15f}; omega={omega_c:.15f}; "
        f"F={f:.3e}; F_eps={f_eps:.12e}; F_omega={f_omega:.3e}; "
        f"F_omegaomega={f_omegaomega:.12e}; "
        f"Liouville={liouville:.3e}; C={coefficient:.12e}; "
        f"nfev={solution_nfev_placeholder(result)}"
    )
    return np.array([eps_c, omega_c]), (f, f_eps, f_omega,
                                       f_omegaomega, liouville, coefficient)


def solution_nfev_placeholder(result):
    # scipy.optimize.root reports function evaluations, not ODE evaluations.
    return int(getattr(result, "nfev", -1))


def main():
    solutions = []
    guess = INITIAL_GUESS.copy()
    for index, config in enumerate(CONFIGS, start=1):
        point, values = solve_fold(config, guess)
        solutions.append((point, values))
        guess = point

    points = np.array([item[0] for item in solutions])
    drift = np.max(np.ptp(points, axis=0))
    if drift > MAX_CRITICAL_POINT_DRIFT:
        raise AssertionError(f"ponto crítico não convergiu: drift={drift:.3e}")

    eps_c, omega_c = solutions[-1][0]
    _, f_eps, _, f_ww, _, coefficient = solutions[-1][1]
    print(f"CONVERGENCE max_coordinate_drift={drift:.3e}")
    print(
        f"NORMAL_FORM omega_+-omega_c = +/- C*sqrt(eps-eps_c); "
        f"C={coefficient:.12e}; sign_ratio={-2*f_eps/f_ww:.12e}"
    )

    relative_errors = []
    for eps, left, right in BOUNDARIES:
        delta = eps - eps_c
        if delta <= 0.0:
            raise AssertionError("fronteira de controle não está acima de eps_c")
        observed = (right - left) / (2.0 * np.sqrt(delta))
        relative_error = abs(observed / coefficient - 1.0)
        relative_errors.append(relative_error)
        print(
            f"WIDTH eps={eps:.13f}; delta={delta:.9e}; "
            f"C_observed={observed:.12e}; "
            f"relative_error={relative_error:.3e}"
        )
    maximum = max(relative_errors)
    if maximum > MAX_WIDTH_COEFFICIENT_RELERR:
        raise AssertionError(
            f"coeficiente da forma normal não concorda com as larguras: "
            f"max relative error={maximum:.3e}"
        )
    print(
        f"SUMMARY configurations={len(CONFIGS)}; boundaries={len(BOUNDARIES)}; "
        f"max_critical_point_drift={drift:.3e}; "
        f"max_width_coefficient_relative_error={maximum:.3e}"
    )
    print(
        "LIMIT: local nondegenerate-fold diagnostics for the trace equation "
        "and five previously sampled boundary pairs; no global boundary "
        "completeness or physical interpretation is established."
    )


if __name__ == "__main__":
    main()
