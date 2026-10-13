"""Independent reconstruction of saved analytic certificates; no authority mutation."""
from pathlib import Path
from hashlib import sha256
import json, math, importlib.util
from sage.all import QQ, RealIntervalField, RealBallField, ComplexBallField, matrix, vector, AA

ROOT=Path(__file__).resolve().parents[3]
D=Path(__file__).parent
A=ROOT/'campaign-code/theory397/analytic'
I=RealIntervalField(240); B=RealBallField(768); C=ComplexBallField(768)
def enc(x):
    x=I(x); return [str(x.lower().exact_rational()),str(x.upper().exact_rational())]
def pin(p):
    b=p.read_bytes(); return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def load(name): return json.loads((A/name).read_text())

# Rebuild asymptotic coefficients without importing the primary calculator.
bs=[QQ(0)]+[(-1)**(k+1)*QQ(4)**k*math.factorial(2*k)/(QQ(3)**k*2*k) for k in range(1,7)]
es=[QQ(1)]
for k in range(1,7): es.append(-5*sum(j*bs[j]*es[k-j] for j in range(1,k+1))/k)
mom=[(-1)**k*es[k]*math.factorial(k)/(math.prod(QQ(3)+j for j in range(k))*math.prod(QQ(5)/2+j for j in range(k))) for k in range(1,7)]
data=load('five-residue-output-v1.json'); assert list(map(str,mom))==data['literal_tilted_moments']
c0=I(B.euler_constant()+B(QQ(3)/4).log()/2)
T=2*(5*c0).exp()/I.pi().sqrt()
powers=list(map(QQ,[1,2,3,4]))+[-QQ(5)/2,-QQ(3)/2]
def coords(x): return list(x[:3])+[I(20)], [x[3],x[4],1-x[3]-x[4]-x[5],x[5]]
def jacobian(x):
    z,w=coords(x)
    return matrix(I,6,6,lambda i,j: powers[i]*w[j]*z[j]**(powers[i]-1) if j<3 else z[[0,1,3][j-3]]**powers[i]-z[2]**powers[i])
maxq=QQ(0); maxself=QQ(0); fifth=None; p2family=None; previous=None
for row in data['parameter_cells']:
    p=I(*map(QQ,row['p1_cell'])); center=vector(I,map(QQ,row['center'])); rad=list(map(QQ,row['radii']))
    if previous is not None: assert previous==QQ(row['p1_cell'][0])
    previous=QQ(row['p1_cell'][1])
    box=vector(I,[center[j]+I(-rad[j],rad[j]) for j in range(6)])
    zz,ww=coords(box); assert all(x.lower()>0 for x in zz+ww)
    mid=jacobian(center)
    pre=matrix(QQ,6,6,[x.center().exact_rational() for x in mid.list()]).inverse().change_ring(I)
    z,w=coords(center)
    targets=[I(q) for q in mom[:4]]+[T,3*T*p]
    f=vector(I,[sum(wj*zj**q for zj,wj in zip(z,w))-target for q,target in zip(powers,targets)])
    err=pre*f; defect=matrix.identity(I,6)-pre*jacobian(box)
    q=max(sum(abs(defect[i,j]).upper()*rad[j]/rad[i] for j in range(6)) for i in range(6))
    inward=max(abs(err[i]).upper()/rad[i]+q for i in range(6))
    assert q<QQ(1)/2 and inward<1
    maxq=max(maxq,QQ(q));maxself=max(maxself,QQ(inward))
    m5=sum(wj*zj**5 for zj,wj in zip(zz,ww)); pp=sum(wj*zj**(-QQ(1)/2) for zj,wj in zip(zz,ww))/T
    fifth=m5 if fifth is None else fifth.union(m5); p2family=pp if p2family is None else p2family.union(pp)
assert not fifth.overlaps(I(mom[4]))
old=json.loads((ROOT/'campaign-code/theory393/analytic/thorin-output-v1.json').read_text())
assert data['parameter_cells'][0]['p1_cell'][0]==old['original_regular_moment'][0]
assert data['parameter_cells'][-1]['p1_cell'][1]==old['original_regular_moment'][1]

# Independent log-grid (4000 cells instead of 5200), with its own rigorous error.
h=QQ(1)/80; total=B(0)
for n in range(-1120,2880):
    t=B(QQ(2*n+1)/160); c=t.exp(); z=C(0,1)*(3*c/4).sqrt()
    rr=(z.exp()*z.exp_integral_e(1)).real()
    total+=h*(2*t-5*(B.euler_constant()+B(QQ(3)/4).log()/2+t/2+rr)).exp()
bound=total*QQ(37)/8*h*h/24*(B(h)).exp()+B(-28).exp()/2+2*(-5*B(c0)-18).exp()
actual=I(total.add_error(bound)); print('Independent p2',actual,'family',p2family,'bound',bound,flush=True); assert actual.lower()>p2family.upper()

# Compare changed direct-spectrum and expansion cases, then independent
# symmetric continuation limits at removable points (display is not proof).
zp=ROOT/'campaign-code/theory397/root/af_zeta_extension_v1.py'
spec=importlib.util.spec_from_file_location('reviewed_zeta',zp); zz=importlib.util.module_from_spec(spec);spec.loader.exec_module(zz)
zrows=[]
for sr,si in [(QQ(11)/4,QQ(3)/2),(QQ(7)/2,-QQ(5)/4),(QQ(5)/2,QQ(0))]:
    one=zz.evaluate(zz.request(sr,si)); two=zz.evaluate(zz.request(sr,si,'direct-spectrum'))
    assert all(I(*map(QQ,one[k])).overlaps(I(*map(QQ,two[k]))) for k in ['real_interval','imag_interval'])
    zrows.append(dict(argument=[str(sr),str(si)],expansion=one,direct=two))
rem=[]
for m in range(9):
    out=zz.evaluate(zz.request(-m)); delta=QQ(6)/5
    value=C(314568*4**m)
    for u,mult in [(QQ(26)/5,3),(QQ(46)/5,32)]:
        ordinary=sum(QQ((-1)**j*math.comb(m,j))*delta**j*u**(m-j)/(1-QQ(6)**(m+2-j)) for j in range(m+1))
        correction=C((-1)**m*delta**(m+2)/((m+1)*(m+2)*u*u))/C(6).log()
        value+=419004*mult*(ordinary+correction)
    assert I(value.real()).overlaps(I(*map(QQ,out['real_interval'])))
    rem.append(dict(m=m,independent=enc(value.real()),service=out))

# Changed complete binary words reconstruct the cycle potential bound.
r=AA(1609).sqrt(); lam=(67+r)/150; q=matrix(AA,[[QQ(8)/15,QQ(4)/15],[QQ(6)/25,QQ(9)/25]])
vec=(q-(67-r)/150*matrix.identity(AA,2))*vector(AA,[1,1])
P=matrix(AA,2,2,lambda i,j:q[i,j]*vec[j]/(lam*vec[i])); gamma=(P[0,1]*P[1,0]).sqrt()
hv=[AA(1),(P[1,0]/P[0,1]).sqrt()]; assert all(P[i,j]*hv[j]/hv[i]>=gamma for i in range(2) for j in range(2))
k=(67-r)/(67+r); assert k**31<(P[0,1]*P[1,0])**20
cycle=dict(gamma=enc(gamma),kappa=enc(k),strict_decay=enc(k**31/(P[0,1]*P[1,0])**20))

out=dict(schema='Theory397AnalyticIndependentReconstruction-v1',status='PASS',automatic_promotions=0,
    law=dict(cells=len(data['parameter_cells']),moments=list(map(str,mom)),max_contraction=str(maxq),max_selfmap_ratio=str(maxself),fifth_range=enc(fifth),family_p2=enc(p2family),original_p2_independent_grid=enc(actual),regular_cells=4000,sixth_and_regular_rejections=True),
    zeta=dict(changed_overlap=zrows,removable_points=rem,direct_tail_proof='For sigma>=5/2, lambda_a>=4*6^n and lambda_c>=8*6^n. Bound their negative powers by (1/16,1/64)*2^-n, since 6^-1/2<1/2. Summing n>=N gives exactly the service rational majorant.'),
    cycle=cycle,inputs=[pin(A/'five-residue-output-v1.json'),pin(A/'regular-moment-output-v1.json'),pin(zp)])
(D/'reconstruction-v1.json').write_text(json.dumps(out,indent=2,sort_keys=True)+'\n')
print('PASS: all 2400 contraction cells; independent 4000-cell regular p2; 3 changed two-producer zeta overlaps; 9 removable values; exact cycle bound',flush=True)
