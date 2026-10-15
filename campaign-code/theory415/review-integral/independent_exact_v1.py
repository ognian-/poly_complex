from sage.all import *
from pathlib import Path
from itertools import product
import json, hashlib, gzip, sys

D=Path(__file__).parent
P=Path('campaign-code/theory415/integral-history')
results={}
seal=json.loads((P/'seal-v1.json').read_text())
for a in seal['artifacts']:
    b=Path(a['path']).read_bytes()
    assert len(b)==a['bytes'] and hashlib.sha256(b).hexdigest()==a['sha256']
results['sealed_primary_files']=len(seal['artifacts'])
sources=json.loads((P/'exact-source-reads-v1.json').read_text())['rows']
for a in sources:
    b=Path(a['source_path']).read_bytes()
    assert hashlib.sha256(b).hexdigest()==a['sha256']
    lines=b.decode().splitlines()
    for w in a['windows']:
        assert '\n'.join(lines[w['first_line']-1:w['last_line']]).strip()==w['text'].strip()
results['verified_source_files']=len(sources)

# Read the original integer receiver, then check saved certificates without
# invoking either primary optimization program or its PPL endpoint solver.
src=Path('campaign-code/theory386/integral-history/work2_metric_v1.py').read_text()
ns={'__file__':str(D/'independent_exact_v1.py')}
exec(src[:src.index('out=[]')],ns)
A,Ar,rows=[ns[k] for k in ['A','Ar','rows']]
w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)])
B=Ar*diagonal_matrix(w)
z=json.loads((P/'work2-next-dual-v1.json').read_text())
R=PolynomialRing(QQ,'s'); s=R.gen()
u=vector(R,z['scaled324']); per=vector(R,z['full85_periods'])
rad=R(z['radius']); n=vector(ZZ,z['integer_periods'])
lo,hi=map(QQ,z['globally_certified_interval'])
lam=vector(R,z['multipliers']); grad=2*u+B.T*lam
active=dict(z['active_bounds'])
assert A*diagonal_matrix(w)*u==per-n
assert all(grad[i]==0 for i in range(324) if i not in active)
for x in [lo,hi,(2*lo+hi)/3,(lo+2*hi)/3]:
    assert all(abs(f(x))<=rad(x) for f in u)
    assert all(sign*grad[i](x)<=0 for i,sign in active.items())
assert len(z['all_sector_duals'])==81
for v in z['all_sector_duals']:
    y=vector(QQ,v['dual']); nn=vector(ZZ,v['integer_periods'])
    assert sum(abs(e)*wi for e,wi in zip(A.T*y,w))<=1
    gap=y*(per-nn)-rad
    assert gap==R(v['gap']) and min(gap(lo),gap(hi))>=0
for g in z['all80_secondary_gaps']:
    f=R(g['gap'])
    assert f.derivative(2)<=0 and min(f(lo),f(hi))>0
assert all((rad-sign*u[111])==0 for sign in [-1] if z['scaled324'][111].startswith('-')) or abs(u[111](lo))==rad(lo)
transverse=[(i,sg) for i in range(324) if i not in active for sg in [-1,1]
            if rad-sg*u[i]!=0 and (rad-sg*u[i])(hi)==0]
assert transverse==[(202,-1)]
results['work2']={'85_phase_identities':True,'81_sector_supports':True,'80_concave_strict_gaps':True,'new_interior_parameters':list(map(str,[(2*lo+hi)/3,(lo+2*hi)/3])),'transverse_event':transverse}

z2=json.loads((P/'work2-multiparameter-v1.json').read_text())
R2=PolynomialRing(QQ,names=('t','s'));t,ss=R2.gens()
u2=vector(R2,z2['scaled324']);p2=vector(R2,z2['periods85']);rad2=R2(z2['radius'])
assert A*diagonal_matrix(w)*u2==p2-vector(ZZ,z2['integer_periods'])
for c,lm in zip(z2['corners'],z2['corner_KKT_duals']):
    c=list(map(QQ,c)); uv=vector(QQ,[f(*c) for f in u2]); gr=2*uv+B.T*vector(QQ,lm)
    assert max(map(abs,uv))<=rad2(*c)
    assert all(gr[i]==0 for i in range(324) if i not in active)
    assert all(sign*gr[i]<=0 for i,sign in active.items())
for g in z2['all80_secondary_gaps']:
    f=R2(g['gap']);H=matrix(QQ,[[f.derivative(x).derivative(y) for y in [t,ss]] for x in [t,ss]])
    assert (-H).is_positive_semidefinite()
    assert min(f(*map(QQ,c)) for c in z2['corners'])>0
results['work2_rectangle']={'four_exact_KKT_certificates':True,'80_Hessian_and_corner_checks':True}

sys.path.insert(0,'apoly'); import theory345_overlap as C
pd=json.load(open('campaign-code/theory413/integral-history/work2-poincare-metric-v2.json'))
PD=matrix(QQ,324)
for i,j,a in pd['PD_signed_permutation']:PD[i,j]=a
boundary=matrix(QQ,81,324)
for j in range(324):
    for i,a in C.boundary(1,{j:1}).items():boundary[i,j]=a
Li=boundary*PD*diagonal_matrix([x*x for x in w])*PD.T*boundary.T
Le=boundary*boundary.T
# A grounded solve is independent of the primary constant-projector inverse.
S=Li+Le;ground=matrix(QQ,81)
ground[1:,1:]=S[1:,1:].inverse()
BB=Li*ground*Le
saved=matrix(QQ,json.load(open(P/'actual-graph-bidomain-v1.json'))['bidomain_matrix'])
assert BB==saved and BB==BB.T and BB.rank()==80
positive=[(i,j) for i in range(81) for j in range(81) if i!=j and BB[i,j]>0]
assert len(positive)==2592
x=vector(QQ,[(i%7)-3 for i in range(81)]);yy=ground*Li*x
assert (x-yy)*Li*(x-yy)+yy*Le*yy==x*BB*x>0
assert Li*Le!=Le*Li
results['bidomain']={'independent_grounded_solve':True,'ordered_positive_offdiagonal_entries':len(positive),'unordered_positive_positions':len(positive)//2,'changed_energy_minimizer':True}

# Changed axis resistances and arbitrary seam input, independent constant-current
# realization and Euler orthogonality against every zero-boundary direction.
res=[QQ(5),QQ(45),QQ(7),QQ(63)]; periods=vector(QQ,[2,-3,5,7])
curr=vector(QQ,[periods[C.decode_cell(1,j)[1][0]]/27 for j in range(324)])
W=diagonal_matrix([res[C.decode_cell(1,j)[1][0]] for j in range(324)])
assert boundary*curr==0
energy=curr*W*curr
assert energy==sum(res[i]*periods[i]**2/9 for i in range(4))
G=diagonal_matrix([r/9 for r in res]);J=block_diagonal_matrix([matrix(QQ,[[0,-3],[QQ(1)/3,0]])]*2)
assert J.T*G*J==G
bad=diagonal_matrix([QQ(5)/9,QQ(44)/9,QQ(7)/9,QQ(63)/9]);assert J.T*bad*J!=bad
results['inverse_metric']={'changed_resistances':list(map(str,res)),'changed_periods':list(periods),'energy':str(energy),'Hermitian_y3_and_wrong_resistance_control':True}

# Polynomial cochain identity in eighteen independent integer coordinates.
Q=PolynomialRing(QQ,18,'g');v=Q.gens();gs=[v[3*i:3*i+3] for i in range(6)]
def mul(g,h):return(g[0]+h[0],g[1]+h[1],g[2]+h[2]+g[0]*h[1])
def a(g,h):return g[0]*h[2]+g[0]*(g[0]-1)/2*h[1]
def theta(g,h,k):return -a(g,h)*k[1]
def prim(g,h,k,l,m):return -a(g,h)*a(k,l)*(m[1]*(m[1]-1)/2+(k[1]+l[1])*m[1])
delta=prim(*gs[1:])+prim(*gs[:-1])
for i in range(5):delta+=(-1)**(i+1)*prim(*(gs[:i]+[mul(gs[i],gs[i+1])]+gs[i+2:]))
assert delta==theta(*gs[:3])*theta(*gs[3:])
results['Heisenberg']={'symbolic_18_variable_identity':True,'integer_valued_binomial_guard':True}

# Actual AS3 infinity model, independently raised precision and fixed point.
F=GF(3); LS=LaurentSeriesRing(F,'q',default_prec=128);q=LS.gen();ww=LS(0)
for i in range(32):ww=(q**4+ww**3-q*q*ww*ww).add_bigoh(128)
assert (ww-ww**3-q**4+q*q*ww*ww).valuation()>=120
y=q/ww;vv=1/ww;dy=y.derivative();forms=[dy,y*dy,vv*dy];hs=[y**3/vv**2,y*y/vv,y**3/vv]
pair=matrix(F,[[ (h*f)[-1] for f in forms] for h in hs])
ff=pair.T.inverse()*matrix(F,[[ (h**3*f)[-1] for f in forms] for h in hs]).T
assert pair==matrix(F,[[0,0,1],[0,1,0],[1,0,0]]) and ff==matrix(F,[[0,0,1],[0,0,0],[0,0,0]])
coeff=[-y*y,y*vv,y*y*vv]
assert all((h.derivative()-f*dy).valuation()>=0 for h,f in zip(hs,coeff))
results['AS3']={'precision':128,'residue_pairing':list(map(list,pair.rows())),'Frobenius':list(map(list,ff.rows())),'three_deRham_lifts_regular':True}

# Relative cotangent mapping cone, matrices reconstructed from exponents.
dr=matrix(F,10);dr[9,0]=1;fm=matrix(F,27,10)
for i in range(10):
    if 3*i+3<27:fm[3*i+3,i]=1
dc=block_matrix([[fm],[-dr]])
dim=[10-dc.rank(),37-dc.rank(),27]
assert dim==[2,29,27]
results['Witt_cotangent']={'cone_dimensions':dim,'surviving_negative_exponents':[3*i+3 for i in range(1,10) if 3*i+3<27],'positive_length_Witt_independence_not_inferred':True}
results['status']='PASS';results['automatic_promotions']=0
(D/'independent-exact-output-v1.json').write_text(json.dumps(results,indent=2,default=int)+'\n')
print('PASS independent exact receiver checks',list(results))
