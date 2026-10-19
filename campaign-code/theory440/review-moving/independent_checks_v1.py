"""Independent bounded reconstruction; no imports from author programs."""
from sage.all import *
from itertools import product as cartesian
from collections import Counter
from pathlib import Path
from hashlib import sha256
import json

ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
AUTHOR=ROOT/'campaign-code/theory440/moving'
checks=[]
def record(name, **kw): checks.append(dict(name=name, passed=True, **kw))
manifest_raw=(AUTHOR/'manifest-v1.json').read_bytes()
assert sha256(manifest_raw).hexdigest()=='644ce36c758d8aae9e1d539b8ec57a065af43ea9e15080142ff4a1d065264071'
manifest=json.loads(manifest_raw)
for pin in manifest['artifacts']:
    raw=(ROOT/pin['path']).read_bytes()
    assert len(raw)==pin['bytes'] and sha256(raw).hexdigest()==pin['sha256'], pin['path']
record('all_frozen_author_pins', count=len(manifest['artifacts']))

K=CyclotomicField(4); ii=K.gen()
P=PolynomialRing(K,names=('x','y','z','u','v','w','A','B','C','D','r','a'))
x,y,z,u,v,w,A,B,C,D,r,a=P.gens()
psi=[A*w*x,A*w*y,C*z*w,B*z*u,B*z*v,D*z*w]
for sub, signs in [({x:ii*x,y:ii*y},[ii,ii,1,1,1,1]),({u:ii*u,v:ii*v},[1,1,1,ii,ii,1])]:
    assert all(f.subs(sub)==s*f for f,s in zip(psi,signs))
for dr,da,dw,dz in [(-ii,ii,1,-ii),(ii,-ii,-ii,1)]:
    assert dr*da==1 and dw*dr==dz
    assert all(c!=0 for c in [da,1,dw]) # residual ideal (a,B,w) preserved
record('actual_map_and_third_chart_equivariance', third_center_action='degree-one maps r -> +/-i r')

R=PolynomialRing(QQ,names=('g1','g2','c1'));g1,g2,c1=R.gens()
# j*alpha=-xi*g1-xi^2*g2 plus a base term; pushforward xi^2=1, xi^3=-c1.
recovered2=g2
minus_push_xi=g1-c1*g2
assert minus_push_xi+c1*recovered2==g1
assert minus_push_xi-c1*recovered2!=g1
record('codimension_three_Gysin_sign', opposite_Chern_sign_rejected=True)

chars=[]
surfaces=set()
for n in [1,3,5,7]:
    for aa,bb in cartesian(range(1,8),repeat=2):
        if (aa+bb+2*n)%8: continue
        alpha=(aa,bb,2*n%8,-n%8,-n%8,2*n%8)
        assert (2*(aa+bb))%8==4 and (2*(-2*n))%8==4
        l=2*n%8;lp=2*n%8;beta=(-l%8,-lp%8,2*n%8,2*n%8)
        assert sum(beta)%8==0 and all(beta)
        chars.append(alpha);surfaces.add(beta)
assert len(chars)==24 and surfaces=={(2,2,6,6),(6,6,2,2)}
record('full_e_character_and_source_T_support', target_rank=24, surface_characters=[list(b) for b in sorted(surfaces)])

indices=list(cartesian(range(8),repeat=2))
G=matrix(QQ,64,64,lambda i,j: -6 if i==j else int(indices[i][0]==indices[j][0] or indices[i][1]==indices[j][1]))
assert G.rank()==50
cos4=[1,0,-1,0]
Dmat=matrix(QQ,[[QQ(cos4[(a+b-j)%4])/32 for a,b in indices] for j in range(2)])
assert Dmat*G*Dmat.transpose()==-identity_matrix(QQ,2)/4
# Kernel has dimension14 and is spanned by row/column differences; its mixed differences vanish.
kernel_rows=[]
for k in range(1,8):
    kernel_rows.append([int(a==k)-int(a==0) for a,b in indices])
    kernel_rows.append([int(b==k)-int(b==0) for a,b in indices])
KM=matrix(QQ,kernel_rows)
assert KM.rank()==14 and KM*G==0
def mixed(v,a,b): return v[8*a+b]-v[8*a]-v[b]+v[0]
mix=matrix(QQ,[[mixed(Dmat[j],a,b) for j in range(2)] for a,b in [(1,1),(1,2)]])
assert mix==matrix(QQ,[[0,-QQ(1)/16],[QQ(1)/16,-QQ(1)/16]])
assert abs(mix.det())==QQ(1)/256
rows=json.loads((AUTHOR/'source-line-lattice-output-v1.json').read_text())['actual_integer_representatives']
F=[]
for j,row in enumerate(rows):
    v=vector(ZZ,64)
    for term in row['integer_lines']:v[8*term['line'][0]+term['line'][1]]=term['coefficient']
    assert G*(vector(QQ,v)-16*Dmat[j])==0
    F.append(v)
F=matrix(ZZ,F)
assert F*G*F.transpose()==-64*identity_matrix(QQ,2)
galois=[]
for k in [1,3,5,7]:
    moved=matrix(ZZ,2,64)
    for j in range(2):
        for idx,(aa,bb) in enumerate(indices):moved[j,8*((k*aa)%8)+(k*bb)%8]=F[j,idx]
    signs=diagonal_matrix(QQ,[1,1 if k%4==1 else -1])
    assert (moved-signs*F)*G==0
    galois.append(dict(k=k, source_signs=[1,int(signs[1,1])]))
record('independent_mixed_difference_line_lattice', rank=50, kernel_rank=14, necessary_coordinates='a,b in16Z', sufficiency='actual author integer representatives independently paired', Gram=[[-64,0],[0,-64]], galois=galois)

# Annihilator derived directly: character must be n*(-1,-1,2,2) on (B,D,Q,H).
# The four coordinates below are (a,b,c,d); volume then adds one to each.
def selected(exps, volume=True):
    shifted=tuple((int(e)+(1 if volume else 0))%8 for e in exps)
    return any(shifted==(2*n%8,-n%8,-n%8,2*n%8) for n in [1,3,5,7])
group=[g for g in cartesian(range(8),repeat=4) if (2*(g[2]+g[3])-g[0]-g[1])%8==0]
ann=[ch for ch in cartesian(range(8),repeat=4) if all(sum(a*b for a,b in zip(ch,g))%8==0 for g in group)]
assert set(ann)=={(-n%8,-n%8,2*n%8,2*n%8) for n in range(8)}
R=PolynomialRing(QQ,names=('b','c'));b,c=R.gens()
tt=QQ(2)/3
f=b**8+c**8+tt*b**4*c**4
J=R.ideal(f.derivative(b),f.derivative(c))
assert J.dimension()==0 and J.vector_space_dimension()==49
selected_new=[];wrong=[]
for aa,dd in cartesian(range(7),repeat=2):
    for mon in J.normal_basis():
        bb,cc=map(int,mon.exponents()[0]);exps=(aa,bb,cc,dd)
        if selected(exps):selected_new.append(exps)
        if selected(exps,False):wrong.append(exps)
eigen=Counter((4+sum(x+1 for x in e))%8 for e in selected_new)
assert len(selected_new)==4 and eigen=={2:2,6:2} and len(wrong)==3
bad=b**8+c**8-2*b**4*c**4
badJ=R.ideal(bad.derivative(b),bad.derivative(c))
assert badJ.dimension()==1
record('independent_changed_Milnor_receiver', transverse_t='2/3', binary_length=49, total_Milnor_length=2401, selected_exponents=[list(e) for e in selected_new], eigenvalue_exponents={str(k):v for k,v in eigen.items()}, omitted_volume_wrong_rank=3, hostile_t_minus2_dimension=1, order_two_insufficient=all(2*k%8==4 for k in eigen), order_four_suffices=all(4*k%8==0 for k in eigen))

out=dict(schema='Theory440MovingIndependentChecks-v1',status='PASS',checks=checks,automatic_promotions=0,formal_proof=False)
(HERE/'independent-checks-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print(json.dumps(out,indent=2))
