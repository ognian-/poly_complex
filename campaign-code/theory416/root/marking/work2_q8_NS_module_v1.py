"""An explicit original Q8 coefficient module in the NS monodromy kernel.

Geometric origin is still conditional on the separate path certificate.
No face filling, H2 or Work2 total-H6 claim is inferred.
"""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json,gzip
D=Path(__file__).parent
mp=D/'monodromy-group-probe-v1.json';qp='campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz';ep='campaign-code/theory416/integral/q8-pair-edge-disks-v1.json.gz';gp='campaign-code/theory415/root/marking/ns-gluing-probe-v1.json'
mon=json.load(open(mp));q=json.load(gzip.open(qp,'rt'));edge=json.load(gzip.open(ep,'rt'));glue=json.load(open(gp))
A,B=[matrix(ZZ,x) for x in mon['Q8']['E8_generators']];I=identity_matrix(ZZ,8);G=matrix(ZZ,glue['orthogonal_complement_Gram'])
assert A*A==B*B==-I and B.inverse()*A*B==A.inverse()
# Preserve original120-quotient labels and actual pair table; identity is20.
rep={20:I,0:A,5:B,95:-I,15:-A,10:-B,45:A*B,70:-A*B}
labels=sorted(rep);assert labels==sorted({r['left'] for r in q['actual_Q8_pair_words']})
for a in labels:
 assert rep[a]*G*rep[a].T==G
 for b in labels:assert rep[a]*rep[b]==rep[q['quotient_multiplication'][a][b]]
assert len({tuple(M.list()) for M in rep.values()})==8
# The right lattice action becomes a left action through inverse transpose.
L1=A.inverse().T;L2=B.inverse().T
assert L1.T*G*L1==G and L2.T*G*L2==G
words=[[1,1,1,1],[2,2,-1,-1],[-2,1,2,1]]
def fox(word,operators):
 out=[zero_matrix(ZZ,8),zero_matrix(ZZ,8)];P=I
 for a in word:
  j=abs(a)-1;M=operators[j]
  if a>0:out[j]+=P;P=P*M
  else:P=P*M.inverse();out[j]-=P
 assert P==I
 return out[0].augment(out[1])
d1=block_matrix([[fox(w,[L1,L2])] for w in words]);d0=(L1-I).stack(L2-I)
assert d1*d0==0
Z=d1.right_kernel().basis_matrix();C=matrix(ZZ,Z.T.solve_right(d0));assert Z.T*C==d0
diagonal=C.smith_form()[0].diagonal();h1=[int(a) for a in diagonal if abs(a)>1]
assert d0.rank()==8 and Z.nrows()==8 and C.det()!=0
assert all(8%abs(a)==0 for a in diagonal)
fixed_mod2=(matrix(GF(2),L1-I).stack(matrix(GF(2),L2-I))).right_kernel().dimension()
trivial_d1=block_matrix([[fox(w,[I,I])] for w in words]);assert trivial_d1.right_kernel().dimension()==0
# All original N factors map to identity under inflation through the quotient.
pair_factors=[]
for row in q['actual_Q8_pair_words']:
 assert rep[row['left']]*rep[row['right']]==rep[row['product']]
 pair_factors.append(dict(left=row['left'],right=row['right'],product=row['product'],actual_N_word_length=len(row['actual_N_word']),N_image='identity by the original quotient map'))
assert len(pair_factors)==64 and edge['edge_count']==1408
def rows(M):return [[int(a) for a in row] for row in M]
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
o=dict(schema='Theory416OriginalQ8NSCoefficientModule-v1',status='EXACT_COEFFICIENT_REPRESENTATION',automatic_promotions=0,pins=[pin(p) for p in [mp,qp,ep,gp,__file__]],original_identity_label=20,original_i_label=0,original_j_label=5,original_central_minus1_label=95,right_representation={str(k):rows(v) for k,v in rep.items()},all64_original_products=True,original_pair_factor_checks=pair_factors,N22_generators_act_trivially=True,actual_original_edge_certificates_are_inputs=1408,left_action_convention='L(g)=R(g)^(-transpose), on integral column coordinates; preserves original negative E8(-2) Gram.',left_generators=[rows(L1),rows(L2)],presentation_relators=words,H0_integral_rank=0,H1_cocycle_basis=rows(Z),H1_coboundary_coordinate_matrix=rows(C),H1_torsion_invariants=h1,H1_free_rank=0,mod2_fixed_dimension=int(fixed_mod2),trivial_integral_module_H1_rank=0,limits=['Inflation through the original quotient makes all N factor words act trivially; this does not integrate their disk/face data or count1408 new experiments.','The actual Q8 coefficient representation is exact. Its geometric monodromy interpretation still requires the separate path certificates.','No H2 from a presentation2-complex, no originaltotalH6, coefficient-one transgression, geometric cellular/bar comparison or Hodge-filtration map is supplied.','Choosing a Q8 generator embedding is retained data, not a canonical identification.'])
(D/'work2-q8-NS-module-v1.json').write_text(json.dumps(o,indent=2)+'\n')
print(json.dumps(dict(status=o['status'],H1=h1,mod2_fixed=int(fixed_mod2))),flush=True)
