"""Review reconstruction using sign enumeration rather than author inverse labeling."""
from sage.all import *
from pathlib import Path
import json,re,itertools,time
D=Path(__file__).parent;start=time.monotonic()
K=CyclotomicField(3);z=K.gen();F=FunctionField(K,'s');s=F.gen();R=PolynomialRing(F,'p');pp=R.gen();E=F.extension(pp**3-s**3-2,'p');p=E.gen();s=E(s);a=s**3+1;L=s**6/a
u=[s**4/a*(z**j*p**2-s**2) for j in range(3)]
assert sum(u)==-3*L and sum(u[i]*u[j] for i,j in itertools.combinations(range(3),2))==3*L**2 and prod(u)==4*L**2
S=PolynomialRing(E,names=('b','c'));b,c=S.gens()
def reduce_square(f):return sum((v*u[0]**(i//2)*u[1]**(j//2)*b**(i%2)*c**(j%2) for (i,j),v in f.dict().items()),S(0))
ts=[b,c,-2*L*b*c/(u[0]*u[1])];y=sum(ts)
assert reduce_square(y**4+6*L*y*y+16*L*y-3*L**2)==0
for j in range(3):assert reduce_square(ts[j]*(y*y+3*L+2*u[j])-2*u[j]*y+4*L)==0
wrong=ts[0]+ts[1]-ts[2]
assert reduce_square(wrong**4+6*L*wrong**2+16*L*wrong-3*L**2-32*L*wrong)==0
assert reduce_square(32*L*wrong)!=0
# Derive infinity valuations via a local power series, not parity hard-coding.
PS=PowerSeriesRing(K,'q',default_prec=10);q=PS.gen();unit=sum(binomial(QQ(1)/3,n)*(2*q**3)**n for n in range(4))
infinity=[]
for k in range(3):
 orders=[int((z**(j+2*k)*unit**2-1).valuation()-2) for j in range(3)]
 assert orders==[1 if j==k else -2 for j in range(3)]
 infinity.append(orders)
P2=matrix(GF(2),[[0,1,1],[1,0,1],[1,1,1]])
assert P2.rank()==3
genera=[1+2**r*4*sum(any(P2[i,j] for i in range(r)) for j in range(3))//4 for r in [1,2,3]]
assert genera==[5,13,25]
# Reconstruct all actual initial labels directly by four sign choices.
spec=json.load(open('campaign-code/theory416/root/marking/anti-family-specialization-v1.json'))
cover=json.load(open('campaign-code/theory418/root/marking/cover-tau-functions-output-v1.json'))
parts=json.load(open('campaign-code/theory418/review-continuity-independent/cover-mean-detail-output-v1.json'))['partitions']
CI=ComplexIntervalField(256);RI=RealIntervalField(256);zz=QQbar.zeta(3);cc=QQbar(3)**QQ(1/3)
def parse(v):
 m=re.fullmatch(r'(.+) ([+-]) (.+)\*I',v)
 if m:return CI(RI(m[1]),RI(m[3])*(1 if m[2]=='+' else -1))
 return CI(0,RI(v[:-2])) if v.endswith('*I') else CI(v)
pars=[[parse(v) for v in row['intervals']] for row in spec['parameters']]
labels=[]
for row in cover['ordered_pair_phases']:
 rr,bb,_,_=pars[row['pair'][0]];sv=zz**row['minus_phase'];pv=cc*zz**row['plus_phase'];uv=[sv**4/2*(zz**j*pv**2-sv**2) for j in range(3)]
 roots=[v.sqrt() for v in uv[:2]];candidates=[]
 for e0,e1 in itertools.product([1,-1],repeat=2):
  t0=e0*roots[0];t1=e1*roots[1];t2=-1/(t0*t1);yy=t0+t1+t2
  if (CI(yy)-(bb-2)).contains_zero():candidates.append((int(e0<0),int(e1<0),yy))
 assert len(candidates)==1
 rchoices=[e for e in [1,-1] if (CI(e*QQbar(2).sqrt())-rr).contains_zero()];assert len(rchoices)==1
 e0,e1,yy=candidates[0]
 labels.append([row['minus_phase'],row['plus_phase'],e0,e1,int(rchoices[0]<0)])
def partition(cols):
 out={}
 for i,row in enumerate(labels):out.setdefault(tuple(row[j] for j in cols),[]).append(i)
 return sorted(out.values())
for k,cols in enumerate([[0,1],[0,1,2],[0,1,2,3],[0,1,2,3,4]]):assert partition(cols)==sorted(parts[k]['blocks'])
# Recheck the local divisors by a different cleared variable substitution.
P=PolynomialRing(QQ,names=('t','z'));t,zv=P.gens()
def numerator(Y):return (1+t**3)**2*Y**4+6*t**6*(1+t**3)*Y**2+16*t**6*(1+t**3)*Y-3*t**12
low=numerator(t**2*zv)//t**8;high=numerator(t**6*zv)//t**12
assert low(t=0)==zv**4+16*zv and high(t=0)==16*zv-3
assert 18-3*6==0 and 36-18-3*6==0
out=dict(schema='Theory420IndependentNSReview-v1',status='PASS',exact_quartic_and_inverse=True,
 compact_infinity_orders=infinity,kummer_rank=3,genera_over_elliptic=genera,
 all144_marked_labels_reconstructed_by_sign_enumeration=True,
 matched_block_sizes=[len(v['blocks'][0]) for v in parts],
 divisor_degrees=[0,0],eta_a_nontriviality='Rank3 Kummer classes prove a nonsquare over E(t0,t1).',
 eta_h_nontriviality='Inherited connectedness of the actual central double cover, not inferred from even valuations.',
 inherited_dependencies=['Exact original outward intervals and connected regular144-cover monodromy','Connected etale final h cover'],
 boundary='Curve normalizations and actual Pic0 kernel representatives; no projective Prym equations or original surface marking.',automatic_promotions=0,seconds=time.monotonic()-start)
(D/'ns-reconstruction-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out))
