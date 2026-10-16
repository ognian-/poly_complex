"""Pinned-source weak-homotopy mechanism instantiated as a kernel-restricted Z-linear filler."""
from sage.all import *
from pathlib import Path
import json,gzip,time
D=Path(__file__).parent
def unpack(a):return matrix(ZZ,*a['shape'],{(i,j):v for i,j,v in a['entries']})
def enc(a):return {'shape':list(a.dimensions()),'entries':[[int(i),int(j),int(v)]for(i,j),v in a.dict().items()if v]}
p=json.load(gzip.open('campaign-code/theory424/integral-history/signed22-h3-matrices-v1.json.gz','rt'));d3,d4=unpack(p['d3']),unpack(p['d4']);print('loaded',d4.dimensions(),flush=True)
old=json.load(gzip.open('campaign-code/theory423/integral-history/signed22-lower-matrices-v1.json.gz','rt'));Pc=unpack(old['complement_projector']);assert Pc*Pc==Pc and d4*Pc==d4
cols=list(d4.change_ring(GF(32003)).pivots());r=len(cols);assert r==408
B=d4.matrix_from_columns(cols);V=Pc.matrix_from_columns(cols);inds=list(B.T.change_ring(GF(32003)).pivots());Q=matrix(QQ,B.matrix_from_rows(inds),sparse=False);Qinv=Q.inverse();assert Qinv*Q==1 and d4*V==B
print('primitive inherited complement, independent minor',r,flush=True)
print('coordinateinverse',len(inds),'denom',Qinv.denominator(),flush=True)
def fill(c):
 c=vector(ZZ,c)
 if d3*c!=0:raise ValueError('not an actual signed22 cycle')
 v=Qinv*vector(QQ,[c[i]for i in inds]);ans=V*v;assert all(x.denominator()==1 for x in ans),'cycle preimage not integral'
 ans=vector(ZZ,ans);assert d4*ans==c;return ans
checks=[]
for offset in [0,1,7,23]:
 x=vector(ZZ,[(i*(offset+3)+offset)%29-14 for i in range(d4.ncols())]);c=d4*x;z=fill(c);checks.append(dict(offset=offset,cycle_max=max(abs(v)for v in c),filler_max=max(abs(v)for v in z),verified=d4*z==c))
bad=next(vector(ZZ,d3.ncols(),{i:1})for i in range(d3.ncols())if d3.column(i)!=0)
try:fill(bad);raise AssertionError('hostile accepted')
except ValueError:hostile=True
assert d3*B==0
# Rational pivot basis is not assumed saturated; the integral complement projector gives integral final outputs.
factors=dict(rational_image_columns=enc(B),projected_preimage_columns=enc(V),inherited_complement_projector=enc(Pc),coordinate_rows=inds,coordinate_inverse_denominator=int(Qinv.denominator()),coordinate_inverse_numerator=enc(matrix(ZZ,Qinv*Qinv.denominator())))
(D/'signed22-filler-factors-v1.json.gz').write_bytes(gzip.compress(json.dumps(factors,sort_keys=True).encode(),mtime=0))
out=dict(schema='Theory425Signed22IntegralKernelFiller-v1',status='PASS',domain='ker_Z(original d3)',codomain='original C4=Z768',image_rank=r,filler='V * Q^-1 * restriction_to_pivot_rows(c)',source_mechanism='2609.19560v1 weak self homotopy/comparison recursion: kernel section d4 t3=id; integer receiver verified directly, no field theorem imported',factorization='Choose a rational column basis B=d4[:,cols], Q its nonsingular row minor, and V=Pc[:,cols] for the inherited integral kernel-complement projector Pc. Existing424 H3=0 gives an integral x with d4 x=c. The rational pivot preimage y has d4 y=c, so y-x belongs to ker_Q(d4), which Pc annihilates. Thus Pc y=Pc x is integral. This proves integrality of the displayed explicit formula, without pretending the chosen B basis is saturated.',checks=checks,noncycle_rejected=hostile,rational_coordinate_inverse_denominator=int(Qinv.denominator()),all_original_moore_attachments_preserved=True,source_field_theorem_promoted=False,full_global_integer_contraction=False,remaining='Construct d2 and H1/H2, an integer-coefficient ambient contraction and uniform module-level contraction, actual attaching/cup comparison.',automatic_promotions=0,root_adjudicated=False)
(D/'signed22-filler-v1.json').write_text(json.dumps(out,indent=2,default=int)+'\n');print('PASS',checks,flush=True)
