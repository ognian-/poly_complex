"""Actual e-projector on the simple-boundary Milnor algebra, with volume."""
from pathlib import Path
from itertools import product as iter_product
from collections import Counter
import json
from sage.all import *
H=Path(__file__).resolve().parent
G=[(B,D,Q,Hh) for B,D,Q,Hh in iter_product(range(8),repeat=4) if (2*(Q+Hh)-B-D)%8==0]
assert len(G)==512
def e_fixed(exps,volume=True):
    aa,bb,cc,dd=exps
    if volume:aa+=1;bb+=1;cc+=1;dd+=1
    if (2*aa)%8!=4:return False
    return all((Q*aa+B*bb+D*cc+Hh*dd)%8==0 for B,D,Q,Hh in G)
P=PolynomialRing(QQ,names=('b','c'));b,c=P.gens()
rows=[]
for tt in (QQ(0),QQ(1),QQ(3)/2):
    binary=b**8+c**8+tt*b**4*c**4
    jac=P.ideal(binary.derivative(b),binary.derivative(c))
    assert jac.dimension()==0 and jac.vector_space_dimension()==49
    basis=jac.normal_basis();assert len(basis)==49
    selected=[];wrong=[]
    for aa,dd in iter_product(range(7),repeat=2):
        for mon in basis:
            bb,cc=mon.exponents()[0];exps=tuple(map(int,(aa,bb,cc,dd)))
            if e_fixed(exps):
                shift=(4+sum(q+1 for q in exps))%8
                selected.append(dict(exponents_a_b_c_d=list(exps),
                    monodromy_zeta8_exponent=int(shift),
                    sigma_s_minus=bool((-2*sum(exps))%8==4),
                    sigma_t_minus=bool((2*(bb+cc+2))%8==4)))
            if e_fixed(exps,False):wrong.append(exps)
    assert len(selected)==4
    counts=Counter(x['monodromy_zeta8_exponent'] for x in selected)
    assert counts=={2:2,6:2}
    assert all(x['sigma_s_minus'] and x['sigma_t_minus'] for x in selected)
    assert all((4*x['monodromy_zeta8_exponent'])%8==0 for x in selected)
    assert all((2*x['monodromy_zeta8_exponent'])%8==4 for x in selected)
    rows.append(dict(transverse_t=str(tt),Jacobian_dimension=2401,
        actual_e_rank=4,selected=selected,monodromy_multiplicities=dict(counts),
        wrong_omitted_volume_rank=len(wrong),order2_base_change_insufficient=True,
        order4_base_change_kills_local_e_monodromy=True))
assert rows[0]['wrong_omitted_volume_rank']!=4
hostiles=[]
for tt in (2,-2):
    binary=b**8+c**8+tt*b**4*c**4
    jac=P.ideal(binary.derivative(b),binary.derivative(c))
    assert jac.dimension()==1
    hostiles.append(dict(transverse_t=tt,Jacobian_dimension=1,
        finite_isolated_formula_rejected=True))
out=dict(schema='Theory440SimpleBoundaryESectorMilnor-v1',status='PASS-ADVISORY',
    receiver='u^2-a^8+b^8+c^8+t*b^4*c^4-d^8; t^2 !=4',
    exact_smoothing='epsilon=(s^2-4)/4, u=x1^4+s/2 on x0=1',
    weights=[4,1,1,1,1],weighted_degree=8,
    group_order=512,projector='Original G average followed by rho_q^2 minus projector, including residue differential volume',
    checks=rows,hostile_double_boundaries=hostiles,
    e_rank_per_singularity=4,simple_boundary_points=4,total_local_e_vanishing_rank=16,
    local_e_monodromy_order=4,native_smoothing_ramification_order=4,
    native_branch_local_e_monodromy_trivial=True,
    extension_from_changed_valid_checks='The Jacobian quotient is a graded G-equivariant vector bundle on connected t^2!=4; character ranks are constant. Weighted geometric monodromy commutes with G.',
    global_marked_specialization_computed=False,regular_or_semistable_model_constructed=False,
    cycle_specialization_computed=False,
    successor='Construct a regular/semistable model and compare its specialization map with the retained integral marking; trivial local monodromy does not perform this construction.',
    automatic_promotions=0)
(H/'singular-eigenprobe-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps({k:out[k] for k in ['status','e_rank_per_singularity','total_local_e_vanishing_rank','local_e_monodromy_order','native_branch_local_e_monodromy_trivial']},indent=2))
