"""Independent fresh small-chain reconstruction and guarded v2 probes."""
from pathlib import Path
from hashlib import sha256
import json,sys,subprocess,copy
from sage.all import QQ,matrix
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;F=D/'chain-v2-examples';F.mkdir(exist_ok=True)

def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def inp(degrees,B,G,hi,lo):return dict(schema='IntegralUnitChainMetricInput-v1',degrees=degrees,boundary=B,metric=G,pivot_high=hi,pivot_low=lo)
def diag(xs):return [[x if i==j else 0 for j in range(len(xs))]for i,x in enumerate(xs)]
a=inp([0,0,1,1],[[0,0,1,1],[0,0,0,1],[0,0,0,0],[0,0,0,0]],diag([1,2,3,5]),2,0)
b=copy.deepcopy(a);b['boundary'][0][2]=-1;b['metric']=diag([3,7,2,11])
c=inp([0,1],[[0,1],[0,0]],diag([2,3]),1,0)
h=copy.deepcopy(a);h['boundary'][0][2]=2
cases=[('fresh-nonreducing',a,True),('changed-sign-weight',b,True),('zero-quotient',c,True),('hostile-torsion',h,False)]
rows=[]
for name,z,positive in cases:
 ip=F/(name+'-input.json');ip.write_text(json.dumps(z,sort_keys=True)+'\n')
 cmd=['./campaign-code/theory361/run-python.sh','campaign-code/theory387/root/chain_metric_service_v2.py','--input',str(ip.relative_to(R))]
 p=subprocess.run(cmd,cwd=R,capture_output=True,text=True,timeout=200);op=F/(name+'-output.json');op.write_text(p.stdout);ep=F/(name+'-stderr.txt');ep.write_text(p.stderr);out=json.loads(p.stdout)
 if positive:
  assert p.returncode==0 and out['schema']=='IntegralUnitChainMetricResult-v2'
  n=len(z['degrees']);m=n-2
  def M(x,a,b):return matrix(QQ,a,b,[QQ(v)for row in x for v in row])
  DD=M(z['boundary'],n,n);GG=M(z['metric'],n,n);pp=M(out['integral_projection'],m,n);ii=M(out['integral_inclusion'],n,m);small=M(out['boundary'],m,m);hh=M(out['integral_homotopy'],n,n)
  # Independently solve KKT normal equations for minimal section.
  K=GG.block_matrix([[GG,pp.transpose()],[pp,matrix(QQ,m,m)]]) if False else matrix.block([[GG,pp.transpose()],[pp,matrix(QQ,m,m)]])
  rhs=matrix(QQ,n+m,m);rhs[n:n+m,:]=matrix.identity(QQ,m)
  SS=K.solve_right(rhs)[:n,:];TT=M(out['corrected_chain_section'],n,m)
  assert pp*TT==matrix.identity(QQ,m) and DD*TT==TT*small
  assert pp*SS==matrix.identity(QQ,m)
  penalty=TT.transpose()*GG*TT-SS.transpose()*GG*SS
  assert penalty==M(out['corrected_section_energy_penalty'],m,m)
  assert all(penalty.principal_submatrix(I).det()>=0 for I in ([i]for i in range(m)))
  assert penalty.det()>=0
  defects=DD*SS-SS*small
  assert TT==SS-hh*defects
  W=pp.right_kernel().basis_matrix().transpose();adj=GG.inverse()*DD.transpose()*GG
  reducing=bool(pp*adj*W==0)
  assert out['metric_adjoint_preserves_eliminated_space']==reducing==bool(defects==0)
  assert TT-ii==DD*M(out['corrected_section_homotopy'],n,m)+M(out['corrected_section_homotopy'],n,m)*small
  row=dict(case=name,input=pin(ip),output=pin(op),stderr=pin(ep),returncode=p.returncode,status='PASS',dimension=m,penalty_rank=penalty.rank(),penalty_trace=str(penalty.trace()),reducing=reducing,independent_KKT_reconstruction=True)
 else:
  assert p.returncode==2 and out['status']=='guard-rejected';row=dict(case=name,input=pin(ip),output=pin(op),stderr=pin(ep),returncode=2,status='PASS')
 rows.append(row)
out=dict(schema='Theory387ChainRepairRuntimeReview-v1',status='PASS',rows=rows,implementation=pin(R/'campaign-code/theory387/root/chain_metric_service_v2.py'),derivation=pin(R/'campaign-code/theory387/root/cross-review-derivations-v1.md'),independent_small_examples=True,automatic_promotions=0,retained_guards='Corrected rational chain section need not be integral or minimum-energy among chain sections. Penalty PSD can have kernel. Zero-dimensional quotient is valid. No geometric realization or heat intertwiner.')
(D/'chain-v2-review-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print(json.dumps(out))
