"""Exact controls for finite-time spectral response; analytic proof separate."""
from fractions import Fraction as F
from math import factorial
import json
import sympy as sp
from theory282_spectral import add,mul,mm,scale,reduce_word
from theory257_adjudication import ROOT,install,json_data,file_sha

def words(n):
    layer=[()];out=layer[:]
    for _ in range(n):
        layer=[w+(s,) for w in layer for s in (1,-1,2,-2) if not w or s!=-w[-1]];out+=layer
    return out

def build():
    L=add({():4},{(s,):-1 for s in (1,-1,2,-2)});L2=mul(L,L)
    checked=0;deltas=[]
    for w in words(3):
        for c in (1,2):
            for alpha in (-1,1):
                U={w:alpha};Us={tuple(-a for a in w[::-1]):alpha}
                D=[[L2,scale(mul(L,U),c)],[scale(mul(Us,L),c),add(L2,{():c*c})]]
                D2=mm(D,D);M=(8+c)**2;t=F(1,10*M*M)
                for factor in (F(1,2),F(1)):
                    A=add(D[0][1],scale(D2[0][1],-factor*t))
                    Ah=add(D[0][1],scale(D2[0][1],-factor*t/2))
                    rich=add(scale(Ah,2),scale(A,-1))
                    assert rich==D[0][1]
                    window=words(len(w)+1)
                    best=max(window,key=lambda v:abs(A.get(v,0)))
                    assert best==w
                # Rational upper bounds with a nonzero declared raw error.
                eta=F(1,10**12);dh=t*t*M**3/12+5*eta/t;dr=t*t*M**3/2+5*eta/t
                assert dh<3*F(c,2) and dr<3*F(c,2)
                checked+=1
                if not w and alpha==1:deltas.append({'c':c,'M':M,'t':str(t),'eta':str(eta),'heat_error':str(dh),'resolvent_error':str(dr)})
    x,t=sp.symbols('x t',positive=True)
    assert sp.cancel(2*x/(1+t*x/2)-x/(1+t*x)-x+t*t*x**3/(2*(1+t*x/2)*(1+t*x)))==0
    a=sp.Symbol('a',nonnegative=True);g=3-4*sp.exp(-a/2)+sp.exp(-a)-a
    assert sp.simplify(sp.diff(g,a)+(1-sp.exp(-a/2))**2)==0
    # Exact address erasure control, not finite positive-time blindness.
    p=mul(L,{(1,2,-1,-2):1});q=mul(L,{(2,1,-2,-1):1})
    assert p!=q and sorted(p.values())==sorted(q.values())
    assert len(words(4))==161
    install('theory286-spectral.json',json_data({'schema':'Theory286Spectral-v1',
      'cases':checked,'group_ring_polynomial_checks_per_case':2,'bounds':deltas,
      'symbolic_scalar_identities':2,'address_erasure_hostile':True,
      'ball_radius4_count':161,'analytic_observations_executed':False,
      'exact_positive_time_blindness_claimed':False,'automatic_promotions':0,
      'pins':[{'path':p,'sha256':file_sha(ROOT/p)} for p in
          ('theory286-spectral-design.md','theory286-spectral.md','apoly/theory286_spectral.py')]}))
    print({'exact_cases':checked,'scalar_identities':2})

if __name__=='__main__':build()
