"""Magnus diagonal and Bockstein on the actual31source20attaching words."""
from pathlib import Path
from hashlib import sha256
import json
from sage.all import ZZ, QQ, GF, matrix, vector
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
def enc(A):return [[int(x) for x in row] for row in A.rows()]
def main():
 src='campaign-code/theory397/integral-history/s-integer-original31-relators-v1.json';raw=(R/src).read_bytes();j=json.loads(raw)
 words=[r['amalgam_relator'] for r in j['relators']];n=j['generators']
 Ds=[];Ms=[]
 for word in words:
  a=vector(ZZ,n);m=matrix(ZZ,n,n)
  for letter in word:
   i=abs(letter)-1;sgn=1 if letter>0 else -1
   for k in range(n):m[k,i]+=sgn*a[k]
   if sgn<0:m[i,i]+=1
   a[i]+=sgn
  Ds.append(a);Ms.append(m)
 A=matrix(ZZ,Ds).transpose();assert A==matrix(ZZ,j['augmentation_Fox_matrix'])
 assert A.rank()==22 and len(words)-A.rank()==9
 results=[]
 for prime in [2,3,5,7]:
  F=GF(prime);d=A.change_ring(F);h1=d.transpose().right_kernel_matrix();h2=d.right_kernel_matrix()
  cup=[]
  for x in h1.rows():
   row=[]
   for y in h1.rows():
    c=vector(F,[x*m.change_ring(F)*y for m in Ms]);row.append(h2*c)
   cup.append(row)
  # Evaluation on everyH2cycle identifiesH2cochains moduloim(d^t).
  cp=matrix(F,[list(cup[i][k]) for i in range(h1.nrows()) for k in range(h1.nrows())],ncols=h2.nrows())
  for i in range(h1.nrows()):
   if prime%2:assert cup[i][i]==0
   for k in range(h1.nrows()):assert cup[i][k]==-cup[k][i]
  beta=[]
  for x in h1.rows():
   lift=vector(ZZ,list(map(int,x)));div=A.transpose()*lift
   assert all(v%prime==0 for v in div)
   beta.append(h2*vector(F,[v//prime for v in div]))
  beta=matrix(F,beta,ncols=h2.nrows())
  assert beta.rank()==h1.nrows()
  results.append(dict(prime=prime,H1_dimension=h1.nrows(),H2_dimension=h2.nrows(),H1_basis=enc(h1),H2_cycle_basis=enc(h2),
   ordered_cup_evaluations=enc(cp),cup_image_rank=int(cp.rank()),Bockstein_evaluations=enc(beta),Bockstein_rank=int(beta.rank()),
   cup_plus_Bockstein_rank=int(cp.stack(beta).rank()),graded_anticommutativity=True))
 out=dict(schema='Theory397ActualArithmeticRelatorCups-v1',automatic_promotions=0,
  source=dict(path=src,bytes=len(raw),sha256=sha256(raw).hexdigest()),
  actual_receiver=j['actual_source'],integral_Fox_matrix=enc(A),integral_H1=['Z/5','Z/5','Z/15'],rational_H2_rank=9,
  Magnus_quadratic_matrices=[enc(x) for x in Ms],coefficient_receipts=results,
  derivation='Expand each generator as1+X_i and inverse as1-X_i+X_i² throughdegree2. Pair the coefficientmatrix against actualclosed1cochains and then everycellular2cycle. The polygon diagonal yields thiscup up tocellularcoboundary. Bockstein is d(integrallift)/p modulo p.',
  guards=['Literal31relators of source20 principal5kernel; they do not supply originalrecorder G4/G5attaching maps.','The finite2complex is the graph-of-free-groups model provided by the primary packet. Its groupinterpretation depends on those literalinjectiveedge maps.','No exterior rational replacement of integral torsion or modular Bockstein.','Changed powerword recorder controls remain different receivers.'],native_composition=False,whole_parent_closed=False)
 (D/'original-relator-cups-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
 print('PASS actual31words',[{k:r[k] for k in ['prime','H1_dimension','H2_dimension','cup_image_rank','Bockstein_rank','cup_plus_Bockstein_rank']}for r in results])
if __name__=='__main__':main()
