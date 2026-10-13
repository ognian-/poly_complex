"""Read-only independent reconstruction of selected Theory396 claims."""
from pathlib import Path
from itertools import permutations,product,combinations
from collections import Counter
from fractions import Fraction as F
import sys,json,gzip,hashlib
from sage.all import QQ,ZZ,matrix,vector,PolynomialRing,ComplexBallField,RealBallField
ROOT=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent
def read(p): return json.loads((ROOT/p).read_bytes())
out={"automatic_promotions":0,"reviewer_writes_only":str(D.relative_to(ROOT)),"checks":{}}
# Independent sparse matrix-unit composition, not the primary expectation code.
def A(unit,labels):return {ij:x for ij,x in unit.items() if labels[ij[0]]==labels[ij[1]]}
def B(unit):
 z={}
 for (i,j),x in unit.items():
  if i%3==j%3:
   for q in range(3):
    ij=(3*(i//3)+q,3*(j//3)+q);z[ij]=z.get(ij,F(0))+x/3
 return {ij:x for ij,x in z.items() if x}
counts={};comparisons=0
for d in [1,2,3,6]:
 count=0
 for p in permutations(range(6)):
  labs=[x//(6//d) for x in p];same=len({labs[i]==labs[i+3] for i in range(3)})==1
  actual=all(A(B({(i,j):F(1)}),labs)==B(A({(i,j):F(1)},labs)) for i,j in product(range(6),repeat=2))
  assert same==actual;count+=actual;comparisons+=36
 counts[d]=count
assert counts=={1:720,2:288,3:432,6:720}
assert F(counts[2],720)**2*F(counts[3],720)**2==F(36,625)
labs=[0,1,1,0,2,2];mode={(0,3):F(1)}
for n in range(1,9):
 mode=A(B(A(mode,labs)),labs);assert mode=={(0,3):F(1,3**n)}
out['checks']['AF_order_and_memory']={'counts':counts,'unit_comparisons':comparisons,'hostile_iterations':8,'fraction':'36/625'}
# Finite-group projection reconstruction and the actual retained mark matrix.
sys.path.insert(0,str(ROOT/'apoly'));import theory348_metric as cells
M=matrix(ZZ,read('campaign-code/theory393/root/experiments/double-periodic-cup-v1.json')['full_marked_comparison']['columns'])
orig=list(product(range(3),repeat=4));P=matrix(QQ,81,81,lambda i,j:QQ(sum(a==b for a,b in zip(orig[i],orig[j]))-1)/27);Q=matrix.identity(QQ,81)-matrix(QQ,81,81,lambda i,j:QQ(1)/81)
ret=[]
for Z in [P,Q]:
 assert Z*Z==Z and Z.transpose()==Z
 L=matrix(QQ,324)
 for ax in combinations(range(4),3):
  for i,o in enumerate(orig):
   for j,p in enumerate(orig):L[cells.cells._address(o,ax),cells.cells._address(p,ax)]=Z[i,j]
 ret.append([j for j in range(85)if L*M.column(j)==M.column(j)])
assert ret==[list(range(81,85)),list(range(81))]
code=[orig.index((a,b,(a+b)%3,(a-b)%3))for a,b in product(range(3),repeat=2)]
assert P.matrix_from_rows_and_columns(code,code).det()==QQ(1)/9**9
assert Q.matrix_from_rows_and_columns(range(80),range(80)).det()==QQ(1)/81
f=vector(QQ,[int(o[0]==0)for o in orig]);g=vector(QQ,[int(o[1]==0)for o in orig]);assert (P*vector(QQ,[a*b for a,b in zip(f,g)])-vector(QQ,[a*b for a,b in zip(P*f,P*g)]))[0]==-QQ(4)/9
gram=M.matrix_from_columns(list(range(80))+list(range(81,85)))
assert (gram.transpose()*gram).det()==2**56*3**116
out['checks']['actual_marks_DPP_CM']={'rank':int(M.rank()),'retained':ret,'Gram':'2^56*3^116','DPP_cardinalities':[9,80]}
# Strict convex KKT and all-sector serialized lower-bound checks; no LP rerun.
source=(ROOT/'campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':__file__};exec(source[:source.index('out=[]')],ns)
AA,Ar,rows=[ns[k]for k in ['A','Ar','rows']];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);BB=Ar*matrix.diagonal(w)
r=read('campaign-code/theory396/integral-history/work2-next-wall-v1.json');old=read('campaign-code/theory395/integral-history/work2-new-chamber-v1.json');R=PolynomialRing(QQ,'t');t=R.gen();u=vector(R,[R(x)/w[i]for i,x in enumerate(r['full324'])]);radius=R(r['radius']);endpoints=list(map(QQ,r['global_interval']));act=list(map(tuple,old['active_bounds']));free=[i for i in range(324)if i not in {j for j,s in act}]
for e,lam in zip(endpoints,r['endpoint_multipliers']):
 uu=vector(QQ,[x(e)for x in u]);gg=2*uu+BB.transpose()*vector(QQ,lam)
 assert max(map(abs,uu))<=radius(e)
 assert all(uu[i]==s*radius(e)for i,s in act)
 assert all(gg[i]==0 for i in free) and all(s*gg[i]<=0 for i,s in act)
for z in r['all80_energy_gaps']:
 q=R(z['gap']);assert q==R(z['lower'])-u*u and q[2]<=0 and min(q(e)for e in endpoints)>0
for z in r['all162_exclusions']:
 q=R(z['gap']);assert q.degree()<=1 and min(q(e)for e in endpoints)>0
assert len(r['all80_energy_gaps'])==80 and len(r['all162_exclusions'])==162
assert matrix(QQ,r['phase_polyhedron']['compatibility_matrix']).rank()==0
for name in ['work2-independent-phase-v1.json','work2-postwall-release-v1.json']:
 z=read('campaign-code/theory396/integral-history/'+name);p=z['phase']if 'phase'in z else z['results'][0]
 x=vector(QQ,p['full324_minimizer']);uu=vector(QQ,[x[i]/w[i]for i in range(324)]);rr=QQ(p['radius']);lm=vector(QQ,p.get('multipliers',p.get('equality_multipliers')));gg=2*uu+BB.transpose()*lm;ac=[(i,1 if uu[i]>0 else -1)for i in range(324)if abs(uu[i])==rr];fr=[i for i in range(324)if i not in {a for a,s in ac}]
 assert max(map(abs,uu))<=rr and all(gg[i]==0 for i in fr) and all(s*gg[i]<=0 for i,s in ac)
 if 'phase'in z:assert all(QQ(v)>0 for v in z['all80gaps']+z['all162gaps'])
import theory348_integral as integral
duals=integral.top_dual();labels=integral.top_labels();bounds=[sum(abs(duals[l].get(i,0))for l in labels)/(2*w[i])for i in range(324)]
assert max(bounds)==QQ(35)/3
assert all(integral.evaluate(duals[a],integral.top_basis()[b])==int(a==b)for a,b in product(labels,repeat=2))
out['checks']['Work2']={'interval_KKT':2,'energy_gaps':80,'primary_gaps':162,'compatibility_dimension':84,'new_points_KKT':2,'integral_dual_pairings':84**2,'phase_upper_bound':'35/3','wall_maximality_depth':'exact primary PPL computation inspected; independent upper witness requested'}
# Cyclic normalized bar3 boundary: actual C5 arithmetic, independent of SL2 code.
bd=Counter()
for i in range(1,5):
 for pair,sg in [((i,1),1),(((1+i)%5,1),-1),((1,(i+1)%5),1),((1,i),-1)]:
  if 0 not in pair:bd[pair]+=sg
assert all(x==0 for x in bd.values())
# Full positive-word polygon cup compared with the claimed bilinear formula.
checks=0
for m,n in [(2,2),(2,4),(4,6),(0,2)]:
 for a,b,c,e in product(range(2),repeat=4):
  for word,expected in [([0]*m,(m//2)*a*c),([0,1]*n,(n//2)*(a+b)*(c+e))]:
   xx=[a,b];yy=[c,e];value=sum(xx[word[i]]*yy[word[j]]for i in range(len(word))for j in range(i+1,len(word)))%2
   assert value==expected%2
  checks+=1
out['checks']['bar3_and_polygon']={'normalized_C5_boundary':True,'full_word_cup_pairs':checks}
# New zeta points, with independent direct spectral sum and a separate tail.
sys.path.insert(0,str(ROOT/'campaign-code/theory396/root'));import shifted_af_zeta_v1 as zeta
C=ComplexBallField(384);RB=RealBallField(384);new=[]
for re,im in [(QQ(7)/2,QQ(2)),(QQ(15)/4,QQ(-3)/2)]:
 payload=zeta.request(re,im);receipt=zeta.evaluate(payload);s=C(re,im);N=100;v=314568*(-s*C(4).log()).exp()
 for n in range(N):
  for k,mul in [(26,3),(46,32)]:v+=419004*mul*36**n*(-s*C(QQ(k*6**n-6)/5).log()).exp()
 # Crude Re>=3 bound dominates both changed samples.
 tail=QQ(419004)*(QQ(3)/4**3+QQ(32)/8**3)*QQ(6)**(-N)/(1-QQ(1)/6)
 for part,key in [(v.real(),'real_interval'),(v.imag(),'imag_interval')]:
  lo,hi=map(QQ,receipt[key]);assert part.add_error(RB(tail)).overlaps(RB((lo+hi)/2).add_error(RB((hi-lo)/2)))
 new.append(payload['s'])
out['checks']['zeta']={'changed_direct_spectrum_arguments':new,'levels':100,'tail_majorant_independently_derived':True}
(D/'independent-probe-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n');print('PASS independent AF, actual marks/Gram, Work2 certificates, cyclic bar3/fullword cups, and changed zeta probes')
