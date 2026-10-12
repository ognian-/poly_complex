"""Finite quotients of actual c0 completion and independent2/5 norm guards.

Finite tests verify algebraic squares. The accompanying proof supplies the
inverse-limit and derived-completeness argument; no limit is inferred from a
bounded list.
"""
import json
from math import gcd
from pathlib import Path


def run():
    rows=[]
    for p in (2,3,5):
        for power in (1,2,4):
            modulus=p**power
            for length in (3,7):
                x=[(p**j+3*j+1)%modulus for j in range(length)]
                R=[a for v in x for a in (v,v)]
                S=[(R[2*j]+R[2*j+1])%modulus for j in range(length)]
                assert S==[2*a%modulus for a in x]
                # The chosen-child section remains integral but not symmetric.
                U=[a for v in x for a in (v,0)]
                assert [(U[2*j]+U[2*j+1])%modulus for j in range(length)]==x
                rows.append(dict(prime=p,power=power,length=length,modulus=modulus,
                                 SR_equals_2I=True,chosen_child_section=True,
                                 symmetric_normalization_exists=gcd(2,modulus)==1,
                                 simultaneous_2_5_normalization_exists=gcd(10,modulus)==1,
                                 degree10_norm_image_size=modulus//gcd(10,modulus)))
    # Coefficient witness belongs to c0 and not to the algebraic direct sum.
    witnesses=[dict(prime=p,coefficient_formula='p^j',finite_nonzero_count_mod_p_power=r,
                    full_product_constant1_not_c0=True) for p in (2,5) for r in (1,3,5)]
    return dict(schema='Theory390CompletedTraceSquare-v1',automatic_promotions=0,
                actual_receiver='Theory180 completion of the countable direct sum: M_p=c0(N,Z_p)',
                maps={'R':'duplicate each coefficient','S':'sum adjacent pairs','U':'place in first child'},
                rows=rows,witnesses=witnesses,
                completed_complex=dict(differential='diag(2,5):M_p^2 -> M_p^2',
                    H1='0',H0_at_2='direct sum over N of F2',H0_at_5='direct sum over N of F5',H0_at_3='0'),
                geometric_comparison=dict(receiver='Z[C2] tensor NS(J(C11/F3)) at each finite coordinate',
                    theta_operand='(e0+e1) tensor theta',
                    actual_NS_identity='N_C5 B=theta from Theory389 actual divisor',
                    invariant_integral_pairing_image='10Z, sharp via augmentation tensor Abel-curve functional',
                    completed_pairing_image='10Z_p for continuous coordinate evaluation functional',
                    original_norm_splitting_claimed=False),
                source_roles=['2609.30851v1 local trace-composition argument: injectivity needs torsion control, splitting needs more.',
                              '2609.35404 local completed group-algebra trace transitions: coefficient and group law are retained.',
                              '2609.34312 normalized finite trace uses a field, not an integral p-adic coefficient ring.'],
                guards=['Finite quotients alone do not prove completeness; see written inverse-limit proof.',
                        'The chosen-child section is not symmetric.',
                        'C2 times actual NS is a declared new product receiver; it is not an original H1/cycle transport map.',
                        'Cyclic2-adic carry and elementary binary XOR group laws are distinct.'])


if __name__=='__main__':
    r=run();p=Path(__file__).with_name('experiments')/'completed-trace-square-v1.json'
    p.write_text(json.dumps(r,sort_keys=True,indent=2)+'\n')
    print(json.dumps(dict(cases=len(r['rows']),automatic_promotions=0)))
