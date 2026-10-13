"""Independent finite reconstruction of root metric, quotient and DPP interfaces."""
from pathlib import Path
from itertools import product,combinations
import json,gzip,hashlib
from sage.all import QQ,ZZ,matrix,vector
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent;P=R/'campaign-code/theory397/root'
def load(p):return json.loads(gzip.decompress(p.read_bytes()) if p.suffix=='.gz' else p.read_bytes())
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def sparse(j):return matrix(QQ,*j['shape'],{(a,b):QQ(v) for a,b,v in j['entries']},sparse=True)
def main():
 used=[];checks=[]
 # Build the adjacent graph from its literal oriented edge list, independent
 # of the saved boundary and projections.
 edges=[(0,1),(1,2),(3,4),(4,5),(0,3),(1,4),(2,5)]
 B=matrix(QQ,6,7)
 for k,(a,b) in enumerate(edges):B[a,k]=-1;B[b,k]=1
 C=matrix(QQ,[(1,0,-1,0,-1,1,0),(0,1,0,-1,0,-1,1)]).transpose();assert B*C==0
 b=B[1:,:];S=b.transpose()*(b*b.transpose()).inverse();H=matrix.identity(QQ,7)-S*b
 j=load(P/'adjacent-hodge-metric-v1.json');used.append(P/'adjacent-hodge-metric-v1.json')
 assert C.transpose()*C==matrix(QQ,j['cycle_gram']) and S==matrix(QQ,j['exact_energy_minimal_charge_section'])
 assert H==matrix(QQ,j['cycle_Hodge_projection']) and list((b*b.transpose()).change_ring(ZZ).smith_form()[0].diagonal())==[1,1,1,1,15]
 for row in j['forest_comparisons']:
  E=matrix(QQ,row['energy_excess']);assert E.is_positive_semidefinite() and E.rank()==2
 checks.append('actual graph Schur minimum, Gram determinant 15, critical group Z/15, two rank-2 PSD forest excesses')
 # Independent dual-metric calculation uses saved equality section as a
 # certificate and reconstructs the original mark Gram from literal columns.
 j=load(P/'work2-translation-metric-v1.json');used.append(P/'work2-translation-metric-v1.json')
 mp=R/'campaign-code/theory393/root/experiments/double-periodic-cup-v1.json';used.append(mp)
 M=matrix(QQ,load(mp)['full_marked_comparison']['columns']);N=M.matrix_from_columns(list(range(80))+list(range(81,85)))
 W=matrix.diagonal(QQ,[(1+QQ(i%3)/5)**2 for i in range(324)]);HC=W.inverse();G=N.transpose()*W*N
 S=matrix(QQ,j['equality_section']);Gi=matrix(QQ,j['period_energy_matrix'])
 assert G==matrix(QQ,j['independent_weighted_chain_Gram']) and G*Gi==1 and N.transpose()*S==1 and HC*S==N*Gi
 assert -2**84*G.det()==QQ(j['marked84simplex_CM_determinant'])
 O=list(product(range(3),repeat=4));oi={x:i for i,x in enumerate(O)};stabilizer=[]
 for h in O:
  perm=[4*oi[tuple((x[k]+h[k])%3 for k in range(4))]+a for x in O for a in range(4)]
  if all(W[i,i]==W[perm[i],perm[i]] for i in range(324)):stabilizer.append(list(h))
 assert stabilizer==j['Work2_translation_stabilizer'] and len(stabilizer)==27
 checks.append('Work2 cochain/dual-chain distinction, weighted 84-period Gram and equality minimum, actual 27 translation stabilizers')
 print('PASS independent graph and Work2 metric certificates',flush=True)
 # Tensor homotopy: verify degree-four boundary identity and obtain E's rank
 # by cyclic trace, independently of a numerical or symbolic rank routine.
 qj=load(P/'quotient-retract-v1.json');op=R/qj['operator_manifest']['path'];used.extend([P/'quotient-retract-v1.json',op]);ops=load(op)
 inc=[sparse(x) for x in ops['inclusions']];ret=[sparse(x) for x in ops['retractions']];hh=[sparse(x) for x in ops['homotopies']];bd=[None]+[sparse(x) for x in ops['quotient_boundaries']];E=sparse(ops['extra_top_projector'])
 assert hh[3]*bd[4]==matrix.identity(QQ,256)-inc[4]*ret[4]
 assert ret[4]*inc[4]==matrix.identity(QQ,81)
 assert E==bd[4]*hh[3] and bd[3]*E==0 and ret[3]*E==0
 assert E.trace()==256-81==175
 assert E*E==E
 assert E+hh[2]*bd[3]+inc[3]*ret[3]==matrix.identity(QQ,1024)
 for k in range(4):
  assert ret[k]*inc[k]==matrix.identity(QQ,inc[k].ncols())
  assert hh[k]*inc[k]==0 and ret[k+1]*hh[k]==0
 checks.append('rational tensor SDR: exact omitted-degree-four projector has trace/rank 175, retains all original coarse summands')
 print('PASS independent quotient E175 and split identities',flush=True)
 # Any-partner obstruction is tested using a NEW primitive crossing edge,
 # then compared with every entry of the published total-boundary vector.
 j=load(P/'dpp-chain-extension-v1.json');used.append(P/'dpp-chain-extension-v1.json')
 d=matrix(QQ,81,324,sparse=True)
 for v,x in enumerate(O):
  for a in range(4):
   target=list(x);target[a]=(target[a]+1)%3;d[oi[tuple(target)],4*v+a]=1;d[v,4*v+a]=-1
 p=matrix(QQ,81,81,lambda a,b:QQ(O[a][1:]==O[b][1:])/3)
 t=p-p.column(0).column()*p.row(0).row()/p[0,0]
 defect=vector(QQ,[1]*81)*t*d
 assert list(map(str,defect))==j['totalboundary_obstruction'] and defect[1]!=0
 assert t*vector(QQ,[1]*81)==vector(QQ,[0 if i in j['lost_orbit'] else 1 for i in range(81)])
 checks.append('conditional DPP fails the image-of-boundary criterion; no linear degree-one partner can repair it')
 out=dict(schema='Theory397IndependentRootLinearReview-v1',status='PASS',inputs=[pin(p) for p in used],checked=checks,
  written_proofs_reviewed=['Augmentation defines a genuine square-zero DGA extension on the split cochain kernel, with its existing differential; this is a declared new cup.', 'The sum of the two positive forms defines the changed Gprime and makes Ip selfadjoint; no identification with the old quotient metric follows.', 'A selfadjoint graph vertex projection has a chain partner exactly when it sends the constant function to a constant.'],
  residuals=['Specific geometric cup/sphere basis comparison on V','Original fine Serre cup does not descend','No smooth U metric or all-mark positive projection follows'],automatic_promotions=0)
 (D/'root-linear-reconstruction-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS independent root linear interfaces',flush=True)
if __name__=='__main__':main()
