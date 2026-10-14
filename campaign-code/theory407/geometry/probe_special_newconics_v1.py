from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;K0=CyclotomicField(12);zz=K0.gen();ii=zz**3;T=PolynomialRing(K0,'b');b=T.gen();K=K0.extension(b**3-2*ii,'b');bb=K.gen();zz=K(zz);ii=K(ii)
R=PolynomialRing(K,names=('r','s','u'));r,s,u=R.gens();lines=[];conics=[]
for family in ['A','B','C']:
 for j in range(6):
  a=zz**(2*j+(family=='B'))
  for ep in [1,-1]:lines.append({'family':family,'index':j,'sign':ep,'linear':u-a*s if family=='A' else u-a*r if family=='B' else r-a*s,'cubic':ep*r**3 if family=='A' else ep*ii*s**3 if family=='B' else ep*u**3})
for distinguished in range(3):
 rest=[j for j in range(3)if j!=distinguished];vs=[r,s,u];eps=[1,-1,1]
 for bs in [1,-1]:
  for cs in [1,-1]:
   for j in range(3):
    bc=K(bs)*(ii if eps[rest[0]]==-1 else 1);cc=K(cs)*(ii if eps[rest[1]]==-1 else 1)
    val=2*bc*cc/eps[distinguished]
    aa=next(a for a in [bb,-bb,bb*ii,-bb*ii]if a**3==val)*zz**(4*j)
    conics.append({'distinguished':distinguished,'rest':rest,'a':aa,'b':bc,'c':cc,'quadric':vs[distinguished]**2-aa*vs[rest[0]]*vs[rest[1]],'cubic':bc*vs[rest[0]]**3+cc*vs[rest[1]]**3})
# Line restriction scheme in its actual P1. Homogeneous gcd degree counts multiplicity including infinity.
Q=PolynomialRing(K,names=('x','y'));x,y=Q.gens()
def lc(l,c):
 coeff=vector(K,[l['linear'].monomial_coefficient(v)for v in [r,s,u]]);basis=matrix(K,1,3,list(coeff)).right_kernel().basis();v=[basis[0][i]*x+basis[1][i]*y for i in range(3)]
 a=Q(c['quadric'](*v));d=Q((c['cubic']-l['cubic'])(*v));assert a!=0 or d!=0
 return int(a.gcd(d).total_degree())
def cc(i,j):
 if i==j:return -2
 a,b=conics[i],conics[j];vs=[Q(0)]*3
 vs[a['distinguished']]=x*y;vs[a['rest'][0]]=x*x;vs[a['rest'][1]]=y*y/a['a']
 aa=Q(b['quadric'](*vs));dd=Q((b['cubic']-a['cubic'])(*vs));assert aa!=0 or dd!=0
 return int(aa.gcd(dd).total_degree())
old=json.load(open('campaign-code/theory406/geometry/special-lines-output-v1.json'));G=matrix(ZZ,old['Gram36']);H=matrix(ZZ,36,36,lambda i,j:lc(lines[i],conics[j]));C=matrix(ZZ,36,36,cc);full=block_matrix([[G,H],[H.transpose(),C]]);sel=[]
for j in range(72):
 trial=sel+[j]
 if full.matrix_from_rows_and_columns(trial,trial).det()!=0:sel=trial
assert full.rank()==len(sel)
# Explicit actual saturated smooth conics: nonsingular quadric in P2 with v=B; no extra irrelevant component.
for c in conics:assert (c['cubic']**2-r**6+s**6-u**6).reduce([c['quadric']])==0 and c['a']!=0
out={'schema':'Theory407SpecialSmoothConics-v1','receiver':'same a=1/3 K3 in406 normalized v²=r6−s6+u6 coordinates','field':'Q(zeta12,b), b³=2i; original inverse scaling remains the406 algebraic transform','new_conics':[{'ideal':[str(c['quadric']),'v−('+str(c['cubic'])+')'],'a':str(c['a']),'b':str(c['b']),'c':str(c['c'])}for c in conics],'new_conic_count':36,'containment_exact':True,'smooth_prime_saturated':'Each quadric u²−a rs has nonzero determinant since a!=0; quotient by v−B is its smooth irreducible conic coordinate ring.','Gram72':[[int(a)for a in row]for row in full],'line_conic_intersections':[[int(a)for a in row]for row in H],'rank36':int(G.rank()),'rank72':int(full.rank()),'independent_indices':sel,'independent_determinant':int(full.matrix_from_rows_and_columns(sel,sel).det()),'intersection_proof':'All intersections computed by homogeneous gcd lengths after explicit P1 parameterization of each smooth line/conic. Selfsquare−2 by adjunction.','original84_marked_product_columns':False,'relative18_comparison':False,'automatic_promotions':0}
(D/'special-newconics-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS special72 rank',full.rank(),'det',out['independent_determinant'])
