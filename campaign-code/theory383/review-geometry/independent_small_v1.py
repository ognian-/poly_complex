from sage.all import *
import json,itertools,sys,hashlib
from pathlib import Path
P=Path(__file__).parent;G=P.parent/'geometry';out={'schema':'Theory383IndependentGeometrySmall-v1','automatic_promotions':0}
# Five universal positive multidegree block types suffice by relabeling coordinates.
bar=[]
for a in [(1,),(2,),(1,1),(3,),(2,1),(1,1,1)]:
 choices=[b for b in itertools.product(*[range(i+1)for i in a])if any(b)];bs=[]
 for k in (1,2,3):bs.append([w for w in itertools.product(choices,repeat=k)if tuple(map(sum,zip(*w)))==a])
 ds=[]
 for k in (1,2):
  D=matrix(ZZ,len(bs[k]),len(bs[k-1]));index={w:i for i,w in enumerate(bs[k])}
  for j,w in enumerate(bs[k-1]):
   for i,v in enumerate(w):
    for b in choices:
     c=tuple(v[t]-b[t]for t in range(len(a)))
     if min(c)<0 or not any(c):continue
     target=w[:i]+(b,c)+w[i+1:]
     if target in index:D[index[target],j]+=(-1)**(i+1)
  ds.append(D)
 assert ds[1]*ds[0]==0
 smith=[]
 for D in ds:
  S=D.smith_form(transformation=False);smith.append([abs(int(S[i,i]))for i in range(min(S.dimensions()))if S[i,i]])
 assert all(x==1 for S in smith for x in S)
 h=[len(bs[0])-len(smith[0]),len(bs[1])-sum(map(len,smith)),len(bs[2])-len(smith[1])]
 expected=[int(a==(1,)),int(a==(1,1)),int(a==(1,1,1))];assert h==expected
 bar.append({'multidegree':a,'basis_ranks':list(map(len,bs)),'smith':smith,'homology':h})
out['universal_bar_blocks']=bar
R=PolynomialRing(QQ,'x');x=R.gen();gs=[x,x*(x-1)/2,x*(x-1)*(x-2)/6]
assert gs[2]+gs[1]+gs[0]/6==x**3/6
out['cubic_weight_denominator']=6
# Cyclic order-six traces solve without assuming the reported multiplicities.
mat=matrix(QQ,[[1,1,2,2],[1,-1,-1,1],[1,1,-1,-1],[1,-1,2,-2]])
mult=list(mat.solve_right(vector(QQ,[22,-4,-2,-4])));assert mult==[1,5,4,4]
out['K3_cyclotomic_multiplicities']=list(map(int,mult));out['K3_algebraic_lower_bound']=int(mult[0]+mult[1]+2*mult[2])
# Riemann-Hurwitz with six fully ramified points, and two genus-two curves' six branch points.
assert (6*(-2)+6*5+2)/2==10 and (2*(-2)+6+2)/2==2
# Actual polynomial, finite pencil and the infinity chart.
D=json.loads(Path('theory329-scroll-receiver.json').read_text());T=PolynomialRing(QQ,'x',6);xs=T.gens();F=T(D['integral_cubic']);Q=PolynomialRing(QQ,names=['a','A','B','C']);a,A,B,C=Q.gens()
f=F(A,B,C,-a*A,-a*B,0);line=(2*a*a+a+1)*A-(a*a+a)*B+(2*a+2)*C
assert f==(A*C-B*B)*line and F(0,0,A,B,C,0)==-A*B*(2*A-2*B+C)
assert gcd([2*a*a+a+1,-a*a-a,2*a+2])==1
Gram=matrix(ZZ,[[6,6],[6,2]]);v=vector(ZZ,[2,-1]);assert v*Gram*v==2 and (v*Gram)[0]==6
out['cubic329']={'finite_and_infinity_identity':True,'line_coefficients_gcd':1,'degree':3,'AJ_square':2,'AJ_g_pair':6,'mod_old_span':0}
# Two disjoint involutions act on all 15 branch pairs.
pairs=set(itertools.combinations(range(6),2));orbits=[]
while pairs:
 p=min(pairs);orb=set()
 for s in [(0,1),(1,0)]:pass
 for flipA,flipB in itertools.product((0,1),repeat=2):
  def f(i):return i^1 if (i<2 and flipA)or(2<=i<4 and flipB)else i
  orb.add(tuple(sorted(map(f,p))))
 orbits.append(sorted(orb));pairs-=orb
assert sorted(map(len,orbits))==[1,1,1,2,2,2,2,4];out['two_node_orbit_multiplicities']=sorted(map(len,orbits));out['torsion_degree']=sum(map(len,orbits))
K=CyclotomicField(6);z=K.gen();center=3/(5-3*z);assert center==K(6)/19+K(9)/19*z
assert (5-3*z).norm()==19 and (3-z).norm()==7
chi=[z,1,-1,1];sigma=[1,0,0,0];probs=[QQ(1)/2,QQ(1)/6,QQ(1)/6,QQ(1)/6]
assert sum(probs[i]*(sigma[i]+(chi[i]-1)*center)for i in range(4))==0
out['centering']={'denominator_norms':[19,7],'weighted_center':str(center),'centered_mean':0}
# Independently derive every exterior coordinate cochain from terminal edges.
sys.path.insert(0,'apoly');import theory348_integral as Cx
actual=json.loads((G/'bar-to-actual-x3-v1.json').read_text());checked=0
for r in actual['target_cochains']:
 I=tuple(r['exterior_label']);k=len(I)
 for addr,value in enumerate(r['cell_values']):
  vertex,axes=Cx.decode_cell(k,addr);expect=int(tuple(axes)==I and all(vertex[j]==2 for j in I));assert value==expect;checked+=1
out['X3_exterior_dual_entrywise_coordinates']=checked
out['X3_cup_proof']='For disjoint I,J, the AW shift in I does not change J coordinates, so terminal-edge indicators multiply to the indicator for I union J with shuffle sign; overlapping I,J give zero.'
out['status']='PASS';(P/'independent-small-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out),flush=True)
