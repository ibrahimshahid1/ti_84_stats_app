#!/usr/bin/env python3
"""General-input derivation workflows and regressions for the independent overnight audit."""
import math
import unittest
from fractions import Fraction as F
import sympy as sp
from m2test import run,m,i,k,screen,after,num
from test_joint_analysis import model,lines,value,P,x,y


def inp(*values):
    return [i(v) for v in values]

def grid(xs,ys,q):
    return [m('FORMULA/GRID')]+inp(xs,ys,q)

class Derivations(unittest.TestCase):
    def test_exponential_derives_integral_domain_and_moments(self):
        r=run('M2MGF',[m('EXPONENTIAL RATE')]+inp(7,1,0)+[m('BACK')])
        self.assertIn('DERIVE FROM EXPONENTIAL',r.text)
        self.assertIn('=L∫ e^(-(L-t)x) dx',r.text)
        self.assertIn("M''=2L/(L-t)³",r.text)
        self.assertEqual(num(after(r,'ORIGINAL X MOMENTS','E(X)')),1/7)
        self.assertEqual(num(after(r,'ORIGINAL X MOMENTS','VAR(X)')),1/49)

    def test_divide_hw5_and_changed_numbers(self):
        for C,D,center,divisor in [(4,8,4,4),(-2,6,3,-2),(5,0,7,F(1,2))]:
            r=run('M2MGF',[m('DIVIDE TRANSFORM'),m('QUADRATIC LOG MGF')]+inp(C,D,center,divisor)+[m('BACK')])
            self.assertIn('e^(-center*t/div)MX(t/div)',r.text)
            self.assertIn('=e^((b+aC)t+(Da²)t²)',r.text)
            if C==4:self.assertIn('MZ(t)=e^((1/2)t²)',r.text)
            self.assertAlmostEqual(num(after(r,'Z=aX+b MOMENTS','E(Z)')),float((C-center)/divisor))
            self.assertAlmostEqual(num(after(r,'Z=aX+b MOMENTS','VAR(Z)')),float(2*D/divisor**2))

    def test_divisor_zero_reprompts_and_negative_exponential_domain(self):
        r=run('M2MGF',[m('DIVIDE TRANSFORM'),m('EXPONENTIAL RATE')]+inp(3,4,0,4,-2)+[m('BACK')])
        self.assertIn('DOMAIN t>⁻6',r.text)
        self.assertAlmostEqual(num(after(r,'Z=aX+b MOMENTS','E(Z)')),11/6)

    def test_finite_pmf_derivatives_and_eval(self):
        r=run('M2MGF',[m('FINITE PMF MGF')]+inp('{⁻2,0,3}','{1,2,3}')+[m('EVAL M(t)'),i(F(1,10)),m('BACK')])
        ex=F(-2,6)+F(9,6);ex2=F(4,6)+F(27,6)
        self.assertEqual(num(after(r,'SUM DERIVATIVES AT 0','E(X)=Σ x_i p_i')),float(ex))
        self.assertEqual(num(after(r,'SUM DERIVATIVES AT 0','VAR=M\'\'(0)-M\'(0)²')),float(ex2-ex**2))
        self.assertIn('ALL REAL t (FINITE SUM)',r.text)
        expected=(math.exp(-.2)+2+3*math.exp(.3))/6
        self.assertTrue(any(abs(num(s['rows'][1])-expected)<1e-5 for s in r.screens if s['event']=='pause' and s['rows'][0].startswith('M(t)=Σ')))

    def test_grid_marginals_from_true_polynomial_coefficients(self):
        cases=[('{1,2}','{1,2,3}','X+Y²',14+3*x,3+2*y**2,37),
               ('{0,1}','{0,2}','1+X+Y',4+2*x,3+2*y,10),
               ('{⁻1,1/2}','{0,3/2}','2+X²+Y',sp.Rational(11,2)+2*x*x,sp.Rational(21,4)+2*y,sp.Rational(27,2))]
        for xs,ys,q,g,h,total in cases:
            r=run('M2DISC',grid(xs,ys,q)+[m('MARG/CONDITIONAL'),m('MARGINAL TABLES'),m('BACK'),m('BACK')])
            shown=[s for s in r.screens if s['event']=='pause' and s['rows'][0].startswith('MARGINAL PMF FORMULA')]
            self.assertEqual(len(shown),2)
            for s,target in zip(shown,[g/total,h/total]):
                formula=''.join(z.strip() for z in s['rows'][2:8])
                self.assertEqual(sp.simplify(P(formula)-target),0,formula)

    def test_marginal_survives_function_overwriting_expression(self):
        r=run('M2DISC',grid('{1,2}','{1,2,3}','X+Y²')+[m('FUNCTION g'),i('X*Y'),m('MARG/CONDITIONAL'),m('MARGINAL TABLES'),m('pX AT x'),i(1),m('BACK'),m('BACK')])
        self.assertIn('14/37+(3/37)x',r.text)
        self.assertIn('+ (2/37)',r.text)
        self.assertIn('+ (5/37)',r.text)
        self.assertIn('+ (10/37)',r.text)
        self.assertIn('17/37',r.text)

    def test_linear_diagonal_cross_and_covariance_terms(self):
        r=run('M2COV',[m('ONE COMBINATION'),m('VAR/COV ONLY')]+inp(3,4,9,2,1,-1,0,3,-2,1,0)+[m('BACK')])
        terms=[num(s['rows'][4]) for s in r.screens if s['event']=='pause' and s['rows'][0].startswith('CROSS TERM')]
        self.assertEqual(terms,[-12,-6,0])
        self.assertEqual(num(after(r,'COMBINATION U','VAR(U)')),56)
        r=run('M2COV',[m('TWO COMBINATIONS'),m('MEAN+VAR/COV')]+inp(2,1,4,2,9,-1,2,1,-1,3,1,-4)+[m('BACK')])
        terms=[num(s['rows'][4]) for s in r.screens if s['event']=='pause' and s['rows'][0].startswith('COV TERM')]
        self.assertEqual(sum(terms),-24)
        self.assertIn('MEAN DERIVATION U',r.text)

class Repairs(unittest.TestCase):
    def test_shifted_constant_conditional_terminates(self):
        for lo,hi in [(7,8),(10,20)]:
            r=run('M2JNT',model('1','RECT',lo,hi,0,1)+[m('FORMULAS'),m('w(y|x)'),m('BACK'),m('BACK')],max_steps=100000)
            self.assertEqual(value(r,'w(y|x) CONDITIONAL','w(y|x)='),'1')

    def test_numeric_match_never_proves_independence(self):
        q='1+100(X-.25)(X-.5)(X-.75)(Y-.25)(Y-.5)(Y-.75)'
        r=run('M2JNT',model(q+'+0𝑒^(X)','RECT',0,1,0,1)+[m('INDEP + CDF'),m('INDEPENDENCE TEST'),m('BACK'),m('BACK')])
        self.assertIn('NUMERIC INCONCLUSIVE',r.text)
        self.assertNotIn('=> INDEPENDENT',r.text)
        r=run('M2JNT',model(q,'RECT',0,1,0,1)+[m('INDEP + CDF'),m('INDEPENDENCE TEST'),m('BACK'),m('BACK')])
        self.assertIn('COEFFICIENT TABLE RANK>1',r.text)
        self.assertNotIn('BUT g(',r.text)

    def test_invalid_cdf_lower_edges_are_rejected(self):
        for expr in ['X*Y+X*(1-X)','X*Y+2X-2Y']:
            r=run('M2CDF',[m('NEW F(X,Y)')]+inp(expr,0,1,0,1)+[m('BACK')])
            self.assertIn('NOT A VALID CDF',r.text)

    def test_mutable_unknown_c_is_rejected(self):
        r=run('M2DISC',grid('{1,2}','{1,2}','C*(X+Y)')+inp('{1,2}','{1,2}','X+Y')+[m('BACK')],init={'C':99})
        self.assertIn('q MAY USE ONLY X AND Y',r.text)
        r=run('M2CONT',[m('1D PDF OR SLICE')]+inp('C*X','X',0,0,1)+[m('BACK')])
        self.assertIn('q MAY USE ONLY X AND A',r.text)

if __name__=='__main__':unittest.main(verbosity=2)
