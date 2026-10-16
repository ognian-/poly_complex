"""Independent exact path/profile guards; no homology or source promotion."""
from sage.all import *
import json,pathlib,hashlib
D=pathlib.Path(__file__).resolve().parent
src=D/'ns_sphere_monodromy_v4.py';ns={'__file__':str(src)};exec(compile(src.read_text().split('V=C(base);')[0],str(src),'exec'),ns)
C=ns['C'];R=ns['R'];bs=ns['bs'];base=ns['base'];r=ns['r'];A=QQbar
nan=C(0)/C(0)
assert not ns['nozero'](nan) and not ns['finite'](nan)
try:ns['rootstep'](C(1),C(1),nan,C(1),2);raise AssertionError('acceptedNaN')
except ArithmeticError:pass
try:ns['rad'](C(R(-1,1),R(-1,1)),C(3));raise AssertionError('accepted zero-containing v')
except ArithmeticError:pass
angles=[C(b-base).argument()for b in bs]
assert all(a.upper()<b.lower()for a,b in zip(angles,angles[1:]))
dmin=min(ns['dist2seg'](c,base,b)for b in bs for c in bs if b!=c)
assert dmin>4*r*r and dmin<4*(QQ(1)/64)**2
P=PolynomialRing(QQ,['v','w']);v,w=P.gens();F=(v*v+1)*(v*v+9);Q=v**4+6*v*v-3
assert ((v*v+1)*w)**2-64*v*v-Q**2==(v*v+1)**2*(w*w-F)
data=json.load(open(D/'ns-sphere-monodromy-output-v4.json'))
for b,row in zip(bs,data['branch_records']):
 if b==0:expected=[3]*12
 elif b*b==-1:expected=[2]*18
 elif b*b==-9:expected=[6]*6
 else:assert b**4+6*b*b-3==0;expected=[1]*18+[3]*6
 assert row['cycle_lengths']==expected
ps=[q['permutation']for q in data['branch_records']]
def prod(pp):
 p=list(range(36))
 for row in pp:p=[row[j]for j in p]
 return p
assert prod(ps)==list(range(36))
wrong=[x[:]for x in ps];wrong[4]=list(range(36));assert prod(wrong)!=list(range(36))
out=dict(schema='Theory424C49SphereHostileControls-v1',status='PASS',automatic_promotions=0,strict_branch_order_certified=True,old_radius_one_over64_rejected=True,selected_radius_one_over256_accepted=True,minimum_squared_stem_distance=str(dmin),nonfinite_interval_rejected=True,zero_containing_v_rejected=True,rationalized_radical_identities_exact=True,all_nine_local_ramification_profiles_pass=True,global_product_identity_pass=True,omitted_origin_monodromy_rejected=True,rejected_draft='v2 incorrectly used a nonpositive test that did not reject NaN interval values at v=0; its final product identity assertion failed. No mathematical output/admission was produced. v4 explicitly rejects NaN and infinity endpoints; v3 comparison-based finiteness was rejected by the NaN hostile control and never admitted. v4 rejects nonfinite intervals and validates all profiles.',source=dict(path=str(src.relative_to(D.parents[2])),sha256=hashlib.sha256(src.read_bytes()).hexdigest()))
(D/'ns-sphere-controls-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS')
