#!/usr/bin/env python3
"""Expanded spectral-domain scan for the damped Mathieu toy model, gamma=0.03."""
import numpy as np

GAMMA = 0.03
ORDER = 3
CENTER = 0.7120788574
OFFSETS = np.linspace(-1.5e-4, 1.5e-4, 13)
HALF_WIDTHS = (0.28, 0.32, 0.40)
TARGET_SPACING = 5.0e-5
STEPS = 2048
DET_TOL = 5e-10


def spectrum(eps, half_width):
    resonance_center = 2 * np.sqrt(1 - GAMMA * GAMMA) / ORDER
    points = int(round(2 * half_width / TARGET_SPACING)) + 1
    freqs = np.linspace(resonance_center - half_width, resonance_center + half_width, points)
    period = 2 * np.pi / freqs
    h = period / STEPS
    a = np.ones(points); b = np.zeros(points)
    c = np.zeros(points); d = np.ones(points)
    for j in range(STEPS):
        phase = freqs * (j + 0.5) * h
        nu2 = 1 - GAMMA * GAMMA + eps * np.cos(phase)
        if np.any(nu2 <= 0):
            raise AssertionError("non-positive transformed frequency")
        nu = np.sqrt(nu2)
        cs = np.cos(nu * h); sn = np.sin(nu * h)
        p, q, r, s = cs, sn / nu, -nu * sn, cs
        a, b, c, d = p*a + q*c, p*b + q*d, r*a + s*c, r*b + s*d
    tr = a + d
    mu_y = np.zeros(points)
    mask = np.abs(tr) > 2
    radius = 0.5 * (np.abs(tr[mask]) + np.sqrt(tr[mask]**2 - 4))
    mu_y[mask] = np.log(radius) / period[mask]
    mu = mu_y - GAMMA
    det_error = float(np.max(np.abs(a*d - b*c - 1)))
    if det_error > DET_TOL:
        raise AssertionError(f"determinant error {det_error}")
    return freqs, mu, det_error


def parabolic_peak(x, y, i):
    if i == 0 or i == len(y)-1:
        return float(y[i]), float(x[i]), False
    ym, y0, yp = map(float, y[i-1:i+2])
    den = ym - 2*y0 + yp
    if den >= 0 or abs(den) < 1e-30:
        return float(y0), float(x[i]), False
    delta = 0.5 * (ym - yp) / den
    if abs(delta) > 1:
        return float(y0), float(x[i]), False
    dx = float(x[i+1] - x[i])
    return float(y0 - 0.25*(ym-yp)*delta), float(x[i] + delta*dx), True


def main():
    eps_values = CENTER + OFFSETS
    for width in HALF_WIDTHS:
        peak_freqs = []
        peak_values = []
        accepted = 0
        edge_count = 0
        positive_peak_counts = []
        second_peaks = []
        det_max = 0.0
        for eps in eps_values:
            x, y, det = spectrum(float(eps), width)
            det_max = max(det_max, det)
            peaks = np.flatnonzero(
                (y[1:-1] >= y[:-2]) & (y[1:-1] >= y[2:]) & (y[1:-1] > 0)
            ) + 1
            positive_peak_counts.append(len(peaks))
            ranked = peaks[np.argsort(y[peaks])[::-1]] if len(peaks) else np.array([], dtype=int)
            second_peaks.append(float(y[ranked[1]]) if len(ranked) > 1 else float("nan"))
            i = int(np.argmax(y))
            value, frequency, ok = parabolic_peak(x, y, i)
            accepted += int(ok)
            edge_count += int(i in (0, len(y)-1))
            peak_freqs.append(frequency)
            peak_values.append(value)
        print(
            f"EXPANDED width={width:.2f}; points={len(x)}; accepted={accepted}/13; "
            f"edge_global_maxima={edge_count}/13; positive_local_peaks_min={min(positive_peak_counts)}; "
            f"positive_local_peaks_max={max(positive_peak_counts)}; "
            f"global_peak_freq_min={min(peak_freqs):.12e}; global_peak_freq_max={max(peak_freqs):.12e}; "
            f"global_peak_mu_min={min(peak_values):.12e}; global_peak_mu_max={max(peak_values):.12e}; "
            f"second_peak_positive_samples={sum(np.isfinite(second_peaks))}/13; det_max={det_max:.3e}"
        )
    print("OK: expanded spectral-domain scan completed.")
    print("LIMIT: finite grid and fixed temporal resolution; no proof of continuous/global extrema or physical resonance.")


if __name__ == "__main__":
    main()
