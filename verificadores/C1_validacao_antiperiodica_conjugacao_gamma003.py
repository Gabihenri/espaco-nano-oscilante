#!/usr/bin/env python3
"""Validação cruzada da neutralidade antiperiódica C1: monodromia q vs y."""
import numpy as np
from scipy.integrate import solve_ivp

GAMMA = 0.03
ROOTS = [
    (0.7120757568125, 0.638115389800634),
    (0.7120757568125, 0.638134318831805),
    (0.7120757812250, 0.638111829283100),
    (0.7120757812250, 0.638137874957222),
    (0.7120758056375, 0.638109050824825),
    (0.7120758056375, 0.638140649023045),
    (0.7120758300500, 0.638106692045759),
    (0.7120758300500, 0.638143003410261),
    (0.7120758544625, 0.638104605816882),
    (0.7120758544625, 0.638145085247088),
]
RTOL, ATOL = 5.75e-14, 5.75e-15
SUBDIVISIONS = 5000
TRACE_TOL = 2e-9
MATRIX_TOL = 2e-10
EIGEN_TOL = 2e-8
LIOUVILLE_TOL = 2e-10


def monodromy(eps, omega, damped):
    period = 2.0 * np.pi / omega

    def rhs(t, flat):
        x = flat.reshape(2, 2)
        stiffness = (1.0 + eps * np.cos(omega * t) if damped
                     else 1.0 - GAMMA**2 + eps * np.cos(omega * t))
        damping = 2.0 * GAMMA if damped else 0.0
        a = np.array([[0.0, 1.0], [-stiffness, -damping]])
        return (a @ x).reshape(4)

    sol = solve_ivp(
        rhs, (0.0, period), np.eye(2).reshape(4), method="DOP853",
        rtol=RTOL, atol=ATOL, max_step=period / SUBDIVISIONS
    )
    if not sol.success:
        raise RuntimeError(sol.message)
    return sol.y[:, -1].reshape(2, 2), period


def main():
    S = np.array([[1.0, 0.0], [-GAMMA, 1.0]])
    Sinv = np.linalg.inv(S)
    max_matrix = max_trace = max_liouville = max_eigen = 0.0

    for eps, omega in ROOTS:
        Mq, period = monodromy(eps, omega, True)
        My, _ = monodromy(eps, omega, False)
        decay = np.exp(-GAMMA * period)
        reconstructed = decay * (S @ My @ Sinv)
        matrix_error = float(np.max(np.abs(Mq - reconstructed)))

        det_q = float(np.linalg.det(Mq))
        det_expected = float(np.exp(-2.0 * GAMMA * period))
        liouville = abs(det_q - det_expected)
        trace_residual = abs(float(np.trace(Mq)) + 1.0 + det_expected)

        eig_q = np.linalg.eigvals(Mq)
        eig_y = np.linalg.eigvals(My)
        q_target = np.array([-1.0, -det_expected])
        y_target = np.array([-np.exp(GAMMA * period),
                             -np.exp(-GAMMA * period)])
        q_error = min(max(abs(a-b) for a,b in zip(sorted(eig_q.real), sorted(q_target))),
                      max(abs(a-b) for a,b in zip(sorted(eig_q.real), sorted(q_target[::-1]))))
        y_error = min(max(abs(a-b) for a,b in zip(sorted(eig_y.real), sorted(y_target))),
                      max(abs(a-b) for a,b in zip(sorted(eig_y.real), sorted(y_target[::-1]))))
        eigen_error = max(float(q_error), float(y_error))
        hill_trace_residual = abs(float(np.trace(My)) + 2.0*np.cosh(GAMMA*period))

        max_matrix = max(max_matrix, matrix_error)
        max_trace = max(max_trace, trace_residual, hill_trace_residual)
        max_liouville = max(max_liouville, liouville)
        max_eigen = max(max_eigen, eigen_error)

        if matrix_error > MATRIX_TOL:
            raise AssertionError(f"Conjugação falhou: {matrix_error:.3e}")
        if trace_residual > TRACE_TOL or hill_trace_residual > TRACE_TOL:
            raise AssertionError(
                f"Traço antiperiódico falhou: q={trace_residual:.3e}, "
                f"y={hill_trace_residual:.3e}"
            )
        if liouville > LIOUVILLE_TOL:
            raise AssertionError(f"Liouville falhou: {liouville:.3e}")
        if eigen_error > EIGEN_TOL:
            raise AssertionError(f"Autovalores não concordam: {eigen_error:.3e}")

        print(
            f"ROOT eps={eps:.13f}; omega={omega:.15f}; T={period:.12f}; "
            f"trace_q_res={trace_residual:.3e}; "
            f"trace_y_res={hill_trace_residual:.3e}; "
            f"matrix_conjugacy={matrix_error:.3e}; "
            f"Liouville={liouville:.3e}; eig_error={eigen_error:.3e}"
        )

    print(
        f"SUMMARY roots={len(ROOTS)}; max_matrix_conjugacy={max_matrix:.3e}; "
        f"max_trace_residual={max_trace:.3e}; "
        f"max_Liouville={max_liouville:.3e}; max_eigen_error={max_eigen:.3e}"
    )
    print(
        "LIMIT: validates the ten previously refined antiperiodic roots only; "
        "does not prove global completeness of the neutral boundary."
    )


if __name__ == "__main__":
    main()
