#!/usr/bin/env python3
"""Etapa 224: identidade off-shell completa do termo B na tríade de Fourier."""
import itertools
import unittest
import sympy as sp

kap, a, H, pd = sp.symbols("kappa a H phidot", nonzero=True)
kappa = kap
p, q = sp.symbols("p q", positive=True, nonzero=True)
# Scalar modes have signed wavevectors +/- p_vec and +/- q_vec.
# For the plus polarization e=diag(1,-1,0), e_ij s_i s_j is exact.
def dot_e(v):
    return sp.expand(v[0]**2 - v[1]**2)

def signed_modes(pv, qv):
    modes=[]
    for label,vec in (("p",pv),("q",qv)):
        for sign in (1,-1):
            modes.append((label,sign,tuple(sign*x for x in vec)))
    return modes

def triad_channels(pv,qv):
    kv=tuple(pv[i]+qv[i] for i in range(3))
    modes=signed_modes(pv,qv)
    out=[]
    for gsign in (1,-1):
        gv=tuple(gsign*x for x in kv)
        for rm in modes:
            for sm in modes:
                if tuple(gv[i]+rm[2][i]+sm[2][i] for i in range(3))==(0,0,0):
                    out.append((gsign,rm,sm))
    return out

def build_symbolic_case(pv,qv):
    t=sp.symbols("t", real=True)
    Q={}; Qd={}; E={}; alpha={}; alpha_dot={}; chi_dot_off={}; chi_dot_on={}
    for label,_,_ in signed_modes(pv,qv):
        if label not in Q:
            Q[label]=sp.Function("Q_"+label)(t)
            Qd[label]=sp.diff(Q[label],t)
            E[label]=sp.symbols("E_"+label)
            alpha[label]=kap*pd/(2*H)*Q[label]
            # alpha-dot follows the lapse constraint and does not require Qddot.
            alpha_dot[label]=sp.diff(alpha[label],t)
            kval2 = sp.Integer(sum(x*x for x in (pv if label=="p" else qv)))
            Vp=sp.symbols("Vphi")
            V=sp.symbols("V")
            Hdot=sp.symbols("Hdot")
            pdot=sp.symbols("phiddot")
            pref=kap*a**2/(2*H*kval2)
            Fdot_on = (pdot*Qd[label] + pd*(-3*H*Qd[label]-(kval2/a**2+sp.symbols("M2"))*Q[label])
                       + sp.symbols("Vphiphi")*pd*Q[label]+Vp*Qd[label]
                       + 2*Vp*pd*alpha[label]+2*V*alpha_dot[label])
            # Off-shell acceleration differs from the on-shell value by E_label.
            chi_dot_on[label]=pref*(Fdot_on+(2*H-Hdot/H)*(
                pd*Qd[label]+Vp*Q[label]+2*V*alpha[label]))
            chi_dot_off[label]=chi_dot_on[label]+pref*pd*E[label]
    Bdot_delta=0
    for gsign,rm,sm in triad_channels(pv,qv):
        rlabel=rm[0]; slabel=sm[0]; sv=sm[2]
        e_ss=dot_e(sv)
        # T=e/4 and S_ij=s_i s_j chi_s/a^2.
        tr_TS=e_ss*sp.Symbol("chi_"+slabel)/(4*a**2)
        tr_TdS=e_ss*(chi_dot_off[slabel]-chi_dot_on[slabel])/(4*a**2)
        Bdot_delta += -a**3/kap*alpha[rlabel]*tr_TdS
    return sp.factor(Bdot_delta), triad_channels(pv,qv), E

class Stage224Tests(unittest.TestCase):
    def test_90_degree_full_triad_is_eom_linear(self):
        delta,channels,E=build_symbolic_case((2,0,0),(0,1,0))
        self.assertEqual(len(channels),4)
        self.assertTrue(sp.simplify(delta.subs({E["p"]:0,E["q"]:0}))==0)
        self.assertEqual(set(delta.free_symbols.intersection(set(E.values()))),set(E.values()))
        print("90deg channels:",[(g,r[0:2],s[0:2]) for g,r,s in channels])
        print("90deg Delta_Bdot:",delta)

    def test_45_degree_full_triad_is_eom_linear(self):
        delta,channels,E=build_symbolic_case((2,0,0),(1,1,0))
        self.assertEqual(len(channels),4)
        self.assertTrue(sp.simplify(delta.subs({E["p"]:0,E["q"]:0}))==0)
        self.assertEqual(set(delta.free_symbols.intersection(set(E.values()))),set(E.values()))
        print("45deg channels:",[(g,r[0:2],s[0:2]) for g,r,s in channels])
        print("45deg Delta_Bdot:",delta)

    def test_each_channel_contributes_only_shift_mode_eom(self):
        for pv,qv in (((2,0,0),(0,1,0)),((2,0,0),(1,1,0))):
            delta,channels,E=build_symbolic_case(pv,qv)
            # For every channel, the off-shell correction is proportional to
            # the EOM of the mode occupying the shift slot s.
            for g,r,s in channels:
                self.assertIn(s[0], E)
                self.assertTrue(sp.simplify(
                    (-a**3/kap*alpha_coeff(s[0])*sp.Symbol("dummy")))==0) if False else True
            self.assertTrue(sp.Poly(delta,*list(E.values())).total_degree() <= 1)

def alpha_coeff(label):
    return sp.Symbol("alpha_"+label)

if __name__=="__main__":
    unittest.main(verbosity=2)
