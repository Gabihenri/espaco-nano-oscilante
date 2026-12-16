#!/usr/bin/env python3
"""Calcula coeficientes de ordem superior da forma normal da dobra C1.

Integra sensibilidades variacionais de segunda ordem mistas e terceira ordem
em Omega. O diagnóstico é local; não certifica a fronteira global.
"""
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import root

GAMMA = 0.03
TWO_PI = 2.0 * np.pi
INITIAL_GUESS = np.array([0.712075729483382, 0.638124856774670])
CONFIGS = (
    (2.3e-13, 2.3e-14, 3000),
    (5.75e-14, 5.75e-15, 5000),
    (1.0e-13, 1.0e-14, 8000),
)
BOUNDARIES = (
    (0.7120757568125, 0.638115389800634, 0.638134318831805),
    (0.7120757812250, 0.638111829283100, 0.638137874957222),
    (0.7120758056375, 0.638109050824825, 0.638140649023045),
    (0.7120758300500, 0.638106692045759, 0.638143003410261),
    (0.7120758544625, 0.638104605816882, 0.638145085247088),
)
MAX_POINT_DRIFT = 2.0e-9
MAX_NORMAL_FORM_DRIFT = 2.0e-7
MAX_CENTER_SLOPE_ERROR = 1.0e-5


def integrate(eps, omega, config):
    rtol, atol, subdivisions = config

    def rhs(tau, state):
        blocks = [state[i:i+4].reshape(2, 2) for i in range(0, 28, 4)]
        m, me, mw, mww, mee, mew, mwww = blocks
        b = np.array([[0.0, 1.0],
                      [-(1.0 + eps*np.cos(tau)), -2.0*GAMMA]])
        be = np.array([[0.0, 0.0], [-np.cos(tau), 0.0]])
        a = b / omega
        ae = be / omega
        aw = -a / omega
        aww = 2.0*a / omega**2
        awww = -6.0*a / omega**3
        aew = -ae / omega

        return np.concatenate((
            (a @ m).ravel(),
            (a @ me + ae @ m).ravel(),
            (a @ mw + aw @ m).ravel(),
            (a @ mww + 2.0*aw @ mw + aww @ m).ravel(),
            (a @ mee + 2.0*ae @ me).ravel(),
            (a @ mew + ae @ mw + aw @ me + aew @ m).ravel(),
            (a @ mwww + 3.0*aw @ mww + 3.0*aww @ mw + awww @ m).ravel(),
        ))

    initial = np.concatenate((np.eye(2).ravel(), np.zeros(24)))
    sol = solve_ivp(
        rhs, (0.0, TWO_PI), initial, method="DOP853",
        rtol=rtol, atol=atol, max_step=TWO_PI/subdivisions,
    )
    if not sol.success:
        raise RuntimeError(sol.message)
    state = sol.y[:, -1]
    m, me, mw, mww, mee, mew, mwww = [
        state[i:i+4].reshape(2, 2) for i in range(0, 28, 4)
    ]

    k = 4.0*np.pi*GAMMA
    z = np.exp(-k/omega)
    l1 = k/omega**2
    l2 = -2.0*k/omega**3
    l3 = 6.0*k/omega**4
    f = float(np.trace(m) + 1.0 + z)
    fe = float(np.trace(me))
    fw = float(np.trace(mw) + z*l1)
    fww = float(np.trace(mww) + z*(l1*l1 + l2))
    fee = float(np.trace(mee))
    few = float(np.trace(mew))
    fwww = float(np.trace(mwww) + z*(l1**3 + 3.0*l1*l2 + l3))
    liouville = abs(float(np.linalg.det(m)) - z)
    return f, fe, fw, fww, fee, few, fwww, liouville


def solve_one(config, guess):
    def equations(x):
        vals = integrate(float(x[0]), float(x[1]), config)
        return np.array([vals[0], 1.0e-2*vals[2]])

    result = root(equations, guess, method="hybr",
                  options={"xtol": 1.0e-10, "maxfev": 80})
    if not result.success and np.linalg.norm(equations(result.x), np.inf) > 1e-10:
        raise AssertionError(f"falha no ponto crítico: {result.message}")
    point = np.asarray(result.x, dtype=float)
    vals = integrate(point[0], point[1], config)
    f, fe, fw, fww, fee, few, fwww, liouville = vals
    if abs(f) > 5e-10 or abs(fw) > 5e-8:
        raise AssertionError(f"resíduo crítico excessivo: F={f:.3e}, Fw={fw:.3e}")
    if abs(fe) < 1e-4 or abs(fww) < 1e-2:
        raise AssertionError("dobra degenerada ou numericamente não resolvida")
    if liouville > 2e-10:
        raise AssertionError(f"Liouville excessivo: {liouville:.3e}")
    c2 = -2.0*fe/fww
    if c2 <= 0.0:
        raise AssertionError(f"C² não positivo: {c2:.12e}")
    c = float(np.sqrt(c2))
    # Omega_± - Omega_c = ± C sqrt(delta_eps) + D delta_eps + O(delta_eps^(3/2)).
    d = float(-(few + fwww*c2/6.0)/fww)
    print(
        f"HIGHER eps_c={point[0]:.15f}; omega_c={point[1]:.15f}; "
        f"F_eps_eps={fee:.12e}; F_eps_omega={few:.12e}; "
        f"F_omega_omega_omega={fwww:.12e}; C={c:.12e}; D={d:.12e}; "
        f"Liouville={liouville:.3e}; nfev={result.nfev}"
    )
    return point, (c, d, vals)


def main():
    results = []
    guess = INITIAL_GUESS.copy()
    for config in CONFIGS:
        item = solve_one(config, guess)
        results.append(item)
        guess = item[0]

    points = np.array([x[0] for x in results])
    drift = float(np.max(np.ptp(points, axis=0)))
    c_values = np.array([x[1][0] for x in results])
    d_values = np.array([x[1][1] for x in results])
    normal_drift = max(
        float(np.max(np.abs(c_values/c_values[-1] - 1.0))),
        float(np.max(np.abs(d_values/d_values[-1] - 1.0))),
    )
    if drift > MAX_POINT_DRIFT:
        raise AssertionError(f"ponto crítico não convergiu: {drift:.3e}")
    if normal_drift > MAX_NORMAL_FORM_DRIFT:
        raise AssertionError(f"coeficientes não convergiram: {normal_drift:.3e}")

    eps_c, omega_c = points[-1]
    c, d = c_values[-1], d_values[-1]
    center_errors = []
    for eps, left, right in BOUNDARIES:
        delta = eps - eps_c
        if delta <= 0.0:
            raise AssertionError("amplitude de controle não está acima do crítico")
        observed_slope = ((left + right)/2.0 - omega_c)/delta
        error = abs(observed_slope - d)
        center_errors.append(error)
        print(
            f"CENTER eps={eps:.13f}; delta={delta:.9e}; "
            f"D_observed={observed_slope:.12e}; D_predicted={d:.12e}; "
            f"absolute_error={error:.3e}"
        )
    max_center_error = max(center_errors)
    if max_center_error > MAX_CENTER_SLOPE_ERROR:
        raise AssertionError(
            f"termo de assimetria não concorda com centros: {max_center_error:.3e}"
        )
    print(
        f"SUMMARY configs={len(CONFIGS)}; boundaries={len(BOUNDARIES)}; "
        f"critical_point_drift={drift:.3e}; normal_form_relative_drift={normal_drift:.3e}; "
        f"max_center_slope_error={max_center_error:.3e}"
    )
    print(
        "LIMIT: local cubic-order fold expansion and five sampled boundary pairs; "
        "no global completeness or cosmological interpretation."
    )


if __name__ == "__main__":
    main()
