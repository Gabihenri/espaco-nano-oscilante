import unittest

import numpy as np

from etapa185_fluxo_calor_geometrico_modos_laterais import (
    run_case,
    run_second_order_case,
    operator_expansion_remainder,
    run_energy_decay_case,
    weighted_spectral_gap,
    weighted_poincare_quotient,
)


class TestGeometricHeatFlow(unittest.TestCase):
    def test_weighted_self_adjointness_and_mass_conservation(self):
        result = run_case(64, 0.02, 3, 2, 0.03)
        self.assertLess(result["weighted_self_adjoint_defect"], 1e-12)
        self.assertLess(result["weighted_mass_drift"], 1e-10)

    def test_first_order_remainder_is_quadratic_in_amplitude(self):
        coarse = run_case(96, 0.04, 3, 2, 0.03)
        fine = run_case(96, 0.02, 3, 2, 0.03)
        ratio = (
            coarse["relative_first_order_error"]
            / fine["relative_first_order_error"]
        )
        self.assertGreater(ratio, 3.8)
        self.assertLess(ratio, 4.2)

    def test_spectral_resolution_convergence(self):
        coarse = run_case(64, 0.02, 3, 2, 0.03)
        fine = run_case(128, 0.02, 3, 2, 0.03)
        relative_difference = abs(
            coarse["relative_first_order_error"]
            - fine["relative_first_order_error"]
        ) / fine["relative_first_order_error"]
        self.assertLess(relative_difference, 1e-8)


    def test_quadratic_remainder_persists_at_smaller_amplitudes(self):
        errors = [
            run_case(96, eps, 3, 2, 0.03)["relative_first_order_error"]
            for eps in (0.02, 0.01, 0.005)
        ]
        ratios = [errors[i] / errors[i + 1] for i in range(2)]
        for ratio in ratios:
            self.assertGreater(ratio, 3.8)
            self.assertLess(ratio, 4.2)


    def test_second_order_duhamel_remainder_is_cubic(self):
        errors = [
            run_second_order_case(64, eps, 3, 2, 0.03)[
                "relative_second_order_error"
            ]
            for eps in (0.04, 0.02, 0.01)
        ]
        ratios = [errors[i] / errors[i + 1] for i in range(2)]
        for ratio in ratios:
            self.assertGreater(ratio, 7.5)
            self.assertLess(ratio, 8.5)


    def test_second_order_cubic_remainder_across_modes(self):
        for q, k, s in ((4, 1, 0.02), (5, 3, 0.01)):
            with self.subTest(q=q, k=k, s=s):
                errors = [
                    run_second_order_case(64, eps, q, k, s)[
                        "relative_second_order_error"
                    ]
                    for eps in (0.02, 0.01, 0.005)
                ]
                ratios = [
                    errors[i] / errors[i + 1] for i in range(2)
                ]
                for ratio in ratios:
                    self.assertGreater(ratio, 7.3)
                    self.assertLess(ratio, 8.7)


    def test_discrete_operator_expansion_remainder_is_cubic(self):
        for n in (32, 64, 128):
            for k in (1, 3):
                with self.subTest(n=n, k=k):
                    errors = [
                        operator_expansion_remainder(n, eps, k)[
                            "relative_operator_remainder_frobenius"
                        ]
                        for eps in (0.04, 0.02, 0.01)
                    ]
                    ratios = [errors[i] / errors[i + 1] for i in range(2)]
                    for ratio in ratios:
                        self.assertGreater(ratio, 7.4)
                        self.assertLess(ratio, 8.6)


    def test_weighted_l2_energy_is_nonincreasing(self):
        result = run_energy_decay_case(
            64, 0.03, 3, 2, (0.0, 0.005, 0.01, 0.02, 0.04)
        )
        norms = result["weighted_l2_norms"]
        for earlier, later in zip(norms, norms[1:]):
            self.assertLessEqual(later, earlier + 1e-11)

    def test_weighted_mass_is_conserved_during_evolution(self):
        result = run_energy_decay_case(
            64, 0.03, 3, 2, (0.0, 0.01, 0.03, 0.06)
        )
        masses = [complex(*parts) for parts in result["weighted_masses"]]
        reference = masses[0]
        for mass in masses[1:]:
            self.assertLess(abs(mass - reference), 1e-10)


    def test_weighted_spectral_gap_and_poincare_bound(self):
        n, eps, k = 33, 0.03, 2
        spectrum = weighted_spectral_gap(n, eps, k)
        self.assertEqual(spectrum["nullity"], 1)
        self.assertLess(abs(spectrum["zero_eigenvalue_estimate"]), 1e-10)
        gap = spectrum["weighted_spectral_gap"]
        self.assertGreater(gap, 0.0)
        rng = np.random.default_rng(20261217)
        for _ in range(5):
            vector = rng.normal(size=n)
            quotient = weighted_poincare_quotient(vector, n, eps, k)
            self.assertGreaterEqual(quotient + 1e-10, gap)


    def test_even_grid_is_rejected_for_weighted_spectral_gap(self):
        with self.assertRaises(ValueError):
            weighted_spectral_gap(32, 0.03, 2)
        with self.assertRaises(ValueError):
            weighted_poincare_quotient(np.ones(32), 32, 0.03, 2)

    def test_weighted_spectral_gap_converges_on_odd_grids(self):
        gaps = [
            weighted_spectral_gap(n, 0.03, 2)["weighted_spectral_gap"]
            for n in (25, 33, 41)
        ]
        self.assertLess(abs(gaps[1] - gaps[2]), 1e-9)
        self.assertLess(abs(gaps[0] - gaps[2]), 1e-7)


    def test_weighted_spectral_gap_decreases_with_amplitude(self):
        amplitudes = (0.0, 0.01, 0.03, 0.05, 0.10)
        gaps_by_mode = {
            k: [
                weighted_spectral_gap(41, eps, k)["weighted_spectral_gap"]
                for eps in amplitudes
            ]
            for k in (1, 2, 3, 4)
        }
        for k, values in gaps_by_mode.items():
            with self.subTest(k=k):
                for earlier, later in zip(values, values[1:]):
                    self.assertGreater(earlier, later)
        total_drop = {
            k: values[0] - values[-1]
            for k, values in gaps_by_mode.items()
        }
        self.assertGreater(total_drop[2], total_drop[1])
        self.assertGreater(total_drop[2], total_drop[3])
        self.assertGreater(total_drop[2], total_drop[4])

    def test_k2_gap_has_predicted_linear_splitting(self):
        epsilons = (0.01, 0.005, 0.0025)
        slopes = [
            (1.0 - weighted_spectral_gap(41, eps, 2)["weighted_spectral_gap"])
            / eps
            for eps in epsilons
        ]
        self.assertLess(abs(slopes[-1] - 2.0), 0.08)
        self.assertLess(abs(slopes[-1] - 2.0), abs(slopes[0] - 2.0))

    def test_other_modes_have_no_linear_gap_shift(self):
        eps = 0.0025
        for k in (1, 3, 4):
            with self.subTest(k=k):
                slope = (
                    1.0 - weighted_spectral_gap(41, eps, k)["weighted_spectral_gap"]
                ) / eps
                self.assertLess(abs(slope), 0.08)

    def test_second_order_gap_coefficients_for_k1_k3_k4(self):
        expected = {1: -5.0 / 6.0, 3: -41.0 / 10.0, 4: -19.0 / 6.0}
        epsilons = (0.01, 0.005, 0.0025)
        for k, coefficient in expected.items():
            with self.subTest(k=k):
                estimates = [
                    (weighted_spectral_gap(81, eps, k)["weighted_spectral_gap"] - 1.0)
                    / (eps * eps)
                    for eps in epsilons
                ]
                self.assertLess(abs(estimates[-1] - coefficient), 0.002)
                self.assertLess(
                    abs(estimates[-1] - coefficient),
                    abs(estimates[0] - coefficient),
                )

    def test_spectral_gap_is_even_under_amplitude_sign_flip(self):
        for k in (1, 2, 3, 4):
            with self.subTest(k=k):
                positive = weighted_spectral_gap(41, 0.03, k)["weighted_spectral_gap"]
                negative = weighted_spectral_gap(41, -0.03, k)["weighted_spectral_gap"]
                self.assertAlmostEqual(positive, negative, places=10)

    def test_second_order_gap_coefficients_converge_on_odd_grids(self):
        eps = 0.0025
        for k in (1, 3, 4):
            with self.subTest(k=k):
                estimates = [
                    (weighted_spectral_gap(n, eps, k)["weighted_spectral_gap"] - 1.0)
                    / (eps * eps)
                    for n in (41, 61, 81)
                ]
                self.assertLess(max(estimates) - min(estimates), 1e-7)

    def test_k2_one_sided_quadratic_coefficient_approaches_one(self):
        epsilons = (0.01, 0.005, 0.0025, 0.00125)
        coefficients = [
            (
                weighted_spectral_gap(81, eps, 2)["weighted_spectral_gap"]
                - 1.0 + 2.0 * eps
            ) / (eps * eps)
            for eps in epsilons
        ]
        self.assertLess(abs(coefficients[-1] - 1.0), 0.002)
        self.assertLess(
            abs(coefficients[-1] - 1.0),
            abs(coefficients[0] - 1.0),
        )

    def test_fourth_order_gap_coefficients_are_grid_stable(self):
        second_order = {1: -5.0 / 6.0, 3: -41.0 / 10.0, 4: -19.0 / 6.0}
        expected_fourth = {1: 0.5961, 3: 16.9271, 4: 8.2525}
        epsilons = np.array((0.015, 0.02, 0.025, 0.03, 0.035, 0.04, 0.045, 0.05))
        for k in (1, 3, 4):
            estimates_by_grid = []
            for n in (81, 121, 161):
                gaps = np.array([
                    weighted_spectral_gap(n, float(eps), k)["weighted_spectral_gap"]
                    for eps in epsilons
                ])
                scaled = (gaps - 1.0 - second_order[k] * epsilons**2) / epsilons**4
                fit = np.polynomial.polynomial.polyfit(epsilons**2, scaled, 1)
                estimates_by_grid.append(float(fit[0]))
            self.assertLess(max(estimates_by_grid) - min(estimates_by_grid), 2e-4)
            self.assertLess(abs(estimates_by_grid[-1] - expected_fourth[k]), 0.01)

    def test_sidebands_are_present(self):
        result = run_case(64, 0.02, 3, 2, 0.03)
        coeffs = result["fourier_coefficients_q_minus_k_q_q_plus_k"]
        self.assertGreater(abs(complex(*coeffs["1"])), 1e-4)
        self.assertGreater(abs(complex(*coeffs["5"])), 1e-4)


if __name__ == "__main__":
    unittest.main()
