"""Actual arithmetic Q8-preimage H2 via its central sign and original words."""
from sage.all import *
from pathlib import Path
from hashlib import sha256
import json,gzip

P=Path(__file__).parent
mp='campaign-code/theory416/root/marking/work2-q8-NS-module-v1.json'
qp='campaign-code/theory402/integral-history/arithmetic-full-coherence-v1.json.gz'
ap='campaign-code/theory400/integral-history/outer-fox-and-relation-disks-v1.json.gz'
rp='campaign-code/theory397/integral-history/s-integer-original31-relators-v1.json'
m=json.loads(Path(mp).read_text());q=json.load(gzip.open(qp,'rt'))
outer=json.load(gzip.open(ap,'rt'));rel=json.loads(Path(rp).read_text())
labels=sorted(map(int,m['right_representation']))
e=m['original_identity_label'];z=m['original_central_minus1_label']
assert matrix(QQ,2,2,q['actual_section_lifts'][e])==identity_matrix(QQ,2)
assert matrix(QQ,2,2,q['actual_section_lifts'][z])==-identity_matrix(QQ,2)
actZ={a:matrix(ZZ,m['right_representation'][str(a)]).inverse().transpose()for a in labels}
assert actZ[z]==-identity_matrix(ZZ,8)
F=GF(2);act={a:matrix(F,v)for a,v in actZ.items()}
assert act[z]==identity_matrix(F,8)
# H=G_Q8/<actual central -I2>.  Six noncentral section generators suffice;
# both the identity and the actual central generator have zero cocycle value.
sec=[a for a in labels if a not in (e,z)]
keys=[('n',i)for i in range(22)]+[('s',a)for a in sec]
idx={key:8*i for i,key in enumerate(keys)};ncols=8*len(keys)
rows=[];kinds=[]
def blank():return zero_matrix(F,8,ncols)
def add_word(A,word,scale=1):
    for j in word:
        for k in range(8):A[k,idx[('n',abs(j)-1)]+k]+=F(scale*(1 if j>0 else -1))
def add_section(A,label,coef):
    if label in (e,z):return
    A.set_block(0,idx[('s',label)],A.matrix_from_columns(range(idx[('s',label)],idx[('s',label)]+8))+coef)
def emit(A,kind):rows.extend(A.rows());kinds.extend([kind]*8)

for j,row in enumerate(rel['relators']):
    A=blank();add_word(A,row['amalgam_relator']);emit(A,'N-relation')
for a in labels:
    images=outer['outer_actions'][a]['outer22words']
    for j,word in enumerate(images):
        A=blank();A.set_block(0,idx[('n',j)],act[a]);add_word(A,word,-1)
        emit(A,'actual-conjugation')
for row in q['actual_Q8_pair_words']:
    a,b,c=row['left'],row['right'],row['product']
    A=blank();add_section(A,a,identity_matrix(F,8));add_section(A,b,act[a]);add_section(A,c,-identity_matrix(F,8));add_word(A,row['actual_N_word'],-1)
    emit(A,'actual-factor-set')
d1=matrix(F,rows)
d0=zero_matrix(F,ncols,8)
for a in sec:d0.set_block(idx[('s',a)],0,act[a]-identity_matrix(F,8))
assert d1*d0==0
rank1=d1.rank();rank0=d0.rank();Z=d1.right_kernel().basis_matrix()
h1dim=ncols-rank1-rank0
assert h1dim>=4
invariants=matrix(F,[list(v)for a in sec for v in (act[a]-identity_matrix(F,8)).rows()]).right_kernel().dimension()
assert invariants==4
# Retain exact quotient representatives with a complementary linear basis.
B=d0.transpose().row_space();span=B;representatives=[]
for v in Z.rows():
    if v not in span:
        representatives.append(list(map(int,v)))
        span=span+span.ambient_vector_space().subspace([v])
assert len(representatives)==h1dim

def pin(p):
    b=Path(p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
out=dict(schema='Theory418ActualQ8PreimageH2-v1',status='EXACT_PRESENTATION_COHOMOLOGY_WITH_CENTRAL_LHS_PROOF',automatic_promotions=0,
    inputs=[pin(p)for p in [mp,qp,ap,rp]],
    receiver='G_Q8: actual inverseimage of retained originalQ8 inside SL2(Z[1/2]); retained E8(-2) coefficient module M inflated from Q8',
    central_subgroup='actual{-I2,I2}, with -I2 acting by -I8 on torsionfree M',
    intermediate_quotient='H=G_Q8/<-I2>, module M/2M',
    actual_presentation=dict(N_generators=22,N_relators=31,noncentral_section_generators=6,conjugation_words=176,factor_words=64),
    cocycle_variable_keys=[list(k)for k in keys],d1_shape=list(d1.dimensions()),d1_rank=rank1,d0_rank=rank0,
    H1_H_Mmod2_dimension=h1dim,H2_G_M_invariants=[2]*h1dim,H1_G_M_invariants=[2]*invariants,
    cocycle_representatives=representatives,
    central_LHS_proof='H^q(C2,M)=M/2M for oddq and0 for evenq includingq0, since the generator acts as-1 and M is torsionfree. In totaldegree2 the central-extension LHS spectral sequence has only E2^(1,1)=H1(H,M/2M), with no incoming or outgoing differential. It therefore equals H2(G_Q8,M). In degree1 it gives H0(H,M/2M), matching the prior(Z/2)^4.',
    presentation_proof='Use the complete original31-relator presentation for N, the actual conjugation words for all8sectionlabels and all64factorwords. This is the standard crossed-product presentation for the actual extension, not a strict quotient action. Add the actual central-generator relation. Crossed homomorphisms into M/2M then satisfy exactly the stored linear equations.',
    residuals=['Chosen coefficient representation has not been extended to the full120 quotient.',
               'This H2 computation is not the coefficient-one periodic higher-transgression detector or originaltotalH6.',
               'Original cellular/bar cup and geometric deRham/markedHodge comparison still require explicit maps.'],
    proof_authority='exact finite linear algebra plus written spectral-sequence argument; independent review required, not Lean')
(P/'q8-preimage-h2-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(dict(status='PASS',H1_dimension=invariants,H2_dimension=h1dim,d1_shape=list(d1.dimensions()),rank=rank1),default=int))
