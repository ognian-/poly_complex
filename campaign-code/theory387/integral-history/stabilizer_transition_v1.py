from pathlib import Path
from fractions import Fraction as Q
from itertools import product
from math import floor,ceil
import json,gzip,sys
from sage.all import matrix,QQ,vector
sys.path.insert(0,'apoly');import theory348_integral as C
D=Path(__file__).resolve().parent
s=Path('campaign-code/theory386/integral-history/larger_stabilizer_v1.py').read_text();ns={'__file__':__file__};exec(s[:s.index('fixed={')],ns)
f0,h,tau,rho,reflection,enc=[ns[k]for k in('f0','h','tau','rho','reflection','enc')];rows=[]
for q in(Q(49,100),Q(1,2),Q(51,100)):
 f=C.add((f0,1),(h,q));allcoords=set(range(486));choices={a:list(range(ceil(f.get(a,0)-Q(1,2)),floor(f.get(a,0)+Q(1,2))+1))for a in allcoords};assert all(choices.values());var=sorted(a for a,c in choices.items()if len(c)>1);fixed={a:c[0]for a,c in choices.items()if len(c)==1 and c[0]};rhs=C.add((C.delta(2,f),1),(C.delta(2,fixed),-1));M=matrix(QQ,324,len(var),{(i,j):c for j,a in enumerate(var)for i,c in C.delta(2,{a:1}).items()});aug=M.augment(vector(QQ,[rhs.get(i,0)for i in range(324)]));rr=aug.echelon_form();piv=list(M.pivots());free=[i for i in range(len(var))if i not in piv];assert len(free)<=16
 js=[]
 for vals in product(*(choices[var[j]]for j in free)):
  x={j:QQ(v)for j,v in zip(free,vals)}
  for r,j in reversed(list(enumerate(piv))):x[j]=rr[r,len(var)]-sum(rr[r,k]*x[k]for k in range(j+1,len(var)))
  if all(x[j]in choices[var[j]]for j in piv):
   J=C.add((fixed,1),({var[j]:int(v)for j,v in x.items()if v},1));assert not C.delta(2,J);js.append(J)
 invariant=[J for J in js if tau(2,J)==J and rho(2,J)==J and reflection(2,J)==J]
 image23=sorted(set(C.evaluate(J,C.coordinate_inclusion(2,{(2,3):1}))for J in invariant));periods23=sorted(set(C.evaluate(J,C.coordinate_inclusion(2,{(2,3):1}))for J in js));rows.append({'q':str(q),'variable_coordinates':len(var),'free_binary_coordinates':len(free),'full_minimizer_count':len(js),'invariant_minimizer_count':len(invariant),'all_minimizers':[enc(J)for J in js],'invariant_minimizers':[enc(J)for J in invariant],'full_integral_axis23_period_image':list(map(int,periods23)),'invariant_integral_axis23_period_image':list(map(int,image23)),'radius':'1/2','invariant_radius':'1/2','loss':1});print(q,len(var),len(free),len(js),len(invariant),periods23,image23,flush=True)
assert [r['full_minimizer_count']for r in rows]==[4,2048,4]and[r['invariant_minimizer_count']for r in rows]==[2,4,2]
(D/'stabilizer-transition-v1.json.gz').write_bytes(gzip.compress(json.dumps({'schema':'Theory387StabilizerPeriodTransition-v1','group':'C3^2 axes2,3 times reflectionaxes0,1','rows':rows,'tie_fibre_factorization':'At q=1/2 nine binary values on the (v2,v3) grid are independent closed axis23 cochains, constant in(v0,v1); multiply the retained four minimizers. Translation invariance forces all nine bits equal, giving2 options and four invariant total.','invariant_image_obstruction':'Full axis23 integral period image is0..9, invariant image is9Z intersect[0,9]={0,9}; fractional midpoint9/2 has no exact invariant integral period match. Radius1/2 persists; no canonical selector follows.','new_map_comparison':'The translation averaging projection on nine coefficients has image constant vectors and coefficient1/9. An integral common-image retraction exists by choosing one coordinate, but is not equivariant: invariant functional has total9a. Compare actual module retraction obstructionC5 in the separate derived diagram and root metric minimizer chain defect; no identification of coefficient lattices.','automatic_promotions':0}).encode(),mtime=0))
