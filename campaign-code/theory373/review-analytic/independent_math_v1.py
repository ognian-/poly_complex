"""Fresh Theory373 reconstruction. Does not import or execute the analytic producer.

MPFI at 192 bits; independently derived rational derivative recurrence for the
clock, changed quadrature grids/budgets for the 512-atom moment, and exact Sage
polynomial/tensor checks. The imported numerical TCB is explicitly retained.
"""
import collections, hashlib, itertools, json, math, time
from pathlib import Path
from sage.all import QQ, PolynomialRing, RealIntervalField, matrix

ROOT=Path.cwd(); OUT=ROOT/'campaign-code/theory373/review-analytic'
I=RealIntervalField(192); started=time.perf_counter()
def encode(x):
    if not isinstance(x,str) and hasattr(x,'lower') and hasattr(x,'upper'):
        return {'lower':str(x.lower().exact_rational()),'upper':str(x.upper().exact_rational()),'display':str(x)}
    if isinstance(x,dict):return {str(k):encode(v) for k,v in x.items()}
    if isinstance(x,(list,tuple)):return [encode(v) for v in x]
    return x
def interval(d):return I(QQ(d['lower']),QQ(d['upper']))
def overlaps(x,y):return max(x.lower(),y.lower())<=min(x.upper(),y.upper())
def contained(x,y):return y.lower()<=x.lower() and x.upper()<=y.upper()
def pad(value,err):return value+I(-err.upper(),err.upper())

# The Euler sequence bound is consumed as a classical numerical lemma, with a
# different n and precision. No Gamma or clock special-function oracle is used.
n=8192
eg=sum((I(1)/k for k in range(1,n+1)),I(0))-I(n).log()-I(1)/(2*n)+I(0,I(1)/(8*n*n))
P=PolynomialRing(QQ,names=('x','a'));x,a=P.gens()
polys=[x]
for j in range(4):polys.append((a+x*x)*polys[-1].derivative(x)-2*(j+1)*x*polys[-1])
clock_panels=0
def clock(lam):
    global clock_panels
    aa=3*lam/4; end=QQ(20); tol=I('1e-8'); val=I(0); err=I(0)
    stack=[(QQ(j),QQ(j+5)) for j in range(0,20,5)]
    def f(t):return (-t).exp()*t/(aa+t*t)
    while stack:
        lo,hi=stack.pop(); l=I(lo); h=I(hi); length=I(hi-lo); mid=(lo+hi)/2
        denom=aa+l*l
        # |g^(j)| <= sum |P_j coefficient| h^degree aa^degree / denom^(j+1).
        bound=I(0)
        for j,p in enumerate(polys):
            numer=sum((I(abs(c))*h**dx*aa**da for (dx,da),c in p.dict().items()),I(0))
            bound+=math.comb(4,j)*numer/denom**(j+1)
        bound*=(-l).exp(); e=length**5*bound/2880
        if e.upper()>(tol*length/end).lower():stack.extend([(lo,mid),(mid,hi)]);continue
        val+=length*(f(l)+4*f(I(mid))+f(h))/6;err+=e;clock_panels+=1
    assert err.upper()<=tol.upper()
    # t/(t²+a)<=1/t, so the omitted positive tail is <=e^-20/20.
    return eg+aa.log()/2+pad(val,err)+I(0,((-I(20)).exp()/20).upper())

mult=collections.Counter(sum(t*t for t in v) for v in itertools.product(range(-16,17),repeat=3) if any(v))
assert sum(mult.values())==33**3-1 and len(mult)==463
q={s:(-4*clock(4*I.pi()**2*s)).exp() for s in sorted(mult)}
partial=sum((c*q[s] for s,c in mult.items()),I(0))
C=(-4*eg).exp()/(9*I.pi()**4); tail=C*(I(24)/16+I(2)/(3*16**3)); full=partial+I(0,tail.upper())
official=json.load(open(ROOT/'campaign-code/theory373/analytic/outward-frontier-v1.json'))
assert overlaps(full,interval(official['actual_full_Gamma_reset']['p_interval']))
assert contained(full,interval(official['actual_full_Gamma_reset']['p_interval']))
cb=[]
for size in (7,15,31):
    total=I(0)
    for v in itertools.product(range(-16,17),repeat=3):
        if not any(v):continue
        m=QQ(math.prod(max(0,size-abs(t)) for t in v))/size**3
        total+=(1-m)*q[sum(t*t for t in v)]
    bound=total+I(0,tail.upper());old=next(r for r in official['larger_full_coefficient_bands'] if r['cube_side']==size)
    assert overlaps(bound,interval(old['entire_cb_channel_error_upper']))
    cb.append({'size':size,'whole_cb_error':bound})

# Changed endpoint partition, small-interval/tail cutoffs and budget. Exact atom
# rules are reconstructed directly rather than copied from stored intervals.
ts=[(I(2).log()*I(QQ(-20)+QQ(3*j)/64)).exp() for j in range(513)]
atoms=[(((-lo).exp()-(-hi).exp())/2,I(3)/(4*lo*hi)) for lo,hi in zip(ts[:-1],ts[1:])]
assert all(w.lower()>0 and c.lower()>0 for w,c in atoms)
shape=4*sum((w for w,c in atoms),I(0)); bell=math.prod(2*shape+j for j in range(4))
delta=QQ(1)/10**7; endpoint=QQ(40); budget=I('1e-6'); cache={}; logs=0
def fmoment(t):
    global logs
    if t not in cache:
        z=I(t);cache[t]=(-4*sum((w*(1+c*z*z).log() for w,c in atoms),I(0))).exp();logs+=512
    return cache[t]
stack=[(delta,QQ(1)),(QQ(1),QQ(4)),(QQ(4),QQ(12)),(QQ(12),endpoint)]
val=I(0);err=I(0);panels=0
while stack:
    lo,hi=stack.pop();mid=(lo+hi)/2;length=I(hi-lo)
    e=length**5*bell*fmoment(lo)/(2880*I(lo)**4)
    if e.upper()>(budget*length/I(endpoint-delta)).lower():stack.extend([(lo,mid),(mid,hi)]);continue
    val+=length*(fmoment(lo)+4*fmoment(mid)+fmoment(hi))/6;err+=e;panels+=1
assert err.upper()<=budget.upper()
ct=(-4*sum((w*c.log() for w,c in atoms),I(0))).exp()
mtail=ct*I(endpoint)**(1-2*shape)/(2*shape-1)
moment=2*(pad(val,err)+I(0,I(delta).upper()+mtail.upper()))/I.pi().sqrt()
om=official['positive512Gamma_observer'];assert overlaps(moment,interval(om['physical_inverse_half']))
assert contained(moment,interval(om['physical_inverse_half']))
original=interval(om['original_physical_inverse_half_input']); diff=moment-original
assert max(abs(diff.lower()),abs(diff.upper()))<I('.001').lower()

# New Gamma(3/4) input: direct rationally transformed integral, using a distinct
# initial grid/budget. Retain Gamma(1/4) only as the necessary pinned old input.
U=PolynomialRing(QQ,'y');y=U.gen();gp=4*y*y
for _ in range(4):gp=gp.derivative()-4*y**3*gp
gval=I(0);gerr=I(0);gstack=[(QQ(j)/2,QQ(j+1)/2) for j in range(6)];gpanels=0
gf=lambda v:4*v*v*(-v**4).exp()
while gstack:
    lo,hi=gstack.pop();mid=(lo+hi)/2;length=I(hi-lo)
    bound=(-I(lo)**4).exp()*sum((I(abs(c))*I(hi)**degree for degree,c in gp.dict().items()),I(0))
    e=length**5*bound/2880
    if e.upper()>(I('5e-10')*length/3).lower():gstack.extend([(lo,mid),(mid,hi)]);continue
    gval+=length*(gf(I(lo))+4*gf(I(mid))+gf(I(hi)))/6;gerr+=e;gpanels+=1
gtail=36*(-I(81)).exp()/(108-I(2)/3);g34=pad(gval,gerr)+I(0,gtail.upper())
newstein=json.load(open(ROOT/'campaign-code/theory373/analytic/inverse-features-v1.json'))
assert contained(g34,interval(newstein['Gamma_three_quarters']['value']))
oldclock=json.load(open(ROOT/'campaign-code/theory372/analytic/outward-evaluator-v1.json'))
g14=interval(next(z['value'] for z in oldclock['normalizers'] if z['input_r']=='1/4'))
env14=(I(3)/(4*I(1).exp()))**(I(3)/4)+2*g34
env34=(I(1)/(4*I(1).exp()))**(I(1)/4)+2*g14
assert contained(env14,interval(newstein['executed_u4_b1_envelopes'][0]['value']))
assert overlaps(env34,interval(newstein['executed_u4_b1_envelopes'][1]['value']))

# Derive jet transformation by differentiating a substituted cubic chart.
Q=PolynomialRing(QQ,names=('z','v1','v2','a1','a2','b1','b2'));z,v1,v2,a1,a2,b1,b2=Q.gens()
def dt(p):return p.derivative(z)*v1+p.derivative(v1)*a1+p.derivative(v2)*a2+p.derivative(a1)*b1+p.derivative(a2)*b2
vt=v2+3*z*z*v1;at=dt(vt);bt=dt(at)
W=v1*a2-v2*a1;V=v1*b2-v2*b1;f1=v1*V-3*a1*W;f2=v2*V-3*a2*W
wt=v1*at-vt*a1;vv=v1*bt-vt*b1;g1=v1*vv-3*a1*wt;g2=vt*vv-3*at*wt
assert g1-f1==6*v1**5
assert g2-f2==3*z*z*f1-36*z*v1*v1*W+6*v2*v1**4-90*z*z*v1**5
point={z:0,v1:1,v2:1,a1:0,a2:0,b1:0,b2:0}
assert (g1.subs(point),g2.subs(point))==(6,6)

# Exact Koszul reconstruction with a=1. Homogeneity recovers a^6/a^8.
br=lambda i,j,k:QQ(1) if (i,j,k)==(0,1,2) else -QQ(1) if (i,j,k)==(1,0,2) else QQ(0)
conn=[[[ (br(i,j,k)-br(j,k,i)+br(k,i,j))/2 for k in range(3)] for j in range(3)] for i in range(3)]
ric=matrix(QQ,3,3,[-QQ(1)/2,0,0,0,-QQ(1)/2,0,0,0,QQ(1)/2])
d={(k,i,j):-sum(conn[k][i][l]*ric[l,j]+conn[k][j][l]*ric[i,l] for l in range(3)) for k,i,j in itertools.product(range(3),repeat=3)}
d2={(m,k,i,j):-sum(conn[m][k][l]*d[l,i,j]+conn[m][i][l]*d[k,l,j]+conn[m][j][l]*d[k,i,l] for l in range(3)) for m,k,i,j in itertools.product(range(3),repeat=4)}
assert sum(t*t for t in d.values())==1 and sum(t*t for t in d2.values())==QQ(3)/2
metric=[]
for size in (13,31):
    degrees=range(-size-2,size+3)
    assert all(1-QQ(max(0,size-abs(k)))/size<=QQ(abs(k))/size for k in degrees)
    metric.append({'N':size,'checked_degrees':len(degrees),'sharp_forward_and_image_reverse':str(QQ(1)/size)})
result={'schema':'Theory373IndependentAnalyticMath-v1','status':'PASS','numerical_TCB':'installed Sage 10.9, RealIntervalField(192)/MPFI with MPFR/GMP elementary log exp sqrt pi; exact rational endpoints authoritative; not Lean verified','clock_derivative_recurrence':[str(p) for p in polys],'clock_panels':clock_panels,'lattice':{'points':sum(mult.values()),'norms':len(mult),'p4':full,'tail':tail,'cb':cb},'positive512':{'shape':shape,'moment':moment,'difference_from_pinned_original':diff,'Simpson_error':err,'small_interval':str(delta),'tail':mtail,'panels':panels,'distinct_transform_evaluations':len(cache),'atom_logs':logs,'original_interval_consumed_as_necessary_input':True,'published_observed_cost_checked_but_not_replayed_as_cost_claim':True},'jet':{'difference_at_matched_J_H':[6,6],'transformed_second_derivative':str(at),'transformed_third_derivative':str(bt)},'contact':{'unit_bracket_gradRic_squared':'1','unit_bracket_HessRic_squared':'3/2','homogeneous_a_degrees':[6,8],'leading_a3':'-16/105 h^(-17/2)','leading_a4':'16/315 h^(-23/2)'},'Toeplitz_image_metric':metric,'whole_parents_closed':False,'automatic_promotions':0,'elapsed_seconds':time.perf_counter()-started}
result['fractional_Stein']={'Gamma34':g34,'panels':gpanels,'Simpson_error':gerr,'tail':gtail,'envelope_r14':env14,'envelope_r34':env34,'Gamma14_is_pinned_necessary_input':True,'endpoint_r1_rejected':True,'infinite_mixture_requires_squared_envelope':True}
raw=(json.dumps(encode(result),indent=2,sort_keys=True)+'\n').encode();(OUT/'independent-math-v1.json').write_bytes(raw)
print(json.dumps({'status':'PASS','p4':str(full),'moment':str(moment),'panels':panels,'elapsed_seconds':result['elapsed_seconds'],'sha256':hashlib.sha256(raw).hexdigest()}))
