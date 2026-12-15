#!/usr/bin/env python3
"""Etapa 225: comparação simbólica off-shell do bloco estático A."""
import sympy as sp
import unittest

A, K, H, pd = sp.symbols('a kappa H phidot', nonzero=True)
Qp, Qq, ap, aq, cp, cq = sp.symbols('Q_p Q_q alpha_p alpha_q chi_p chi_q')
Qpd, Qqd, V, Vphi = sp.symbols('Qdot_p Qdot_q V V_phi')
SQ2 = sp.sqrt(2)
CASES = {
    '90deg': ((2, 0, 0), (0, 1, 0)),
    '45deg': ((2, 0, 0), (1, 1, 0)),
}

def polarization(p, q):
    kx, ky = p[0] + q[0], p[1] + q[1]
    norm2 = kx*kx + ky*ky
    e1 = (-ky/sp.sqrt(norm2), kx/sp.sqrt(norm2), 0)
    e2 = (0, 0, 1)
    return sp.Matrix(3, 3, lambda i,j: (e1[i]*e1[j]-e2[i]*e2[j])/SQ2)

def derive(p, q):
    e = polarization(p, q)
    modes = []
    for vec, amp, lapse, shift in ((p,Qp,ap,cp),(q,Qq,aq,cq)):
        for sign in (1,-1):
            modes.append((sp.Matrix([sign*x for x in vec]), amp/2, lapse/2, shift/2))
    tensors = [sp.Matrix([s*(p[i]+q[i]) for i in range(3)]) for s in (1,-1)]
    eye = sp.eye(3)
    lie = sp.Integer(0); extrinsic = sp.Integer(0); matter = sp.Integer(0)
    direct = sp.Integer(0); shift_action = sp.Integer(0); gravity = sp.Integer(0)
    for g in tensors:
        G = e/2
        for r, Qr, ar, cr in modes:
            beta = sp.I*r*cr/A**2
            Er = cr*(r*r.T)-A**2*H*ar*eye
            Xr = cr*(r*r.T)/A**2-H*ar*eye
            for s, Qs, ass, cs in modes:
                if any(g[i]+r[i]+s[i] != 0 for i in range(3)):
                    continue
                betas = sp.I*s*cs/A**2
                Es = cs*(s*s.T)-A**2*H*ass*eye
                Xs = cs*(s*s.T)/A**2-H*ass*eye
                JL = sp.zeros(3)
                for i in range(3):
                    for j in range(3):
                        JL[i,j] += beta.dot(sp.I*s)*Es[i,j]
                        JL[i,j] += sum(Er[i,m]*(sp.I*s[j]*betas[m]) for m in range(3))
                        JL[i,j] += sum(Er[m,j]*(sp.I*s[i]*betas[m]) for m in range(3))
                lie += 4/A**2*sp.trace(e.T*JL)
                JB = A**2*(2*Xr*Xs-sp.trace(Xr)*Xs+H*ar*Xs)
                extrinsic += 4/A**2*sp.trace(e.T*JB)
                JM = -K*(r*s.T)*Qr*Qs
                matter += 4/A**2*sp.trace(e.T*JM)
                direct += -A/2*sum(G[i,j]*r[i]*s[j]*Qr*Qs for i in range(3) for j in range(3))
                shift_action += -A*pd*sum(G[i,j]*s[j]*r[i]*cr*Qs for i in range(3) for j in range(3))
        for v, Qv, av, chv in modes:
            R = (-G*(v*v.T)-sp.Rational(1,2)*(g*(G*v).T+g*(G.T*v).T-(g.dot(v))*G))*chv/A**2
            for rr, Qrr, arr, chrr in modes:
                if any(g[i]+v[i]+rr[i] != 0 for i in range(3)):
                    continue
                Sr = chrr*(rr*rr.T)/A**2
                gravity += A**3/(2*K)*(4*H*arr*sp.trace(R)+2*sp.trace(Sr*R)-2*sp.trace(Sr)*sp.trace(R))
    geom = sp.factor(lie+extrinsic+matter)
    action_A = sp.factor(direct+shift_action+gravity)
    delta = sp.factor(geom-8*K/A**3*action_A)
    lapse_sub = {ap:K*pd*Qp/(2*H), aq:K*pd*Qq/(2*H)}
    delta_after_lapse = sp.factor(delta.subs(lapse_sub))
    return {
        'polarization': e,
        'geom_lie': sp.factor(lie), 'geom_extrinsic': sp.factor(extrinsic),
        'geom_matter': sp.factor(matter), 'action_direct': sp.factor(direct),
        'action_shift': sp.factor(shift_action), 'action_gravity': sp.factor(gravity),
        'delta_off_shell': delta, 'delta_after_lapse': delta_after_lapse,
    }

RESULTS = {name: derive(*vectors) for name, vectors in CASES.items()}

def impose_linear_constraints(name, result):
    p, q = CASES[name]
    p2, q2 = sum(x*x for x in p), sum(x*x for x in q)
    alpha_p = K*pd*Qp/(2*H)
    alpha_q = K*pd*Qq/(2*H)
    chi_p = K*A**2/(2*H*p2)*(pd*Qpd+Vphi*Qp+2*V*alpha_p)
    chi_q = K*A**2/(2*H*q2)*(pd*Qqd+Vphi*Qq+2*V*alpha_q)
    return sp.factor(result['delta_off_shell'].subs({ap:alpha_p, aq:alpha_q, cp:chi_p, cq:chi_q}))

CONSTRAINED = {name: impose_linear_constraints(name, result) for name, result in RESULTS.items()}

class Stage225Tests(unittest.TestCase):
    def test_exact_kernel_coefficients(self):
        expected = {
            '90deg': {
                'geom_lie': 8*sp.sqrt(2)*H*(ap*cq+aq*cp)/(5*A**2),
                'geom_extrinsic': -4*sp.sqrt(2)*cp*cq/A**4,
                'geom_matter': 8*sp.sqrt(2)*Qp*Qq*K/(5*A**2),
                'action_shift': sp.sqrt(2)*A*pd*(Qp*cq+Qq*cp)/10,
            },
            '45deg': {
                'geom_lie': 4*sp.sqrt(2)*(H*A**2*ap*cq+H*A**2*aq*cp+2*cp*cq)/(5*A**4),
                'geom_extrinsic': -28*sp.sqrt(2)*cp*cq/(5*A**4),
                'geom_matter': 4*sp.sqrt(2)*Qp*Qq*K/(5*A**2),
                'action_shift': sp.sqrt(2)*A*pd*(Qp*cq+Qq*cp)/20,
            },
        }
        for name, blocks in expected.items():
            for key, value in blocks.items():
                self.assertEqual(sp.factor(RESULTS[name][key]-value), 0)

    def test_independent_direct_control(self):
        expected = {
            '90deg': SQ2*A*Qp*Qq/10,
            '45deg': SQ2*A*Qp*Qq/20,
        }
        for name in CASES:
            self.assertEqual(sp.simplify(RESULTS[name]['action_direct']-expected[name]), 0)

    def test_exact_static_residuals(self):
        expected = {
            '90deg': 2*SQ2/(5*A**4)*(8*H*A**2*(ap*cq+aq*cp)
                +2*A**2*K*Qp*Qq-2*A**2*K*pd*(Qp*cq+Qq*cp)-5*cp*cq),
            '45deg': 2*SQ2/(5*A**4)*(4*H*A**2*(ap*cq+aq*cp)
                +A**2*K*Qp*Qq-A**2*K*pd*(Qp*cq+Qq*cp)-5*cp*cq),
        }
        for name, value in expected.items():
            self.assertTrue(sp.simplify(RESULTS[name]['delta_off_shell']-value) == 0)
            self.assertNotEqual(sp.simplify(RESULTS[name]['delta_after_lapse']), 0)

    def test_shift_constraint_does_not_force_static_identity(self):
        for name, residual in CONSTRAINED.items():
            self.assertNotEqual(sp.simplify(residual), 0)
            self.assertFalse(residual.has(ap, aq, cp, cq))

    def test_lapse_constraint_substitution_is_explicit(self):
        for name, result in RESULTS.items():
            expected = result['delta_off_shell'].subs({ap:K*pd*Qp/(2*H), aq:K*pd*Qq/(2*H)})
            self.assertEqual(sp.factor(expected-result['delta_after_lapse']), 0)

if __name__ == '__main__':
    for name, result in RESULTS.items():
        print(f'\\n[{name}]')
        for key, value in result.items():
            if key != 'polarization':
                print(f'{key} = {sp.sstr(value)}')
        print(f'delta_after_lapse_and_shift_constraints = {sp.sstr(CONSTRAINED[name])}')
    unittest.main(verbosity=2)
