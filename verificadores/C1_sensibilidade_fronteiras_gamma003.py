#!/usr/bin/env python3
"""Analisa sensibilidades locais das fronteiras neutras C1 em gamma=0.03.

Os dados são as cinco raízes refinadas e aprovadas pela CI 49807901095.
O ajuste quadrático é descritivo no intervalo amostrado, não uma lei global.
"""
import numpy as np

EPS = np.array([
    0.7120757568125, 0.7120757812250, 0.7120758056375,
    0.7120758300500, 0.7120758544625,
], dtype=float)
LEFT = np.array([
    0.638115389800643, 0.638111829283139, 0.638109050825004,
    0.638106692045712, 0.638104605816852,
], dtype=float)
RIGHT = np.array([
    0.638134318831598, 0.638137874957229, 0.638140649023285,
    0.638143003410075, 0.638145085246889,
], dtype=float)


def main():
    width = RIGHT - LEFT
    if not (np.all(np.diff(LEFT) < 0) and np.all(np.diff(RIGHT) > 0)):
        raise AssertionError("As fronteiras não se deslocam em sentidos opostos.")
    if not np.all(np.diff(width) > 0):
        raise AssertionError("A largura não é estritamente crescente nos dados.")

    span = EPS[-1] - EPS[0]
    x = (EPS - EPS.mean()) / span
    fits = {}
    for name, values in (("left", LEFT), ("right", RIGHT), ("width", width)):
        coeff = np.polyfit(x, values, 2)
        fitted = np.polyval(coeff, x)
        residual = float(np.max(np.abs(fitted - values)))
        derivative_center = float(coeff[1] / span)
        second_derivative = float(2 * coeff[0] / span**2)
        secants = np.diff(values) / np.diff(EPS)
        fits[name] = (derivative_center, second_derivative, residual)
        print(
            f"FIT {name}; d_center={derivative_center:.9e}; "
            f"d2_center={second_derivative:.9e}; "
            f"max_quad_residual={residual:.3e}"
        )
        print("SECANTS " + name + "; " + ",".join(f"{v:.9e}" for v in secants))

    # A largura é a diferença entre as fronteiras: esta identidade deve
    # manter-se também para as derivadas dos ajustes, salvo arredondamento.
    derivative_identity = abs(
        fits["width"][0] - (fits["right"][0] - fits["left"][0])
    )
    if derivative_identity > 1e-8:
        raise AssertionError("Inconsistência entre derivadas das fronteiras e largura.")

    print(
        f"SUMMARY eps_interval=[{EPS[0]:.13f},{EPS[-1]:.13f}]; "
        f"width=[{width[0]:.12e},{width[-1]:.12e}]; "
        f"dwidth_deps_center={fits['width'][0]:.9e}; "
        f"derivative_identity_error={derivative_identity:.3e}"
    )
    print("OK: monotonicity and local sensitivity analysis passed.")
    print("LIMIT: five nearby samples; polynomial coefficients are descriptive only.")


if __name__ == "__main__":
    main()
