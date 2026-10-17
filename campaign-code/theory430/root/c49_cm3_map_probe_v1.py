"""New exact C49 elliptic quotient; explicit receiver/parity qualifications."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).resolve().parent
R=PolynomialRing(QQ,names=('v','w','p'));v,w,p=R.gens();K=R.fraction_field()
A=(v*v+1)*w;den=A-8*v;B=v**4+6*v*v-3
base=w*w-(v*v+1)*(v*v+9)
relation=den*p**3-2*A
J=R.ideal([base,relation]);z=K(B)/den
assert J.reduce((z*z-p**3+1).numerator())==0
assert z(-v,-w,p)==-z and p(-v,-w,p)==p
# Degree via the t-map, not total degree of an arbitrary affine presentation:
# [D7:Q(t)]=24, [E3:Q(t)]=6 for p³=2+1/t and z²=1+1/t.
# Consequently D7 -> E3 has degree4; C49 -> D7 has degree6 ->24.
t=K(den)/(16*v)
assert J.reduce((p**3-(2*t+1)/t).numerator())==0
assert J.reduce((z*z-(t+1)/t).numerator())==0
# Actual marked observer S8's D7 component is phi-invariant (429 operand).
# New elliptic pullback is phi-anti, so its Hodge projection there is zero.
out=dict(schema='Theory430C49CM3EllipticMap-v1',status='EXACT-COMPUTATION-PENDING-INDEPENDENT-REVIEW',source_curve='C49 with w²=(v²+1)(v²+9), h²=(t+1)/v, s³=1/t, p³=(2t+1)/t,16vt=(v²+1)w−8v',target='E3: z²=p³−1',map=dict(x='p',y='(v⁴+6v²−3)/((v²+1)w−8v)'),identity_reduced_to_zero=True,alternate_identity='z²=(t+1)/t',degree_D7_to_E3=4,degree_C49_to_E3=24,degree_argument='[Q(D7):Q(t)]=8*3=24; [Q(E3):Q(t)]=3*2=6; same t=1/(p³−2)',phi_action=dict(source='(v,w,p)->(-v,-w,p)',target='(p,z)->(p,-z)',pullback_H1_eigenvalue=-1),marked_S8_qualification='Theory429 proves its D7 component is phi-invariant; the new elliptic factor is phi-anti. It therefore does not repair that S8 component. The fullC49 Jacobian obtains a genuine CM3 elliptic subvariety.',graph_equations=['X-p','Y*((v²+1)*w−8v)−(v⁴+6v²−3)','Y²−X³+1'],graph_scope='Normalize and projectively close the graph in C49×E3; affine denominators are not deleted fibres.',nonzero_differential='dp/(2z)',polarization_transfer_scale=24,period_source='Same Gamma-normalized E3 curve as actual original CM3 carrier and C15 factor',automatic_promotions=0,root_adjudicated=False)
(D/'c49-cm3-map-probe-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status=out['status'],degree=24,phi=-1)))
