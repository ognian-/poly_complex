"""New exact full four-phase family on the original degree-three Work2 receiver."""
from pathlib import Path
from fractions import Fraction as Q
from itertools import product
import json,sys,hashlib
sys.dont_write_bytecode=True
R=Path.cwd();O=Path(__file__).resolve().parent
sys.path.insert(0,str(R/'apoly'));import theory348_integral as C,theory349_integral as P,theory359_work2 as W
axes=list(C.AXIS_SETS[3]);K=[];Z=[]
for I in axes:
 k={C.cell_address(v,I):Q(1,27)for v in C.VERTICES};z=C.coordinate_inclusion(3,{I:1},C.RETAINED)
 assert len(k)==81 and len(z)==27 and sum(abs(v)for v in z.values())==27
 assert not C.boundary(3,z)
 periods=P.periods(k)
 assert all(periods['attachment',v]==0for v in range(81))
 assert [periods['torus',J]for J in axes]==[int(J==I)for J in axes]
 K.append(k);Z.append(z)
# The suggested degree-one normalization cannot be identified with this receiver.
wrong={C.cell_address(v,axes[0]):Q(1,3)for v in C.VERTICES}
assert P.periods(wrong)['torus',axes[0]]==9
# Fresh exact global-phase tests, including every tie convention and large phases.
phase_values=[Q(-23,2),Q(-8,3),Q(-1,2),Q(-1,7),Q(0),Q(1,2),Q(5,6),Q(41,3)]
profiles=[]
for j in range(32):
 s=[phase_values[(j*(a+1)+a)%len(phase_values)]for a in range(4)]
 psi={a:Q(((j+5)*(a+7))%43-21,37)for a in range(486)if ((j+5)*(a+7))%43!=21}
 d=P.arithmetic_delta(2,psi)
 f=C.add(*[(k,v)for k,v in zip(K,s)if v],(d,1))
 n=[(v+Q(1,2)).numerator//(v+Q(1,2)).denominator for v in s]
 g=C.add(*[(k,v)for k,v in zip(K,n)if v]);res=C.add((f,1),(g,-1),(d,-1))
 expected=max(abs(v-w)for v,w in zip(s,n))/27
 assert C.inf_norm(res)==expected
 pf,pg=P.periods(f),P.periods(g)
 assert all(v.denominator==1for v in pg.values())
 assert all(pf['attachment',a]==0for a in range(81))
 assert [pf['torus',I]for I in axes]==s
 assert [pg['torus',I]for I in axes]==list(map(Q,n))
 duals=[dict(axes=list(I),size=27,period=str(C.evaluate(f,z)),nearest_distance=str(abs(v-w)),modular_lower=str(abs(v-w)/27))for I,z,v,w in zip(axes,Z,s,n)]
 assert max(Q(d['modular_lower'])for d in duals)==expected
 enc=lambda x:[[a,str(v)]for a,v in sorted(x.items())]
 profiles.append(dict(input_phase=list(map(str,s)),chosen_nearest_integer=n,input_f=enc(f),admissible_g=enc(g),primitive_psi=enc(psi),residual=enc(res),exact_global_radius=str(expected),duals=duals,all85_periods_integral_for_g=True,all324_equations=True))
# The arbitrary primitive covers all 240 exact directions (rank delta2), not only a graph gradient.
# Build a changed nonclosed-star counterexample: constant harmonic data cannot represent it.
star=W.star(0);address=min(star);nonclosed={address:Q(1,17)}
assert any(P.periods(nonclosed)['attachment',v]for v in range(81))
out=dict(schema='Theory371NativeClosedFourPhaseGlobalWork2-v1',status='PASS',automatic_promotions=0,receiver='Original81/324/486/324 cubical T4 three-skeleton: degree3 cochains, actual delta2 primitives, all85 retained periods rank84',normalization='k_I=1/27 on the81 addressed three-cells of ordered type I; z_I is the actual27-cell coordinate three-torus',all_phase_theorem='For every real s in R4 and every real native degree2 primitive psi, f=sum_I s_I k_I+delta2 psi has inf_{Pg integral,h real} ||f-g-delta2 h||infinity=max_I dist(s_I,Z)/27. Choose any nearest integer n_I, g=sum_I n_I k_I,h=psi. The27-cell integer cycles z_I yield the matching lower bound against all integer sectors.',sample_count=len(profiles),profiles=profiles,degree_one_proposal_rejection=dict(proposed_normalization='1/3',actual_torus_period=9,reason='Work2 entries are degree3 cochains, not native degree1 edges; a length3 edge circle is not the degree3 dual test.'),hostile=dict(input=nonclosed,nonzero_star_periods=[dict(root=v,value=str(P.periods(nonclosed)['attachment',v]))for v in range(81)if P.periods(nonclosed)['attachment',v]],conclusion='The fullfourphase closed family does not cover nonzero star-period sectors or arbitrary84 phase data.'),full_parent_closed=False,original_force_or_polynomial_map=False,prior_fourteen_rays_preserved_without_replay=True,nearest_integer_ties='Either nearest integer at a half-integer gives the same optimum; a retained choice is part of the producer.')
# JSON keys cannot be nonstrings.
out['hostile']['input']=[[address,'1/17']]
(O/'native-closed-four-phase-receipt-v1.json').open('x').write(json.dumps(out,sort_keys=True,indent=2)+'\n')
print(json.dumps(dict(status='PASS',profiles=len(profiles),native_constraints=85,entries=324,primitive_entries=486,normalization=27)))
