#!/usr/bin/env python3
"""Exact source-adapter: Piroddi integral pullback and quotient NS discriminant."""
from itertools import product
import json
import sympy as s
from sympy.matrices.normalforms import hermite_normal_form, smith_normal_form

def module_basis(cols):
    M=s.Matrix.hstack(*cols)
    d=s.ilcm(*[x.q for x in M])
    return hermite_normal_form((M*d).applyfunc(s.Integer))/d

def run(omit_gluing=False):
    e=[s.eye(8)[:,i] for i in range(8)]
    # Kappa basis: four D4 orbit sums; a1+a2; rho; omega1; omega2.
    bar=[*e[:4],2*e[4],4*e[5],4*e[6],4*e[7]]
    be1,be2,be3,be4,ba,br,bw1,bw2=bar
    alpha=br/4+be1+(be2+be4)/2
    chi=br/2
    zeta=be1+(be2+be4+ba+bw1)/2
    eta=be1+(be2+be4+ba+bw2)/2
    # Exceptional summands vanish under the literal pullback.
    y=[(be1+be4+zeta+eta)/2+(ba+chi)/4,
       (ba+zeta+3*eta)/4,
       (be1+be4+alpha+chi+zeta)/2, ba/2]
    generators=bar+[alpha,chi,zeta,eta]+([] if omit_gluing else y)
    expected=module_basis(e+[(e[1]+e[3])/2,(e[4]+e[6]+e[7])/2,
        (e[0]+e[3]+e[5]+e[6]+e[7])/2])
    actual=module_basis(generators)
    equal=actual==expected
    if not omit_gluing: assert equal
    before=module_basis(bar+[alpha,chi,zeta,eta])
    # Piroddi4.3.1 primitive exceptional lattice.
    A3=s.Matrix([[-2,1,0],[1,-2,1],[0,1,-2]])
    R=s.diag(A3,A3,A3,A3,s.Matrix([[-2]]),s.Matrix([[-2]]))
    mu=s.Matrix([s.Rational(j,4) for _ in range(4) for j in (1,2,3)]+[s.Rational(1,2)]*2)
    E=module_basis([s.eye(14)[:,i] for i in range(14)]+[mu])
    EG=E.T*R*E
    assert all(x.q==1 for x in EG) and all(x%2==0 for x in EG.diagonal())
    assert abs(EG.det())==64
    # NS(Q): E6(-1)^2+A2(-1)^2 discriminant, quotient by actual 3-torsion.
    weights=(-4,-4,-2,-2); h=(1,1,1,1)
    q=lambda v: s.Rational(sum(w*x*x for w,x in zip(weights,v)),3)%2
    b=lambda v,w: s.Rational(sum(c*x*y for c,x,y in zip(weights,v,w)),3)%1
    add=lambda v,w:tuple((x+y)%3 for x,y in zip(v,w))
    H=[tuple(k%3 for _ in range(4)) for k in range(3)]
    hp=[v for v in product(range(3),repeat=4) if b(v,h)==0]
    canonical=lambda v:min(add(v,w) for w in H)
    classes=sorted({canonical(v) for v in hp})
    assert len(classes)==9
    zero=(0,0,0,0)
    pair=next((v,w) for v in classes for w in classes if v!=zero and w!=zero
        and q(v)==q(w)==0 and b(v,w)==s.Rational(1,3))
    U=s.Matrix([[0,1],[1,0]]); TQ=s.diag(U,3*U); TS=4*TQ
    def mat(A):return [[str(x) for x in A.row(i)] for i in range(A.rows)]
    return dict(schema='Theory437K3SourceGluingExecution-v1',status='PASS' if equal else 'INCOMPLETE_SOURCE_GENERATORS',
      source='Piroddi2208.01962v1§3.2,eq4.3.1,eq4.3.2,Prop4.4.1,Cor4.4.2',
      pullback_normalization='literal integral graph pullback; exceptional lattice killed',
      pullback_generator_columns=mat(s.Matrix.hstack(*generators)),
      invariant_lattice_basis_columns=mat(expected),actual_image_basis_columns=mat(actual),
      full_image_equals_invariant_lattice=equal,
      image_index_without_y_gluing=int(abs(before.det()/expected.det())),
      image_index_with_selected_generators=int(abs(actual.det()/expected.det())),
      exceptional_primitive_gram=mat(EG),exceptional_root_lattice_determinant=int(abs(R.det())),
      exceptional_saturation_index=int(1/abs(E.det())),exceptional_primitive_determinant=64,
      exceptional_smith=[abs(int(x)) for x in smith_normal_form(EG).diagonal()],
      quotient_discriminant={'base_weights_numerator':weights,'denominator':3,'torsion_isotropic_generator':h,
        'H_perp_size':len(hp),'H_perp_mod_H_size':len(classes),'hyperbolic_pair':pair,
        'pair_quadratic_values':[str(q(v)) for v in pair],'pair_bilinear':str(b(*pair)),
        'claim':'q_NS is the hyperbolic discriminant form of U(3); its negative is isometric.'},
      T_Q_gram=mat(TQ),T_S_gram=mat(TS),T_Q_determinant=int(TQ.det()),T_S_determinant=int(TS.det()),
      T_S_smith=[abs(int(x)) for x in smith_normal_form(TS).diagonal()],
      half_T_S_smith=[abs(int(x)) for x in smith_normal_form((TS/2).applyfunc(s.Integer)).diagonal()],
      authority='Exact finite lattice execution. Actual geometric binding and uniqueness/splitting are written proofs, not established by matrix arithmetic.',
      automatic_promotions=0)

if __name__=='__main__':
 import sys
 print(json.dumps(run('--omit-gluing' in sys.argv),indent=2,sort_keys=True))
