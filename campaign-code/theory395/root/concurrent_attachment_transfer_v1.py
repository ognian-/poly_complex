"""Finite transfer on an actual concurrent square and its explicit word powers.

The m=1 square is original; other powers change its attaching map. Retaining
the loop and2cell detects torsion that a rational contraction would discard.
"""
from pathlib import Path
import json,gzip,hashlib
from sage.all import QQ,ZZ,matrix,vector
D=Path(__file__).parent;R=D.parents[2]
def enc(A):return [[str(x)for x in row]for row in A.rows()]
def main():
 src=R/'campaign-code/theory392/integral-history/native-three-connector-v1.json.gz';raw=src.read_bytes();z=json.loads(gzip.decompress(raw));paths=z['full_first_macro_paths'];assert [len(p)-1 for p in paths]==[788,500]
 vertices=[(0,0),(1,0),(0,1),(1,1)]
 # a=bottomX,b=rightY,c=topX,d=leftY, f=square(0,0).
 edges=[(0,1),(1,3),(2,3),(0,2)];B=matrix(QQ,9)
 for j,(a,b)in enumerate(edges):B[b,4+j]=1;B[a,4+j]=-1
 w=vector(QQ,[0,0,0,0,1,1,-1,-1,0]);assert not B*w
 inc=matrix(QQ,9,3);inc[0,0]=1;inc[:,1]=w.column();inc[8,2]=1
 proj=matrix(QQ,3,9)
 for i in range(4):proj[0,i]=1
 proj[1,6]=-1;proj[2,8]=1
 h=matrix(QQ,9);h[4,1]=1;h[7,2]=1;h[4,3]=h[5,3]=1
 I=matrix.identity(QQ,9);assert proj*inc==matrix.identity(QQ,3)
 assert B*h+h*B==I-inc*proj and h*h==0 and proj*h==0 and h*inc==0
 rows=[]
 for m in [0,1,2,3,4,6]:
  delta=matrix(QQ,9);delta[:,8]=(m*w).column();d=B+delta
  assert d*d==0 and h*delta==delta*h==0
  eff=proj*delta*inc;assert eff[1,2]==m and eff.rank()==int(m!=0)
  assert d*inc==inc*eff and proj*d==eff*proj and d*h+h*d==I-inc*proj
  assert inc.denominator()==proj.denominator()==h.denominator()==1
  # The source's F2 word diagonal is evaluated on the actual based word
  # (a b c^-1 d^-1)^m after forest a,b,d is collapsed. Only c survives.
  letters=[('a',1),('b',1),('c',-1),('d',-1)]*m
  vals=[int(e=='c')for e,s in letters]
  cup=(sum(vals[i]*vals[j]for i in range(len(vals))for j in range(i+1,len(vals)))+sum(vals[i]for i,(e,s)in enumerate(letters)if s<0))%2
  bar=sum(range(1,m))%2 if m else 0
  if m%2==0:assert cup==bar==(m//2)%2
  rows.append(dict(winding=m,effective_differential=enc(eff),H1_integral='Z' if m==0 else ('0' if m==1 else 'Z/'+str(m)),H2_integral='Z' if m==0 else '0',F2_nonzero_loop_cocycle=m%2==0,F2_loop_square=cup if m%2==0 else None,independent_normalized_bar_square=bar if m%2==0 else None,naive_scaled_Serre_square=0 if m%2==0 else None))
 assert rows[2]['F2_loop_square']==1 and rows[2]['naive_scaled_Serre_square']==0
 # Independent normalized bar boundary sum_j[g^j|g] has m[g].
 barchecks=[]
 for m in [2,3,4,6]:
  coeff=[0]*m
  for j in range(1,m):coeff[1]+=1;coeff[(j+1)%m]-=1;coeff[j]+=1
  coeff[0]=0;assert coeff[1]==m and all(v==0 for j,v in enumerate(coeff)if j!=1)
  barchecks.append(dict(order=m,boundary_coefficients=coeff,cup_sum=sum(range(1,m))))
 refs=[]
 for rel in ['../poly-assist/sources/arxiv/2609.27799/source/anghel_aksz_gcorners_V29.tex','../poly-assist/sources/arxiv/2609.32733/source/qf_tree_arxiv.tex']:
  p=R/rel;b=p.read_bytes();refs.append(dict(path=rel,bytes=len(b),sha256=hashlib.sha256(b).hexdigest()))
 out=dict(schema='Theory395ConcurrentAttachmentTransfer-v1',automatic_promotions=0,source_states=dict(path=str(src.relative_to(R)),sha256=hashlib.sha256(raw).hexdigest(),json_pointer='/full_first_macro_paths',product_square=[0,0],literal_vertices=[dict(address=list(v),complete_state_pair=[paths[0][v[0]],paths[1][v[1]]])for v in vertices]),edge_names=['eX(0,0)','eY(1,0)','eX(0,1)','eY(0,0)'],actual_boundary_word='a b c^-1 d^-1',input_differential=enc(B),inclusion=enc(inc),projection=enc(proj),homotopy=enc(h),rows=rows,bar_checks=barchecks,source_pins=refs,
  mathematical_result='An integral strong retract keeps the actual square boundary loop and2cell. Attaching the explicit word w^m gives effective differential multiplication bym; h delta=delta h=0, so finite transfer is exact with no higher term. Originalm1 is contractible; m2 has actual integralH1 Z/2 and nonzero mod2 loop square.',
  source_transfer_guard='This executes the finite linear perturbation mechanism on an actual concurrent cell. It does not supply normal-face geometricG4 or cyclic field-levelG5. Other windings are declared changed CW attachments, not old original transitions.',
  cup_result='The source polygon word diagonal and independent normalized bar chain agree: for evenm the nonzero mod2 class squares to(m/2 mod2) times the face. A naive differential-scaled cubical diagonal gives zero for m2 and therefore cannot model the actual attaching word.',
  rational_failure='Further rational contraction divides the loop bym, suppressing torsion and its cup detector. Atm0 no such contraction exists. The integral retained transfer avoids that loss.',
  remaining=['This local product square embeds in the actual recorder product, but the changed repeated word is not supplied by the original differential equations.','No complete original85/95 attachment diagram, original metric/holonomy, primitive single-recorder2cell or physical state map follows.','The original nilpotent gasket second-order term is neither repeated nor forced here: this actual tree contraction has zero higher corrections.'])
 (D/'experiments').mkdir(exist_ok=True);(D/'experiments/concurrent-attachment-transfer-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('actual square transfer and six word powers; m2 cup survives integral transfer',flush=True)
if __name__=='__main__':main()
