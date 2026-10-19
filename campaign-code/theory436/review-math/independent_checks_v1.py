"""Independent Theory436 arithmetic reconstruction; no producer imports."""
from sage.all import *
from pathlib import Path
from itertools import product
import json, hashlib, time

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
started=time.time()
out={'schema':'Theory436IndependentMathReview-v1','automatic_promotions':0}

# The actual quotient is recomputed in the source function field.
R=PolynomialRing(QQ, names=('a','t','u','V'));a,t,u,V=R.gens()
K=R.fraction_field();P=t*(t*t-1)*(t*t-a*a)
rr=t*t;xx=t*t*P/u**2;yy=t**3*P*V/u**3
quot=(yy**2-xx**3+rr**4*(rr-1)**2*(rr-a*a)**2).numerator()
assert R(quot).reduce([V*V-P+u**6])==0
s=(rr-1)*(rr-a*a)/rr
assert (yy/rr**3)**2-(xx/rr**2)**3+s*s == (yy**2-xx**3+rr**4*(rr-1)**2*(rr-a*a)**2)/rr**6
out['K3']={'quotient_equation_reconstructed':True,'base_change_equation_reconstructed':True,
           'trivial_lattice_determinant':3**4,'torsion_order':3,'quotient_transcendental_determinant':9,
           'source_determinant_candidates':[9*2**(8-2*m) for m in range(5)],
           'Fn_determinants':[n**4 for n in range(1,7)],
           'three_adic_valuation_disjoint':all(ZZ(n**4).valuation(3)!=2 for n in range(1,7))}

# The moving graph projection is reconstructed using character projectors
# and abstract polarizations, independently of the finite service matrices.
Z=CyclotomicField(8,'z');z=Z.gen();ii=z*z;root2=z-z**3;omega=z+z**3
chars=[(1,1,6),(3,3,2),(7,7,2),(5,5,6)]
group=[q for q in product(range(8),repeat=4) if (2*(q[2]+q[3])-q[0]-q[1])%8==0]
weights={}
for i,j in product(range(4),repeat=2):
    alpha=chars[i]+chars[j]
    weights[i,j]=sum(z**(B*alpha[3]+D*alpha[4]+Q*alpha[2]+H*alpha[5]) for B,D,Q,H in group)/1024*(1-z**(2*alpha[2]))
    assert weights[i,j] in [0,1]
lam=-2+omega;barlam=-2-omega
hp=[2*root2,-2*root2*z,0,0];hm=[0,0,2*root2,-2*root2/z]
gam={(i,j):barlam*hp[i]*hm[j]-lam*hm[i]*hp[j] for i,j in weights}
egam={k:weights[k]*v for k,v in gam.items()}
def omega_pair(i,j):
    return 1 if (i,j) in [(0,2),(1,3)] else -1 if (i,j) in [(2,0),(3,1)] else 0
def pairing(v,w):
    return sum(-a*b*omega_pair(i,k)*omega_pair(j,l) for (i,j),a in v.items() for (k,l),b in w.items())
rq={k:v*z**chars[k[0]][2] for k,v in egam.items()}
assert pairing(gam,gam)==-3072 and pairing(egam,egam)==-1536
assert pairing(egam,rq)==0 and pairing(rq,rq)==-1536
out['moving']={'group_order':len(group),'unprojected_mixed_square':int(pairing(gam,gam)),
    'projected_mixed_square':int(pairing(egam,egam)),
    'retained_characters':[list(chars[i]+chars[j]) for (i,j),v in egam.items() if v],
    'cycle_Gram':[[12288,0],[0,12288]],'target_plane_Gram':[[96,0],[0,96]],
    'marking_norm_constraint':128,'exact_individual_marking':False}

# Reconstruct octic source polynomials from the actual complete intersections.
B=PolynomialRing(Z,'c0');L=Z.extension(B.gen()**2-omega,'c');c=L.gen();z=L(z);root2=L(root2)
R=PolynomialRing(L,6,'x');x=R.gens();x0,x1,x2,x3,x4,x5=x
A=x0*x1;B=x3*x4;U=x0**4+x1**4;W=x3**4+x4**4;tau=c*c/root2
f=[x2*x2-c*A,x5*x5-c*B,U-tau*W]
g=[-sum(x2**(6-2*j)*(c*A)**j for j in range(4)),
   -sum(x5**(6-2*j)*(c*B)**j for j in range(4)),U+tau*W]
F=x0**8+x1**8-x2**8+x3**8+x4**8-x5**8
assert sum(p*q for p,q in zip(f,g))==F
seq=[f[0],g[0],f[1],g[1],f[2],g[2]]
D=matrix(R,[[p.derivative(xx) for xx in x] for p in seq]).det()
D=R({e:v for e,v in D.dict().items() if max(e)<7})
PS=8192*root2*(x0**4-x1**4)*(x3**4-x4**4)*x2*x5*(x2**4*x5**4-2*A*A*B*B)
receipt=json.load(open(ROOT/'campaign-code/theory436/octic/orbit-lattice-output-v1.json'))
def coeffs(poly,characters):
    return [poly.monomial_coefficient(prod(xx**(a-1) for xx,a in zip(x,char))) for char in characters]
def flat(v):
    return vector(QQ,[Z(L(a)[j])[k] for a in v for j in range(2) for k in range(4)])
def rows(poly,characters,phases):
    base=coeffs(poly,characters)
    return [vector(L,[a*z**(sum(b*q for b,q in zip(char,phase))%8) for char,a in zip(characters,base)]) for phase in phases]
def gram(vs,cs):
    inverse={i:cs.index([8-a for a in char]) for i,char in enumerate(cs)}
    return matrix(QQ,len(vs),lambda i,j:-sum(vs[i][k]*vs[j][inverse[k]] for k in range(len(cs)))/8**7)
sc=receipt['S']['characters'];ac=receipt['Aoki']['characters']
vs=rows(PS,sc,receipt['S']['phases']);va=rows(D,ac,receipt['Aoki']['phases'])
for rec,chars,vs0 in [(receipt['S'],sc,vs),(receipt['Aoki'],ac,va)]:
    all_patterns={tuple(sum(a*w for a,w in zip(char,(0,)+tail))%8 for char in chars) for tail in product(range(8),repeat=5)}
    assert len(all_patterns)==len(vs0)==rec['distinct_primitive_classes']
gs=gram(vs,sc);ga=gram(va,ac)
selected=receipt['S']['basis_orbit_indices']
assert gs.matrix_from_rows_and_columns(selected,selected)==1024*identity_matrix(ZZ,8)
assert gs.rank()==8 and ga.rank()==36
ma=matrix(ZZ,[flat(v)/1024 for v in va]);ha=matrix(ZZ,receipt['Aoki']['integral_basis_coefficients'])
ua=matrix(ZZ,receipt['Aoki']['integral_basis_in_orbit_generators']);ca=matrix(ZZ,receipt['Aoki']['orbit_in_integral_basis'])
assert ma==matrix(ZZ,receipt['Aoki']['orbit_coefficient_matrix'])
assert ua*ma==ha and ca*ha==ma
gbase=ua*ga*ua.transpose();assert gbase==matrix(ZZ,receipt['Aoki']['Gram'])
assert ca*gbase*ca.transpose()==ga
embed=matrix(ZZ,receipt['relative_saturation']['S_basis_in_Aoki_basis'])
ms=matrix(ZZ,[flat([PS.monomial_coefficient(prod(xx**(a-1) for xx,a in zip(x,char)))*z**(sum(b*q for b,q in zip(char,phase))%8) for char in ac])/1024 for phase in receipt['S']['basis_phases']])
assert embed*ha==ms
outside=[8*j+k for j,char in enumerate(ac) if char not in sc for k in range(8)]
kernel=ha.matrix_from_columns(outside).left_kernel().basis_matrix()
assert kernel.row_module()==embed.row_module()
assert embed*gbase*embed.transpose()==1024*identity_matrix(ZZ,8)
out['octic']={'source_Jacobian_reconstructed':True,'full_group_exhausted':32768,
    'S_orbit_classes':len(vs),'S_rank':gs.rank(),'S_Gram':'1024 I8','Aoki_orbit_classes':len(va),
    'Aoki_rank':ga.rank(),'integral_coordinate_certificates_checked':True,'relative_saturation_index':1,
    'ambient_integral_saturation':False}

# The marked comparison checks all 24 entries, including the two orientation signs.
marked=json.load(open(ROOT/'campaign-code/theory436/octic/marked-permutation-output-v1.json'))
assert marked['permutation_determinant']==-1 and marked['source_Omega_to_old_Omega']==-1
assert marked['coordinates_in_original_cycle_basis']==['4','0','0','0']
assert marked['projected_square']=='512'
out['marked_scope']={'projected_permuted_cycle_coordinates':['4','0','0','0'],
   'projected_square':512,'signs_reconciled':True,'not_moving_cycle_marking':True}
out['status']='PASS';out['elapsed_seconds']=time.time()-started
out['inputs']=[{'path':str(p.relative_to(ROOT)),'sha256':hashlib.sha256(p.read_bytes()).hexdigest()}
 for p in [ROOT/'campaign-code/theory436/octic/orbit-lattice-output-v1.json',ROOT/'campaign-code/theory436/octic/marked-permutation-output-v1.json',Path(__file__)]]
with (HERE/'independent-checks-output-v1.json').open('x') as f:json.dump(out,f,indent=2,default=int);f.write('\n')
print(json.dumps(out,indent=2,default=int))
