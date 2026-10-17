"""Independent full chamber and auxiliary source-adapter checks."""
from sage.all import *
from pathlib import Path
from itertools import product,combinations
import json,sys,time
ROOT=Path.cwd();OUT=Path(__file__).resolve().parent;I=ROOT/'campaign-code/theory428/integral-history';checks={};started=time.monotonic()
def read(p):return json.loads(Path(p).read_text())
src=(ROOT/'campaign-code/theory386/integral-history/work2_metric_v1.py').read_text();ns={'__file__':str(OUT/'reconstruct_auxiliary_v1.py')};exec(src[:src.index('out=[]')],ns)
A,Ar,rows=[ns[k]for k in ['A','Ar','rows']];w=vector(QQ,[1+QQ(i%3)/5 for i in range(324)]);B=Ar*diagonal_matrix(w)
p=read(I/'work2-next-v1.json');P=PolynomialRing(QQ,'s');s=P.gen();u=vector(P,list(map(P,p['scaled324'])));period=vector(P,list(map(P,p['full85_periods'])));n=vector(ZZ,p['integer_periods']);rad=P(p['radius']);lo,hi=map(QQ,p['globally_certified_interval']);act=dict(p['active_bounds']);lm=vector(P,list(map(P,p['multipliers'])));grad=2*u+B.T*lm
assert A*vector(P,[u[i]*w[i]for i in range(324)])==period-n
assert all(grad[i]==0 for i in range(324)if i not in act)
assert all(abs(u[i](v))<=rad(v)for i in range(324)for v in [lo,hi]);assert all(sg*grad[i](v)<=0 for i,sg in act.items()for v in [lo,hi])
norms=[sum(abs(A[i,j])*w[j]for j in range(324))for i in range(85)]
boxes=[range(ceil(min((period[i]-norms[i]*rad)(v)for v in [lo,hi])),floor(max((period[i]+norms[i]*rad)(v)for v in [lo,hi]))+1)for i in range(85)]
sectors={tuple(z)for z in product(*boxes)if sum(z[:81])==0};assert sectors=={tuple(r['integer_periods'])for r in p['all_sector_duals']}and len(sectors)==81
GG=(B*B.T).inverse();E=u*u;gaps={z['index']:z for z in p['all80_secondary_gaps']}
for index,z in enumerate(p['all_sector_duals']):
    yy=vector(QQ,list(map(QQ,z['dual'])));nn=vector(ZZ,z['integer_periods']);gap=yy*(period-nn)-rad
    assert sum(abs(v)*w[k]for k,v in enumerate(A.T*yy))<=1 and min(gap(lo),gap(hi))>=0
    if nn!=n:
        rr=vector(P,[period[i]-nn[i]for i in rows]);delta=rr*GG*rr-E;points=[lo,hi]
        if delta.degree()==2 and delta[2]>0 and lo<-delta[1]/(2*delta[2])<hi:points.append(-delta[1]/(2*delta[2]))
        assert min(delta(v)for v in points)==QQ(gaps[index]['exact_minimum'])and min(delta(v)for v in points)>0
assert sorted([i,sg]for i,sg in act.items()if grad[i](hi)==0)==[[1,-1],[18,-1]]
checks['full_next_chamber']={'all_sectors':81,'strict_secondary_gaps':80,'next_dual_events':[[1,-1],[18,-1]],'exact_interval':[str(lo),str(hi)]}

# Source Schur mechanism on the actual Work2 Gram, with a new rectangular B
# and new weights; this tests the identity outside the author's B=I cases.
phase=read(I/'work2-two-parameter-output-v1.json');PR=PolynomialRing(QQ,names=('a','b'));a,b=PR.gens();fs=list(map(PR,phase['scaled324']));J=matrix(QQ,[[f.monomial_coefficient(a),f.monomial_coefficient(b)]for f in fs]);G=J.T*J;W=diagonal_matrix(QQ,[5,13]);BB=matrix(QQ,[[1,2,-1],[3,-2,4]]);Delta=(1+W*G).det();num=zero_matrix(QQ,3);theta=vector(QQ,2)
for nsize in [1,2]:
    for ix in combinations(range(2),nsize):
        GS=G.matrix_from_rows_and_columns(ix,ix);BS=BB.matrix_from_rows(ix);mass=prod(W[i,i]for i in ix)*GS.det();part=BS.T*GS.inverse()*BS;single=BB.row(min(ix)).column()*BB.row(min(ix)).row()/G[min(ix),min(ix)]
        assert (part-single).is_positive_semidefinite();num+=mass*part;theta[min(ix)]+=mass
lhs=BB.T*(W.inverse()+G).inverse()*BB;assert num==Delta*lhs;theta/=Delta-1;lower=(1-1/Delta)*sum((theta[i]*BB.row(i).column()*BB.row(i).row()/G[i,i]for i in range(2)),zero_matrix(QQ,3));assert (lhs-lower).is_positive_semidefinite()
checks['source_Schur_changed_rectangular_B']={'actual_Gram':'full324 Work2 Jacobian','weights':[5,13],'B_shape':[2,3],'principal_minor_identity':True,'PSD_bound':True}

# All literal moving-profile vectors are reconstructed from original cellular
# indexing and period map. Independently postcheck the saved maximal coupling.
sys.path.insert(0,str(ROOT/'apoly'));import theory348_integral as C
moving=read(I/'moving-profile-output-v1.json');profiles=[];preserved=0
for z in moving['all_rows']:
    g=z['translation'];perm=[]
    for i in range(324):
        v,axes=C.decode_cell(3,i);perm.append(C.cell_address(tuple((v[j]+g[j])%3 for j in range(4)),axes))
    pp=A.column(perm[0]);assert list(map(str,pp))==z['all85_periods'];profiles.append(tuple(pp[:81]));preserved+=int(all(w[perm[i]]==w[i]for i in range(324)))
assert len(set(profiles))==81 and preserved==27
co=moving['retained_coupling'];mu={int(k):QQ(v)for k,v in co['Markov_marginal'].items()};nu={int(k):QQ(v)for k,v in co['DPP_marginal'].items()};couple={(i,j):QQ(v)for i,j,v in co['coupling']}
assert all(sum(v for(i,j),v in couple.items()if i==k)==mu[k]and sum(v for(i,j),v in couple.items()if j==k)==nu[k]for k in mu)
assert sum(v for(i,j),v in couple.items()if i!=j)==QQ(8)/11==sum(abs(mu[k]-nu[k])for k in mu)/2
checks['moving_profile']={'reconstructed_profiles':81,'weight_preserving_translations':27,'exact_TV':'8/11','coupling_marginals':True}

building=read(I/'building-panel-output-v1.json')['original_star'];lines=[matrix(QQ,L)for L in building['line_lattices']];planes=[matrix(QQ,L)for L in building['plane_lattices']];g=diagonal_matrix(QQ,[2,1,1]);h=matrix(QQ,[[1,1,0],[0,1,0],[0,0,1]]);l=h.T;changed=g*h*l*g.inverse()*h.inverse()
def integral2(M):return all(not x or x.valuation(2)>=0 for x in M.list())
def red(B,v):
    x=B.inverse()*v;x*=QQ(2)**(-min(t.valuation(2)for t in x if t));return tuple(GF(2)(t)for t in x)
count=0
for ii,jj in building['incident_chambers']:
    LL,PP,OO=changed*lines[ii],changed*planes[jj],changed
    assert integral2(OO.inverse()*PP)and integral2(PP.inverse()*LL)and integral2(LL.inverse()*(2*OO))
    assert (OO.inverse()*PP).det().valuation(2)==(PP.inverse()*LL).det().valuation(2)==1
    for v in [vector(QQ,[1,3,5]),vector(QQ,[QQ(2)/3,QQ(1)/4,7])]:assert red(OO,changed*v)==red(identity_matrix(QQ,3),v);count+=1
checks['building_changed_word']={'actual_chambers':21,'changed_word':'g h l g^-1 h^-1','boundary_direction_squares':count}

q8=read(I/'affine-q8-full-output-v1.json');qs=[matrix(QQ,z['linear'])for z in q8['rows']];tab=q8['group_multiplication'];AA=matrix(QQ,[[0,1],[0,0]]);BB=AA.T;curvature=AA*BB-BB*AA;failures=[];perms=[]
for i,Q in enumerate(qs):
    if (Q[0,2]*Q[1,3]-Q[0,3]*Q[1,2])*curvature:failures.append(i)
    perms.append(matrix(ZZ,8,8,lambda a,b:int(tab[a][i]==b)))
assert len(failures)==6
for i,j in product(range(8),repeat=2):assert perms[i]*perms[j]==perms[tab[i][j]]
assert curvature.trace()==0 and curvature!=0
checks['induced_curved_connection']={'rank2_obstructed_group_elements':failures,'rank16_regular_permutation_cocycle_squares':64,'central_shift_cannot_flatten_traceless_curvature':True}

# Different rational shapes and points test the primary incomplete-gamma
# integral independently of the Thorin-transform implementation. Diagnostic
# high precision is explicitly not upgraded to a certified interval proof.
import mpmath as mp
mp.mp.dps=60;errors=[]
for pnum,qden in [(3,5),(2,7)]:
    aa=mp.mpf(pnum)/qden
    for xx in [mp.mpf(1)/7,mp.mpf(7)/4]:
        mixture=mp.sin(mp.pi*aa)/mp.pi*mp.quad(lambda u:qden*u**(qden-pnum-1)*mp.exp(-xx*(1+u**qden))/(1+u**qden),[0,1,mp.inf]);direct=mp.gammainc(aa,xx,mp.inf)/mp.gamma(aa);err=abs(mixture-direct);assert err<mp.mpf('1e-45');errors.append(str(err))
checks['DLMF_fractional_mixture_diagnostic']={'cases':4,'errors':errors,'authority':'high-precision diagnostic; analytic proof uses the verified DLMF identity, positive Tonelli and the signed tail bound'}
checks['elapsed_seconds']=time.monotonic()-started
(OUT/'auxiliary-reconstruction-output-v1.json').write_text(json.dumps({'schema':'Theory428IndependentAuxiliaryReconstruction-v1','status':'PASS','checks':checks,'automatic_promotions':0},indent=2)+'\n');print('PASS full chamber and auxiliary source adapters',flush=True)
