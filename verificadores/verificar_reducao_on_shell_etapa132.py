"""Etapa 132 — verifica a redução algébrica de S0(t).

Requer mpmath. A verificação é numérica em alta precisão, não intervalar.
A derivada N_L'(0) permanece no verificador da Etapa 131.
"""
import mpmath as mp
mp.mp.dps = 70
a, b = 1/mp.sqrt(3), mp.mpf(4)/5
P, Q = mp.mpf(1), mp.mpf(7)/10

def closed_S0(t):
    disc = -51*t*t - 160*t - 84
    if disc <= 0:
        raise ValueError("discriminante não positivo")
    return (426-143*t-80*mp.sqrt(3)*mp.sqrt(disc))/(230*(7*t+6))

def verify(t):
    x = -(t+2)/(7*t+6)
    if not (-1 < x < 1):
        raise AssertionError("raiz angular não interior")
    S = closed_S0(t)
    lam = S/Q
    R = mp.sqrt(P**2+(Q-S)**2-2*P*(Q-S)*x)
    energy_residual = b*R+a*S-a*(P+Q)
    polynomial = ((16100*t+13800)*S**2
                  +(2860*t-8520)*S+6209*t+13002)
    assert 0 < S < Q
    assert abs(energy_residual) < mp.mpf("1e-60")
    assert abs(polynomial) < mp.mpf("1e-55")
    return x, S, lam, energy_residual

samples = ["-2","-1.8","-1.6","-1.5","-1.4","-1.3",
           "-1.2","-1.1","-1.05","-1.02","-1.01"]
expected_lambdas = [
 "0.0557738491","0.1687047208","0.2833146576",
 "0.3442978861","0.4096014393","0.4811223573",
 "0.5615605899","0.6551189558","0.7088905537",
 "0.7441163808","0.7564352088"
]
for ts, expected in zip(samples, expected_lambdas):
    t = mp.mpf(ts)
    x, S, lam, residual = verify(t)
    assert abs(lam-mp.mpf(expected)) < mp.mpf("6e-10")
    print("t=", ts,
          "cos(delta*)=", mp.nstr(x, 18),
          "S0=", mp.nstr(S, 24),
          "lambda=", mp.nstr(lam, 18),
          "energy residual=", mp.nstr(residual, 5))
print("PASS: ramo radical reproduz as 11 soluções on-shell publicadas.")
