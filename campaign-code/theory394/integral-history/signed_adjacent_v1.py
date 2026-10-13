from pathlib import Path
from itertools import product,combinations
from collections import Counter
import sys,json,hashlib
from sage.all import matrix,vector,ZZ
D=Path(__file__).parent;sys.path.insert(0,'apoly');import theory348_integral as C
save=lambda n,o:(D/(n+'.json')).write_text(json.dumps(dict(o,automatic_promotions=0),sort_keys=True,indent=2,default=int)+'\n')
def bd(k,chi):
 d=matrix.zero(ZZ,81*len(list(combinations(range(4),k-1))),81*len(list(combinations(range(4),k))))
 for j in range(d.ncols()):
  v,I=C.decode_cell(k,j)
  for r,a in enumerate(I):
   J=I[:r]+I[r+1:];v1=list(v);v1[a]=(v1[a]+1)%3;d[C.cell_address(tuple(v1),J),j]+=(-1)**r*(chi[a]if v[a]==2 else 1);d[C.cell_address(v,J),j]-=(-1)**r
 return d
def power(m,k,chi):
 n=81*len(list(combinations(range(4),k)));F=matrix.zero(ZZ,n)
 for j in range(n):
  v,I=C.decode_cell(k,j)
  for off in product(range(m),repeat=k):
   q=[m*a for a in v]
   for a,b in zip(I,off):q[a]+=b
   sg=1
   for a in range(4):sg*=chi[a]**(q[a]//3)
   F[C.cell_address(tuple(a%3 for a in q),I),j]+=sg
 return F
chi=(-1,1,1,1);trivial=(1,1,1,1);cache={}
for m,ch in [(2,chi),(3,chi),(6,chi),(9,chi),(2,trivial),(3,trivial)]:
 Fs=[power(m,k,ch)for k in range(4)];src=tuple(a**m for a in ch)
 for k in range(1,4):assert bd(k,ch)*Fs[k]==Fs[k-1]*bd(k,src)
 cache[m,ch]=Fs
checks=[]
for m,n in [(3,3),(2,3),(3,2)]:
 ch2=tuple(c**m for c in chi)
 for k in range(4):assert cache[m,chi][k]*cache[n,ch2][k]==cache[m*n,chi][k]
 checks.append(dict(first=n,second=m,target_character=chi,intermediate_character=ch2,source_character=tuple(c**(m*n)for c in chi),degrees=[0,1,2,3]))
# A genuine 0cup1 hostile to strict Alexander-Whitney naturality, using a coordinate edge.
# target cochains a=indicator(vertex1), b=indicator(edge0) on the period3circle.
a=[0,1,0];b=[1,0,0]
def pull0(m,a):return [a[(m*j)%3]for j in range(3)]
def pull1(m,b):return [sum(b[(m*j+q)%3]for q in range(m))for j in range(3)]
lhs=pull1(2,[a[i]*b[i]for i in range(3)]);rhs=[x*y for x,y in zip(pull0(2,a),pull1(2,b))]
# Find a nonzero witness by exact finite enumeration if the initial pair misses.
for av in product(range(2),repeat=3):
 for bv in product(range(2),repeat=3):
  l=pull1(2,[av[i]*bv[i]for i in range(3)]);rr=[x*y for x,y in zip(pull0(2,av),pull1(2,bv))]
  if l!=rr:a,b,lhs,rhs=av,bv,l,rr;break
 else:continue
 break
assert lhs!=rhs
save('character-power-composition-v1',dict(schema='Theory394CharacterPowerComposition-v1',tests=[16,46],formula='P_m^chi(v,I)=sum_off (product_a chi_a^floor((m v_a+off_a)/3)) [((m v+off)mod3),I]; domain local systemchi^m, targetchi.',compositions=checks,integral_chain_squares=18,coefficient_products='For rankone local systems Lchi tensorLpsi=L(chipsi); pullback sends both tochi^m,psi^m and theirproduct to(chipsi)^m, literally equal. Cup cohomology naturality requires this tensor pairing. ThecellularAlexanderWhitneycochaincup is notstrict underpower map.',cup_hostile=dict(a=a,b=b,power=2,pull_of_cup=lhs,cup_of_pulls=rhs),even_power_guard='m2 has trivialsource fornegativechi; imposing samechi gives a boundary failure. Reduction mod2 removes signs but doesnotrepair integralprimtiveobserver.',next='Construct the addressed cup homotopy for P2/P3 and compare with rootF2; no allhigher multiplicativecoherence follows.'))
# Actual next graded syzygy lattice, without replaying degree7.
s=Path('campaign-code/theory389/integral-history/integral_higher_v1.py').read_text();ns={};exec(s[s.index('def mons('):s.index('As={}')],dict(ns,Counter=Counter)) if False else None
ns={'Counter':Counter};exec(s[s.index('def mons('):s.index('As={}')],ns);mons,pmul,mul,rels=[ns[k]for k in['mons','pmul','mul','rels']]
def kernel(d):
 mm=mons(d);bs=mons(d-2);cols=[mul({m:1},r)for r in rels for m in bs];A=matrix(ZZ,[[p.get(m,0)for p in cols]for m in mm]);return A,A.right_kernel_matrix().row_module().basis_matrix()
A4,K4=kernel(4);A5,K5=kernel(5);linear=[];maps=[]
for unit in mons(1):
 J=matrix.zero(ZZ,K5.nrows(),K4.nrows())
 for j,row in enumerate(K4.rows()):
  v=vector(ZZ,5*len(mons(3)))
  for ri in range(5):
   for h,m in enumerate(mons(2)):
    e,sg=pmul(unit,m);v[ri*len(mons(3))+mons(3).index(e)]+=sg*row[ri*len(mons(2))+h]
  assert A5*v==0;J[:,j]=vector(ZZ,K5.row_module().coordinate_vector(v));linear.append(v)
 maps.append(J)
T5=matrix.block([maps]);S,U,V=T5.smith_form();old=json.load(open('campaign-code/theory393/integral-history/nonnull-schreyer-source-v1.json'));c=vector(ZZ,old['integral_source_cycle']);images=[M*c for M in maps];ranks=T5.rank();tors=[abs(int(a))for a in S.diagonal()if abs(a)>1]
# Each transported c is literally a column combination of degree4 products; quotient kills it.
for j,image in enumerate(images):v=vector(ZZ,3*K4.nrows());v[j*K4.nrows():(j+1)*K4.nrows()]=c;assert T5*v==image
Tor={str(p):{'tensor_free_plus_p_torsion':K5.nrows()-ranks+sum(a%p==0 for a in tors),'Tor1_dimension':sum(a%p==0 for a in tors)}for p in[2,3,5]}
save('adjacent-degree5-syzygy-v1',dict(schema='Theory394AdjacentDegree5Syzygy-v1',tests=[5],A5=list(map(list,A5.rows())),K5=list(map(list,K5.rows())),multiplication_maps=[list(map(list,M.rows()))for M in maps],T5=list(map(list,T5.rows())),smith_diagonal=list(map(int,S.diagonal())),quotient_free=K5.nrows()-ranks,quotient_torsion=tors,transported_old_primitive_images=list(map(list,images)),UCT=Tor,result='Thedegree4primitivecycle multipliedbyx,y,z lies in actualoldsyzygyimage atdegree5, so its new-degree5quotient imageiszero. A nonzero degree4observer cannotbeextended as a degree-preserving nonzero multiplicationmodulemap toatrivialdegree3target withtheseproducts nonzero. Derived chain map in degree3remains valid.',geometry_guard='Anygeometricattachmentkillingtheprimitive imagez wouldforceobserverp(z)=0contraryto1; adjacentmoduledata alone suppliesno such originalattachingmap.',next='Retain actualgraded source targetmodules; construct higherdegree targetcells and their multiplicationactions or explicitly factor through the quotient annihilator.'))
print('signedcomposition and adjacentdegree5',K5.nrows(),ranks,tors)
