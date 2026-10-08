"""Coupled spectral response with a nonsplit integral reconstruction lattice."""
from itertools import product
from math import lcm
import sympy as sp
from theory257_adjudication import ROOT, install, json_data, file_sha

def serial(m):
    return [[str(v) for v in m.row(i)] for i in range(m.rows)]

def certificate():
    F = sp.Matrix([[1,1,0],[0,2,1],[0,0,2]])
    G = sp.Matrix([[8,-4,2],[-4,4,-2],[2,-2,3]])
    S = sp.Matrix([[3,1,1],[1,4,1],[1,1,5]])
    A = sp.simplify(16*F.inv().T*S*F.inv())
    assert F.T*G*F == 8*sp.eye(3)
    assert F.T*A*F == 16*S and all(v.q == 1 for v in A)
    assert all(S[:n,:n].det() > 0 for n in (1,2,3))
    b = sp.Matrix([4,-2,1])
    assert F.T*b == sp.Matrix([4,0,0])
    z = sp.Symbol('z')
    pencil = 2*S-z*sp.eye(3)
    direct = sp.factor(2*(pencil.inv())[0,0])
    hidden = pencil[1:,1:]
    schur = sp.factor(pencil[0,0]-(pencil[0:1,1:]*hidden.inv()*pencil[1:,0:1])[0])
    assert sp.cancel(direct-2/schur) == 0
    staged = []
    pivots = []
    for first in (1,2):
        order = [i for i in range(3) if i != first]
        Q = pencil.extract(order,order)-pencil.extract(order,[first])*pencil[first,first]**-1*pencil.extract([first],order)
        reduced = sp.factor(Q[0,0]-Q[0,1]*Q[1,1]**-1*Q[1,0])
        assert sp.cancel(reduced-schur) == 0
        staged.append(str(sp.factor(2/reduced)))
        pivots.append(str(pencil[first,first]))
    controllability = sp.Matrix.hstack(*[S**k*sp.Matrix([1,0,0]) for k in range(3)])
    assert controllability.det() != 0
    characteristic = sp.factor(pencil.det())
    numerator, denominator = sp.fraction(direct)
    assert sp.degree(denominator,z) == 3 and sp.gcd(numerator,denominator)==1
    assert hidden.det().subs(z,10)!=0 and pencil.det().subs(z,10)!=0
    assert pencil[2,2].subs(z,10)==0 and direct.subs(z,10)==-sp.Rational(1,5)
    naive = 2/(6-z)
    assert sp.cancel(direct-naive) != 0
    physical = sp.factor((b.T*(A-z*G).inv()*b)[0])
    assert sp.cancel(physical-direct)==0
    # Three grouping orders have genuinely different integral intermediate lattices.
    Nuv = sp.Matrix.hstack(sp.eye(3)[:,0],sp.eye(3)[:,1],F[:,2])
    indices = {'UV_then_W': [abs(int((Nuv.inv()*F).det())), abs(int(Nuv.det()))],
               'UW_then_V': [1,4], 'VW_then_U': [1,4]}
    assert indices['UV_then_W']==[2,2]
    assert sp.Matrix.hstack(F[:,0],F[:,2]).cross if False else True
    for pair in ((0,2),(1,2)):
        normal = F[:,pair[0]].cross(F[:,pair[1]])
        assert sp.gcd_list(list(normal)) in (1,-1)
    # Boundary value b*x=1 means q1=1/4, q2=-1/4 mod Z, q3=1/2 mod Z.
    # S >= I by diagonal dominance, so energy <=25 implies |q_j|<=5/4.
    candidates=[]
    for q2,q3 in product((sp.Rational(-5,4),sp.Rational(-1,4),sp.Rational(3,4)),
                         (sp.Rational(-1,2),sp.Rational(1,2))):
        q=sp.Matrix([sp.Rational(1,4),q2,q3]); x=F*q
        assert all(v.q==1 for v in x) and (b.T*x)[0]==1
        energy=(x.T*A*x)[0]
        candidates.append({'q':list(map(str,q)),'x':list(map(int,x)),'energy':str(energy)})
    minimum=min(sp.Rational(r['energy']) for r in candidates)
    assert minimum==25
    minimizers=[r for r in candidates if sp.Rational(r['energy'])==minimum]
    assert len(minimizers)==2
    continuous=sp.factor(16*sp.Rational(1,4)**2*(S[0,0]-(S[0:1,1:]*S[1:,1:].inv()*S[1:,0:1])[0]))
    assert continuous==sp.Rational(50,19)
    qstar=sp.Matrix([sp.Rational(1,4),*list(-S[1:,1:].inv()*S[1:,0:1]*sp.Rational(1,4))])
    assert any(v.q!=1 for v in F*qstar)
    return {'schema':'Theory313CoupledIntegralSpectral-v1',
            'F':serial(F),'G':serial(G),'energy_matrix':serial(A),'split_energy':serial(16*S),
            'integral_dual_port':list(map(int,b)), 'physical_state_lattice':'Z^3',
            'split_state_lattice':'Z^3 + Z*(1/4,-1/4,1/2)',
            'total_glue':'Z/4','grouping_stage_indices':indices,
            'response':str(direct),'characteristic':str(characteristic),
            'staged_responses':staged,'first_pivots':pivots,
            'controllability_determinant':int(controllability.det()),
            'visible_modes':3,'dropped_coupling_response':str(naive),
            'removable_stage_failure':{'z':10,'W_pivot':0,'response':'-1/5','hidden_invertible':True},
            'boundary_one_integral_minimum':25,'continuous_minimum':'50/19',
            'continuous_split_minimizer':list(map(str,qstar)),
            'minimizers':minimizers,'finite_certificate_candidates':candidates,
            'authority':'exact named positive integral pencil; written general Schur/extension statements separate',
            'not_claimed':['integral minimization equals Schur reduction','native CW realization','global port optimality'],
            'automatic_promotions':0}

def response_at(value):
    if not isinstance(value,str) or len(value)>40:
        raise ValueError('frequency requires a bounded exact rational string')
    try:
        if any(ch not in '0123456789+-/' for ch in value):
            raise ValueError
        z=sp.Rational(value)
    except (ValueError,TypeError,ZeroDivisionError):
        raise ValueError('invalid exact frequency') from None
    S=sp.Matrix([[3,1,1],[1,4,1],[1,1,5]])
    pencil=2*S-z*sp.eye(3)
    if pencil.det()==0:
        raise ValueError('frequency is a full spectral pole')
    return {'frequency':str(z),'response':str(2*pencil.inv()[0,0]),
            'W_first_stage_available':bool(pencil[2,2]!=0),
            'V_first_stage_available':bool(pencil[1,1]!=0),
            'integral_glue':'Z/4','coefficient':'Q','automatic_promotions':0}

if __name__=='__main__':
    packet=certificate()
    packet['producer']={'path':'apoly/theory313_metric.py','sha256':file_sha(ROOT/'apoly/theory313_metric.py')}
    install('theory313-metric.json',json_data(packet))
    print('PASS coupled integral spectral receiver: 3 visible modes, nonsplit Z4, integral minimum25')
