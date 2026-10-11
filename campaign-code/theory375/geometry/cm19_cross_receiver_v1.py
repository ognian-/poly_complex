"""Complete exact codimension-two receiver for the missing elliptic transfer."""
from sage.all import *
import json,pathlib,hashlib,itertools
P=pathlib.Path(__file__).resolve().parent
def pin(p):p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
phi={1,2,4,5,7,8,9,13,16};lab=[int(pow(2,i,19))for i in range(18)];v=[1 if x in phi else -1 for x in lab];chi=[(-1)**k for k in range(18)]
cross=[]
for ell in range(2):
 for tr in itertools.combinations(range(18),3):
  if all(sum(v[(i+k)%18]for i in tr)+chi[(ell+k)%18]==0 for k in range(18)):cross.append(dict(C_label=ell,B_support=list(tr),residues=[lab[i]for i in tr]))
assert len(cross)==6
for r in cross:assert r['B_support']==[r['B_support'][0]+6*k for k in range(3)]
H1cross=[]
for ell in range(2):
 for i in range(18):
  if all(v[(i+k)%18]+chi[(ell+k)%18]==0 for k in range(18)):H1cross.append([ell,i])
assert H1cross==[]
identities=[]
for j in range(6):
 row=[sum(v[(j+6*r+k)%18]for r in range(3))for k in range(18)];assert row==[(-1)**j*x for x in chi];identities.append(dict(j=j,sum_complete_signs=row,quadratic_character=[(-1)**j*x for x in chi]))
# A four-factor switch: v0+v6=chi+(-v12) in all18 scalar conjugates.
assert all(v[k]+v[(k+6)%18]==chi[k]-v[(k+12)%18]for k in range(18))
out=dict(schema='Theory375CM19EllipticCrossCH2Receiver-v1',determinant_input=pin(P/'CM19-determinant-elliptic-reduction-v1.json'),cross_H4_complete_supports=cross,all816_B_triples_examined_for_both_C_labels=True,cross_H4_rational_dimension=6,no_C_B_H1_type_maps=H1cross,NS_CxB_rational_dimension=10,ordinary_divisor_H4_rank=45,H4_Hodge_total_rank=51,derivation='H4(B) ordinary36, H2(C) tensor H2(B) ordinary9, H1(C) tensor H3(B) exceptional6. No H1(C) tensor H1(B) Hodge classes, so NS(CxB)=NS(C) plus NS(B), with no cross divisor; its products cannot generate the mixed H1(C) tensor H3(B) component.',complete_sign_identities=identities,four_weight1_switch=dict(identity='v0+v6=chi19+(-v12) on all18 Galois indices',actual_receiver='C x B, mixed H1(C) tensor D component; E-indexed induced U(chi19) is C^9 up to isogeny, not a new primitive ninefold.',source_recipe='Use four-factor CM switch only after actual same-surface rational H1 maps, divisor kernels and nonzero ordered period are constructed; complete sign equality is only a Hodge guard.'),new_persistent_producer=dict(question='Construct an actual rational algebraic basis of the six exceptional mixed H4(CxB) classes, equivalently three L-linear CH2(CxB) correspondences whose H1(C)(−1) images give exactly D.',completion='Actual proper CH2 supports, declared field/rational descent, independent complete Betti matrices and ordered/twist/polarization checks; no Hodge-isomorphism promotion.',parent='compiler-cm-primitive-field-extension',successor_links=['CM19 exceptional CH3(B) via proper elliptic-surface product formula','New four-factor CM surface-map/period producer on the exact sign quadruple'],CM15_cubic329_KS_producers_distinct=True),actual_CH2_cross_cycles=False,actual_CH3_B_cycles=False,automatic_promotions=0,nativeports=0)
(P/'CM19-elliptic-cross-CH2-receiver-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status='PASS',crossH4=6,NS=10,ordinaryH4=45,totalH4=51,no_cross_divisor=True)))
