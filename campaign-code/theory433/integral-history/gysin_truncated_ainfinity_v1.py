"""The actual integral Gysin A2 map has a sparse all-arity completion with no higher terms."""
from sage.all import *
from pathlib import Path
from itertools import product
import json
D=Path(__file__).resolve().parent;R=D.parents[2];O=R/'campaign-code/theory432/integral-history';src=(O/'gysin_integral_v1.py').read_text();ns={'__file__':str(O/'gysin_integral_v1.py')};exec(src[:src.index('checks=[]')],ns)
base,ms,ff,K,cup,ht,pt,bb,zs=[ns[k]for k in['base','ms','ff','K','cup','ht','pt','bb','zs']]
# Compact seam forms constitute a strict exterior subalgebra, including vanished degree4.
compact=[]
for m,n in product(range(16),repeat=2):
 p=m.bit_count();q=n.bit_count();a=base(p,('t',m));b=base(q,('t',n));assert cup(p,ff(p,a),q,ff(q,b))==ff(p+q,ms(p,a,q,b));compact.append([m,n])
for i in range(1,81):
 beta=-ff(3,base(3,('v',i)));assert ht(3,beta)==0 and pt(3,beta)==beta
checks=[]
for i,j in[(1,1),(17,17),(80,80),(1,17),(17,80)]:
 a=base(2,('e',i));b=base(2,('e',j));value=K(2,a,2,b);expected=ff(3,base(3,('v',i)))if i==j else zero_vector(QQ,324);assert value==expected
 checks.append(dict(i=i,j=j,nonzero=bool(value),sparse_formula_exact=True))
# Products of two corrections vanish for degree reasons, not a numerical cancellation.
assert all(ns['z'](6)==cup(3,-ff(3,base(3,('v',i))),3,-ff(3,base(3,('v',j))))for i,j in[(1,2),(17,80)])
out=dict(schema='Theory433IntegralGysinTruncatedAinfinity-v1',status='PASS',actual_receiver='Separate integral seam/top-dual Gysin-to-original cubical comparison, not the fixed rational Hodge section and not the initialized-history endomorphism.',Taylor_components='F1=the existing integral chain map; F2=the existing K in the stated A2 Hom convention (equivalently its suspended Koszul translation); F_n=0 for n>=3.',sparse_correction='K(e_i,e_j)=delta_ij F(v_i)=-delta_ij Beta_i with Beta0=0; K vanishes on every other homogeneous basis pair.',derivation='The compact seam images form a strict exterior subalgebra. Positive compact classes and residue images have zero exceptional products. Thus the sole positive-degree multiplicativity defect is D(u_i,e_i)=D(e_i,u_i)=F(v_i)=-Beta_i. The actual target contraction has h_t Beta_i=0 and p_t Beta_i=Beta_i. Substitution into K=h_tD+p_tD(h_s tensorid+p_s tensorh_s), with h_s(e_i)=u_i and h_s(omega)=v0, yields the displayed sparse formula. Unit terms vanish strictly.',universal_allarity_proof='The arity2 identity is the admitted universal Hom identity. For arity3, a product of two positive source basis elements never equals an exceptional e_i, so K(mu tensorid) and K(id tensormu) vanish; every target K output has degree3 and its product with a positive F output lies above target degree3, hence vanishes. Unit terms cancel by strict unitality. Therefore R=0 identically on all cochains, including nonclosed ones. At arity4 the only possible term is mu(K tensorK), which has target degree6 and vanishes. At every arity>=5 every term contains a Taylor component alreadyzero. This supplies all A-infinity identities overZ; it is not an inference from finite samples.',compact_basis_products_checked=len(compact),all80_residue_contraction_checks=True,changed_exceptional_checks=checks,guard='No geometric integral E-infinity model, fixed-Hodge section preservation, filtered global logarithmic Cech comparison, positive/probabilistic map, cyclic bimodule refinement or original95 identification follows. The separate allarity initialized-history map still has its own D^n localization and fixed-f1 obstruction.',automatic_promotions=0)
(D/'gysin-truncated-ainfinity-output-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS integral Gysin allarity truncatedF2',flush=True)
