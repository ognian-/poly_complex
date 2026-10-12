from pathlib import Path
import json,gzip,hashlib
from sage.all import matrix,QQ
D=Path(__file__).resolve().parent
p=Path('campaign-code/theory387/root/native-cell-metric-v1.json');raw=p.read_bytes();x=json.loads(raw)
def M(a):return matrix(QQ,a)
d0=M(x['signed_boundary']);g0=M(x['declared_chain_metric'])
ops=x['unit_cancellations'];c1,c2=ops;i1=M(c1['integral_chain_inclusion']);p1=M(c1['integral_chain_projection']);h1=M(c1['integral_chain_homotopy']);i2=M(c2['integral_chain_inclusion']);p2=M(c2['integral_chain_projection']);h2=M(c2['integral_chain_homotopy']);d2=M(c2['boundary'])
i=i1*i2;p=p2*p1;h=h1+i1*h2*p1;one=matrix.identity(QQ,d0.nrows())
assert p*i==matrix.identity(QQ,d2.nrows()) and d0*i==i*d2 and p*d0==d2*p and one-i*p==d0*h+h*d0
s=M(c1['metric_minimizing_section'])*M(c2['metric_minimizing_section']);K=s-i;defect=d0*s-s*d2
assert p*K==0 and p*defect==0 and defect!=0
assert K==d0*h*K+h*K*d2+h*defect
assert s-d0*h*K-h*K*d2-h*defect==i
# The entire affine retained-choice family i+lambda K has chain defect lambda*defect.
# Its Gram is a quadratic matrix polynomial; retain every coefficient.
G=[i.transpose()*g0*i,i.transpose()*g0*K+K.transpose()*g0*i,K.transpose()*g0*K]
assert G[0]+G[1]+G[2]==s.transpose()*g0*s
# Native metric-section projection and chain projection have the same retained quotient,
# but different images; do not apply a common-image conjugacy theorem to them.
chain_ret=i*p;metric_ret=s*p;assert chain_ret**2==chain_ret and metric_ret**2==metric_ret
assert chain_ret*metric_ret==chain_ret and metric_ret*chain_ret==metric_ret
N=metric_ret-chain_ret;assert N*N==0
T=one+N;assert T.inverse()*metric_ret*T==chain_ret
assert d0*T-T*d0!=0
def rows(m):return [list(map(str,r))for r in m]
out=dict(schema='Theory387NativeRetainedChoiceBridge-v1',root_input=dict(path='campaign-code/theory387/root/native-cell-metric-v1.json',sha256=hashlib.sha256(raw).hexdigest()),actual_original_cube_counts=x['cell_counts'],composed_integral_contraction={'i':rows(i),'p':rows(p),'h':rows(h),'d':rows(d2),'all_four_identities':True},metric_choice={'section':rows(s),'K':rows(K),'chain_defect':rows(defect),'defect_rank':defect.rank(),'p_defect_zero':True,'exact_correction_identity':'S - D h K - h K d - h(D S-S d) = i','correction_term':rows(h*defect),'affine_family':'i+lambda K is a chain map iff lambda=0 because defect!=0','gram_polynomial_coefficients':list(map(rows,G))},retained_projection={'chain':rows(chain_ret),'metric':rows(metric_ret),'nilpotent_difference':rows(N),'conjugating_T':rows(T),'chain_commutator':rows(d0*T-T*d0),'common_kernel':True,'same_image':False,'guard':'These native idempotents share a kernel, not an image; conjugacy exists as vector spaces but T is not a chain map. Compare the separate common-image integral example before any connecting/gluing claim.'},history_guard='The exact cube contraction acts on abelian cellular chains. A reduced nonabelian recorder history has no inverse reconstructed from this contraction; retain that independent state.',automatic_promotions=0)
(D/'native-retained-bridge-v1.json.gz').write_bytes(gzip.compress(json.dumps(out).encode(),mtime=0));print('two-step cube contraction and metric correction exact; defectrank',defect.rank())
