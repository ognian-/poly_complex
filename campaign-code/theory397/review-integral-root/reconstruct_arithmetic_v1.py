"""Independent literal-word, Fox, Magnus and Lie-coordinate reconstruction."""
from pathlib import Path
from collections import defaultdict
import json, hashlib
from sage.all import ZZ, QQ, GF, matrix, vector

R=Path(__file__).resolve().parents[3]
D=Path(__file__).parent
I=R/'campaign-code/theory397/integral-history'
P=R/'campaign-code/theory397/root'
def load(p): return json.loads(p.read_bytes())
def pin(p):
 b=p.read_bytes(); return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def red(w):
 z=[]
 for a in w:
  if z and z[-1]==-a:z.pop()
  else:z.append(a)
 return tuple(z)
def matrixword(w,gens):
 a=matrix.identity(QQ,2)
 for x in w:a*=gens[abs(x)-1]**(1 if x>0 else -1)
 return a

def main():
 names=['s-integer-original31-relators-v1.json','s-integer-full-fox-v1.json','s-integer22-matrices-v1.json','s-integer-kernel-module-v1.json']
 wj,fj,mj,kj=[load(I/n) for n in names]
 gens=[matrix(QQ,r['matrix']) for r in mj['coordinates']]
 S=matrix(QQ,[[0,-1],[1,0]]);U=matrix(QQ,[[0,-1],[1,1]])
 for i,w in enumerate(wj['vertex_free_basis_words']):
  g=matrixword(w,[S,U]);assert g==gens[i]
  T=matrix(QQ,[[1,0],[0,2]])
  assert T*g*T.inverse()==gens[i+11]
 words=[row['amalgam_relator'] for row in wj['relators']]
 exponents=[];magnus=[];fox_terms=0
 for k,w in enumerate(words):
  assert matrixword(w,gens)==matrix.identity(QQ,2)
  row=wj['relators'][k];g=matrix(QQ,2,2,row['actual_integer_matrix'])
  assert matrixword(row['edge_free_generator'],[S,U])==g
  assert matrixword(row['left_vertex_word'],gens[:11])==g
  g2=matrixword(row['right_vertex_word'],gens[:11]);assert T*g2*T.inverse()==g
  # Reconstruct each Fox component by formal free-group derivatives.
  der=[defaultdict(int) for _ in range(22)];pref=()
  for letter in w:
   j=abs(letter)-1
   if letter>0:der[j][pref]+=1;pref=red(pref+(letter,))
   else:pref=red(pref+(letter,));der[j][pref]-=1
  fundamental=defaultdict(int)
  for j,terms in enumerate(der):
   for v,c in terms.items():
    if c:
     fundamental[red(v+(j+1,))]+=c;fundamental[v]-=c
  fundamental={v:c for v,c in fundamental.items() if c}
  expected=defaultdict(int);expected[red(w)]+=1;expected[()]-=1
  assert fundamental=={v:c for v,c in expected.items() if c}
  stored={d['generator']-1:{tuple(t['prefix']):t['coefficient'] for t in d['terms']} for d in fj['rows'][k]['derivatives']}
  assert {j:{v:c for v,c in d.items() if c} for j,d in enumerate(der) if any(d.values())}==stored
  fox_terms+=sum(len(d) for d in stored.values())
  exp=vector(ZZ,[sum(d.values()) for d in der]);exponents.append(exp)
  # Independent degree-two expansion as a sum over ordered letter PAIRS,
  # plus the second-order inverse contribution at each negative letter.
  M=matrix(ZZ,22,22)
  for t,a in enumerate(w):
   ia=abs(a)-1;sa=1 if a>0 else -1
   if a<0:M[ia,ia]+=1
   for b in w[t+1:]:M[ia,abs(b)-1]+=sa*(1 if b>0 else -1)
  magnus.append(M)
 A=matrix(ZZ,exponents).transpose()
 assert A==matrix(ZZ,wj['augmentation_Fox_matrix'])
 smith=A.smith_form()[0];torsion=[abs(int(x)) for x in smith.diagonal() if abs(x)>1]
 assert A.rank()==22 and torsion==[5,5,15]
 assert matrix(ZZ,kj['relation_matrix']).smith_form()[0].diagonal()==smith.diagonal()
 cupj=load(P/'original-relator-cups-v1.json')
 assert all(m==matrix(ZZ,n) for m,n in zip(magnus,cupj['Magnus_quadratic_matrices']))
 results=[]
 for prime in (2,3,5,7):
  F=GF(prime);d=A.change_ring(F);h1=d.left_kernel_matrix();h2=d.right_kernel_matrix()
  cups=matrix(F,[list(h2*vector(F,[x*M.change_ring(F)*y for M in magnus])) for x in h1.rows() for y in h1.rows()],ncols=h2.nrows())
  betas=[]
  for x in h1.rows():
   v=vector(ZZ,[int(t) for t in x])*A
   assert all(t%prime==0 for t in v)
   betas.append(h2*vector(F,[t//prime for t in v]))
  beta=matrix(F,betas,ncols=h2.nrows())
  expected=next(q for q in cupj['coefficient_receipts'] if q['prime']==prime)
  actual=[h1.nrows(),h2.nrows(),cups.rank(),beta.rank(),cups.stack(beta).rank()]
  assert actual==[expected[k] for k in ('H1_dimension','H2_dimension','cup_image_rank','Bockstein_rank','cup_plus_Bockstein_rank')]
  results.append(dict(prime=prime,dimensions_and_ranks=list(map(int,actual))))
 F=GF(5);coords=[]
 for g,row in zip(gens,mj['coordinates']):
  z=((g-matrix.identity(QQ,2))/5).change_ring(F)
  assert z.trace()==0 and list(map(int,[z[0,0],z[0,1],z[1,0]]))==row['sl2_mod5_coordinate']
  coords.append([z[0,0],z[0,1],z[1,0]])
 X=matrix(F,coords).transpose();assert X.rank()==3 and X*A==0
 h2=A.change_ring(F).right_kernel_matrix()
 C=matrix(F,[h2*vector(F,[X.row(i)*M.change_ring(F)*X.row(j) for M in magnus]) for i,j in ((0,1),(0,2),(1,2))])
 beta=[]
 for x in X.rows():
  v=vector(ZZ,[int(t) for t in x])*A
  beta.append(h2*vector(F,[t//5 for t in v]))
 beta=matrix(F,beta)
 coefficients=matrix(F,[[0,0,-1],[-2,0,0],[0,2,0]])
 assert coefficients*C==beta and C.rank()==3
 # Distinctive hostile: changing a generator's orientation requires changing
 # BOTH the literal coordinate and the word; the fixed coordinates alone fail.
 hostile=matrix(X);hostile[:,0]*=-1
 assert hostile*A!=0
 out=dict(schema='Theory397IndependentArithmeticReview-v1',status='PASS',inputs=[pin(I/n) for n in names]+[pin(P/'original-relator-cups-v1.json'),pin(P/'sl2-bockstein-v1.json')],
  independent_matrix_words=31,independent_free_basis_matrices=22,full_Fox_term_checks=fox_terms,integral_H1=torsion,rational_H2=9,
  coefficient_results=results,exact_Lie_Bockstein_identities=True,orientation_hostile_rejected=True,
  interpretation='Bass–Serre graph of injective free groups gives an actual two-dimensional K(N,1). The independent graph and word reconstruction checks its literal inclusions. The three beta equations identify the dual sl2 bracket on the cup subspace; they do not identify the entire cohomology algebra with a Chevalley–Eilenberg complex.',
  residuals=['Actual quotient action on the 22/31 cellular model','Nine additional H2 directions','Original recorder G4/G5 and building comparisons'],automatic_promotions=0)
 (D/'arithmetic-reconstruction-v1.json').write_text(json.dumps(out,indent=2)+'\n')
 print('PASS arithmetic:',torsion,results,'Fox terms',fox_terms,flush=True)
if __name__=='__main__':main()
