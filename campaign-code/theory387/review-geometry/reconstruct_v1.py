from sage.all import *
from pathlib import Path
from itertools import combinations,combinations_with_replacement,product
import json,gzip,hashlib,time
P=Path(__file__).parent;S=P.parent/'geometry';start=time.time();out={}
def load(n):return json.loads((S/n).read_text())
def enc(M):return [list(map(str,r)) for r in M.rows()]
# Closed trace formula avoids the primary crossed-algebra implementation.
z=load('CM11-special-orbits-v1.json'); tr=lambda k:10 if k%11==0 else -1
base=[[5]+[-1]*4]
for k in range(1,5):base.append([-1]+[tr(k-l)+tr(k+l)for l in range(1,5)])
B=matrix(ZZ,base);J=11*identity_matrix(ZZ,10)-ones_matrix(ZZ,10)
G=block_diagonal_matrix(B,3*J,9*J);assert G==matrix(ZZ,z['rosati_gram'])
assert G.det()==3**30*11**22 and B.det()==11**4
T=matrix(QQ,z['galois_matrix']);L=matrix(QQ,z['galois_closed_recipe_lattice_basis']);assert L==identity_matrix(QQ,25)
assert T**5==1 and T*G*T.transpose()==G
R=sum((T**i for i in range(5)),zero_matrix(QQ,25))/5;assert R**2==R and R.rank()==5 and R*G==G*R.transpose()
assert set(x.denominator()for x in R.list())=={1,5}
t=G.row(0);cup=t.column()*t.row()-G;assert cup==matrix(ZZ,z['cup_gram']) and cup[1,1]==-8
# Independent CM determinant block elimination for origin+basis.
D=matrix(QQ,26,26,lambda i,j:0 if i==j else G[i-1,i-1] if j==0 else G[j-1,j-1] if i==0 else G[i-1,i-1]+G[j-1,j-1]-2*G[i-1,j-1])
CM=block_matrix(QQ,[[matrix(QQ,1,1),ones_matrix(QQ,1,26)],[ones_matrix(QQ,26,1),D]])
assert CM.det()==2**25*G.det()
cur=load('CM11-enlarged-curve-lattice-v1.json');A=matrix(ZZ,cur['pairing_matrix']);assert A.rank()==15
Lat=A.row_module();W=Lat.basis_matrix();F=matrix(QQ,[W.solve_left(v*T.transpose())for v in W.rows()]);assert all(x.denominator()==1 for x in F.list())
fix=(F-1).change_ring(ZZ).left_kernel().basis_matrix()*W;assert fix.nrows()==3 and gcd(fix.column(0))==5
out['CM11']={'closed_trace_gram_equal':True,'determinant':str(G.det()),'curve_functional_rank':15,'fixed_functional_rank':3,'fixed_degree_gcd':5,'metric_adapter_checked':True,'cup_negative_norm':-8,'recipe_lattice_basis_is_identity':True,'integral_NS_saturation':False}
print('CM11 PASS',flush=True)
# Independent field roots, graph-frame normalization, conservative Gaussian bound.
Q=PolynomialRing(QQ,'t');t=Q.gen();roots=sorted((t**4-t**3-4*t*t+4*t+1).roots(AA,multiplicities=False));RI=RealIntervalField(256)
cm=[]
for idx,h in enumerate([-4*t**3+4*t*t+5*t-3,-2*t*t-t+1]):
 blocks=[]
 for v in [Q(2),Q(2),3-2*t]:
  E=matrix(AA,4,4,lambda k,r:roots[k]**r);Wg=diagonal_matrix(AA,[2*(4-r*r).sqrt()*abs(h(r)*v(r))for r in roots]);b=E.transpose()*Wg*E
  assert b.det()>0;blocks.append(b)
 lb=min(1/b.inverse().trace()for b in blocks);lambda0=QQ(floor(lb*1000000))/1000000
 assert str(lambda0)==load('CM15-actual-gradient-tail-v1.json')['rows'][idx]['certified_rational_eigenvalue_lower_bound']
 # Conservative alternative shell estimate: shell <= (3r)^12, eval<=10(1+4Nr), r^13<=exp(13(r-1)).
 N=101;a=RI.pi()*RI(lambda0)*(N-1)**2
 tail=2*10*3**12*(1+4*N)*(-a).exp()/(1-(13-a).exp());lead=2*(-RI.pi()*RI(blocks[idx][0,0])).exp();assert tail.upper()<lead.lower()
 cm.append(dict(line=[1,6][idx],lambda_lower=str(lambda0),leading_lower=str(lead.lower()),independent_tail_upper=str(tail.upper()),nonzero=True))
 # For each scalar real symplectic block, p=-2D h b and selected b= -i sign(h)a/sqrt(D) yield p=i 2sqrt(D)|h|q.
 assert all(4-r*r>0 for r in roots)
out['CM15']={'alternative_shell_bound':cm,'normalization':'e_Z=(Z,I), p=-2D h b; positive graph Z=i2sqrt(D)|h|','original_period3_claim':False,'common_cover_or_rational_H1_claim':False}
print('CM15 PASS',flush=True)
# Hermitian independent finite-field Frobenius permutation plus exact fixed quotient.
d=json.loads(gzip.decompress(Path('campaign-code/theory386/geometry/hermitian-q3-r2-certificate-v1.json.gz').read_bytes()));old=load('Hermitian-F3-descent-v1.json')
K=GF(9,'a');a=K.gen(); # use primary declared polynomial x2+1, not default field basis
Rk=PolynomialRing(GF(3),'s');K=GF(9,'a',modulus=Rk.gen()**2+1);a=K.gen()
lines=[matrix(K,[[sum(K(c)*a**i for i,c in enumerate(x))for x in row]for row in M])for M in d['lines']];ix={tuple(M.list()):i for i,M in enumerate(lines)}
perm=[ix[tuple(M.apply_map(lambda x:x**3).echelon_form().list())]for M in lines];assert perm==old['permutation']
U=matrix(ZZ,d['unimodular_row_transform']);G0=matrix(ZZ,d['quotient_gram']);coords=U.inverse()[:,:22];permM=matrix(ZZ,112,112,{(i,p):1 for i,p in enumerate(perm)})
F=(U[:22]*permM*coords).change_ring(ZZ);Z=(F-1).left_kernel().basis_matrix();assert Z.nrows()==12 and (Z*G0*Z.transpose()).det()==-3072
orbits=[];seen=set()
for i in range(112):
 if i not in seen:o=sorted({i,perm[i]});orbits.append(o);seen.update(o)
C=matrix(ZZ,[sum((coords[i]for i in o),zero_vector(ZZ,22))for o in orbits]);V=matrix(QQ,[Z.solve_left(v)for v in C]);assert V.denominator()==1
assert V.change_ring(ZZ).row_module()==ZZ**12
out['Hermitian']={'Frobenius_permutation_independently_reconstructed':True,'fixed_rank':12,'determinant':-3072,'orbit_index':1,'fixed_lines':sum(len(o)==1 for o in orbits)}
print('Hermitian PASS',flush=True)
# Literal graph rows checked against local multiplicity formula, independent assembly.
z=load('actual-graph-and-periods-v1.json')['k3'];ambient=zero_matrix(ZZ,14);ambient[0,1]=ambient[1,0]=1
for i in range(2,14):ambient[i,i]=-1
rows=[]
for i in range(6):
 for s in range(2):
  vert=zero_vector(ZZ,14);vert[0]=1;vert[2+2*i]=vert[3+2*i]=-1
  horiz=zero_vector(ZZ,14);horiz[1]=1
  for j in range(6):horiz[2+2*j+s]=-1
  v=3*vert+horiz;v[2+2*i+s]+=6;rows.append(v)
H=rows[0]+rows[1];M=matrix(ZZ,[H]+rows);assert M==matrix(ZZ,z['pullback_rows'])
K=M[[0,1,3,5,7,9]]*ambient*M[[0,1,3,5,7,9]].transpose()/6;assert K.det()==-81
out['K3_graph']={'local_multiplicity_rows_reassembled':True,'target_rank6_determinant':-81,'full_non_sign_block':False}
out['seconds']=time.time()-start;out['automatic_promotions']=0
(P/'independent-reconstruction-v1.json').write_text(json.dumps(out,indent=2));print('ALL PASS',time.time()-start,flush=True)
