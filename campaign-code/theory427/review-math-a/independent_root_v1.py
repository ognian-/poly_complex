"""Fresh receiver reconstruction: no imported author constructors, no author writes."""
from sage.all import *
from pathlib import Path
from itertools import product
import json,hashlib,time
D=Path(__file__).resolve().parent; ROOT=D.parents[2]; started=time.time(); pins={}
def read(p):
    raw=(ROOT/p).read_bytes();pins[p]=hashlib.sha256(raw).hexdigest();return json.loads(raw)
def pin(p):pins[p]=hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
for p in ['campaign-code/theory427/root/proposed-records-v1.json','campaign-code/theory427/root/geometric-derivations-v1.md','campaign-code/theory427/root/source-use-v1.json']:
    pin(p)
old=read('campaign-code/theory425/root/ns-old-loop-coordinates-output-v1.json')
new=read('campaign-code/theory427/root/ns-phi-loop-coordinates-output-v1.json')
lat=read('campaign-code/theory427/root/expanded-prym-lattice-output-v1.json')
J=matrix(ZZ,read('campaign-code/theory424/root/ns-ribbon-homology-output-v2.json')['basis_intersection'])
C=matrix(ZZ,old['coordinates']);N=matrix(ZZ,new['coordinates']);S=matrix(ZZ,lat['saturated_basis']);B=C.stack(N[3:5])
assert N[:3]==C[:3] and sum(N[3:])==sum(C[3:])
assert C.stack(N).rank()==8 and C.stack(N).left_kernel().dimension()==4
assert [abs(x) for x in B.smith_form(transformation=False).diagonal() if x]==[1]*7+[2]
assert [abs(x) for x in S.smith_form(transformation=False).diagonal() if x]==[1]*8
assert S[0]==sum(C)/2 and (S*J*S.transpose()).rank()==2
O=matrix(QQ,lat['observer_on_saturation']);assert O.det()==18 and O[:6].rank()==6
W=matrix(ZZ,[3*(N[3+i]+C[3+i])-2*sum(C[3:]) for i in range(3)])
assert W.rank()==2 and sum(W)==0 and W*J*S.transpose()==0
phi=matrix(ZZ,lat['actual_phi_on_saturation']);assert phi**2==1 and phi*(S*J*S.transpose())*phi.transpose()==S*J*S.transpose()
# Independently evaluate phi parity of the actual rational differential.
R=PolynomialRing(QQ,'v');v=R.gen();aa=(v**5+10*v**3+9*v)/9;bb=-(v**4+5*v**2)/9;dd=v**5+10*v**3+9*v
assert aa(-v)*dd==aa*dd(-v) and -bb(-v)*dd==bb*dd(-v)
periods=[]
for p in ['campaign-code/theory427/root/prym-even-B54-output-v1.json','campaign-code/theory427/root/prym-even-B43-output-v1.json']:
    box=list(map(QQ,read(p)['primitive_period_rational_box']));periods.append(box)
    assert box[1]<0 and box[2]>0
assert max(b[0] for b in periods)<=min(b[1] for b in periods) and max(b[2] for b in periods)<=min(b[3] for b in periods)
print('C49 exact matrices, saturation and changed-radius overlap PASS',flush=True)
# Reconstruct ALL signed tensor rows by explicit eight group translates in
# the full permutation module, then restrict to first-coordinate-zero slice.
target=read('campaign-code/theory425/root/octic-target-integral-output-v1.json')
norm=read('campaign-code/theory427/root/octic-signed-norm-output-v1.json')
K=matrix(ZZ,300,512,{(i,j):v for i,j,v in target['kernel']['basis_sparse']})
cons=matrix(ZZ,256,512,{(i,j):v for i,j,v in target['constraints']['sparse']})
entries={}
for row,tup in enumerate(product(range(7),repeat=4)):
    for bits in product(range(2),repeat=4):
        p=tuple(7 if bits[i] else tup[i] for i in range(4))
        for shift in range(8):
            translated=tuple((a+shift)%8 for a in p)
            if translated[0]:continue
            col=translated[1]*64+translated[2]*8+translated[3]
            entries[row,col]=entries.get((row,col),0)+(-1)**(sum(bits)+shift)
Nm=matrix(ZZ,2401,512,entries)
assert Nm==matrix(ZZ,2401,512,{(i,j):v for i,j,v in norm['norm_sparse']})
L=matrix(ZZ,300,2401,{(i,j):v for i,j,v in norm['lifts_sparse']})
assert L*Nm==K and K*cons.transpose()==0 and K.rank()==300 and cons.rank()==212
# Changed linear combination; corrupting one preimage fails its exact target.
coef=vector(ZZ,[((j*17+11)%13)-6 for j in range(300)])
assert (coef*L)*Nm==coef*K
bad=vector(ZZ,coef*L);bad[0]+=1;assert bad*Nm!=coef*K
print('All300 independently reconstructed signed norm lifts PASS',flush=True)
# Independent Fermat Jacobian-ring construction and diagonal projector.
Qa=PolynomialRing(QQ,'a');Ka=NumberField(Qa.gen()**4+2,'a');a0=Ka.gen()
Qz=PolynomialRing(Ka,'z');E=Ka.extension(Qz.gen()**2-a0*a0*Qz.gen()-1,'z');z=E.gen();a=E(a0)
P=PolynomialRing(E,names=['x'+str(i) for i in range(6)]);x=P.gens()
f=x[2]**2-a*x[0]*x[3];g=x[5]**2-a*x[1]*x[4]
cf=-sum(x[2]**(6-2*j)*(a*x[0]*x[3])**j for j in range(4));cg=-sum(x[5]**(6-2*j)*(a*x[1]*x[4])**j for j in range(4))
u=x[0]**4+x[3]**4;vv=x[1]**4+x[4]**4
factors=[f,cf,g,cg,u+z*z*vv,u-z*z*vv]
F=sum(s*y**8 for s,y in zip([1,1,-1,1,1,-1],x))
assert sum(factors[2*i]*factors[2*i+1] for i in range(3))==F
red=lambda p:P({e:c for e,c in p.dict().items() if max(e)<=6})
base=red(matrix(P,[[h.derivative(y) for y in x] for h in factors]).determinant())
out=read('campaign-code/theory427/root/octic-projected-ideals-output-v1.json')
polys=[];weights=[];groups={0:0,4:0};fibers={}
for b,d,q,h in product(range(8),repeat=4):
    ch=(2*(q+h)-b-d)%8
    if ch not in groups:continue
    groups[ch]+=1;key=(ch,(b-2*q)%8,(d-2*h)%8);fibers[key]=fibers.get(key,0)+1
assert groups=={0:512,4:512} and len(fibers)==16 and set(fibers.values())=={64}
for row in out['cycle_equations']:
    ex=[int(row['label'] in ['C','D']),0,int(row['label'] in ['B','D']),row['l1'],row['l2'],0]
    p=P({e:c*z**sum(ex[i]*(e[i]+1) for i in range(6)) for e,c in base.dict().items()})
    assert p==P({tuple(e):E(c) for e,c in row['full_primitive_polynomial']})
    ideals=[P(s) for s in row['ideal']]
    transformed=[h.subs({x[i]:z**ex[i]*x[i] for i in range(6)}) for h in factors]
    assert sum(transformed[2*i]*transformed[2*i+1] for i in range(3))==F
    for j,monom in enumerate([x[2]**2,x[5]**2,x[0]**4]):assert ideals[j]==transformed[2*j]/transformed[2*j].monomial_coefficient(monom)
    polys.append(p);weights.append(QQ(row['weight']))
def mat(ps):
    terms=sorted({e for p in ps for e in p.dict()});return matrix(E,[[p.dict().get(e,0) for p in ps] for e in terms])
def Qmat(M):
    rr=[]
    for row in M.rows():
        coords=[list(E(c)) for c in row]
        for j in range(2):
            for k in range(4):rr.append([(list(Ka(cs[j]))+[QQ(0)]*4)[k] if j<len(cs) else 0 for cs in coords])
    return matrix(QQ,rr)
Mc=mat(polys);assert Mc.rank()==36 and Qmat(Mc).rank()==36
projected=[sum(weights[j]*polys[j] for j in range(16*i,16*(i+1))) for i in range(4)]
ann={tuple(n*v%8 for v in [-1,-1,2,2]) for n in [1,3,5,7]}
assert projected[0]==P({e:c for e,c in base.dict().items() if tuple((e[j]+1)%8 for j in [3,4,2,5]) in ann})
tangents=[]
for k in [QQ(1),QQ(2),QQ(-1),QQ(1)/2,QQ(3)]:
    slope=-(1+a*a*k)/(1-a*a*k);q=x[0]**4*x[1]**4+slope*x[3]**4*x[4]**4
    T=Qmat(mat([red(q*p) for p in polys]));rank=T.rank()
    assert rank==14 and T.right_kernel().dimension()==50
    assert red(q*(projected[0]+k*(projected[2]-projected[3])))==0
    assert red(q*(projected[1]+k*(projected[2]+projected[3])))==0
    assert red(q*base)!=0
    tangents.append({'k':str(k),'rational_rank':int(rank),'class_kernel':36-int(rank)})
print('Octic full64 class, rank36, tangent22 including changed k3 PASS',flush=True)
receipt={'status':'PASS-BOUNDED-INDEPENDENT-RECONSTRUCTION','pins':pins,'C49':{'rank':8,'saturation_index':2,'observer_determinant':18,'radical_rank':6,'path_transport_reexecuted':False,'period_quadrature_reexecuted':False},'signed_norm':{'all_basis_lifts_checked':300,'constraints_rank':212,'changed_dense_target':True,'corrupt_lift_rejected':True},'octic':{'presentations_checked':64,'class_rank':36,'tangents':tangents,'scheme_guard':'Monic f,g give free rank4 over four-variable base; nonzero base polynomial u+z^2v is regular; CI degrees2,2,4; degree16 includes scheme multiplicities.'},'runtime_seconds':time.time()-started,'automatic_promotions':0}
(D/'independent-root-output-v1.json').write_text(json.dumps(receipt,indent=2)+'\n')
