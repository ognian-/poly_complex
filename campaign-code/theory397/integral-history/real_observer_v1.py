from pathlib import Path
from fractions import Fraction as Q
import json,math,sys,gzip
sys.set_int_max_str_digits(0)
D=Path(__file__).parent
# Public exact computable-real observers: rationalinterval output and complete branchtrace.
def log_interval(x,N):
 if x<=0:raise ValueError('positiveLogdomain')
 y=(x-1)/(x+1);s=2*sum((y**(2*k+1)/Q(2*k+1)for k in range(N)),Q(0));r=2*abs(y)**(2*N+1)/(Q(2*N+1)*(1-y*y));return s-r,s+r

def exp_interval(x,N):
 if x<0:
  l,u=exp_interval(-x,N);return 1/u,1/l
 if x>=N+2:raise ValueError('Taylorremainder ratio guard')
 s=sum((x**k/Q(math.factorial(k))for k in range(N+1)),Q(0));tail=x**(N+1)/Q(math.factorial(N+1))/(1-x/Q(N+2));return s,s+tail

def marker(x,N):
 l,u=log_interval(x,N);a,b=exp_interval(x*l,N);c,d=exp_interval(x*u,N);return x+a,x+d
rows=[]
for x in[Q(1,2),Q(1),Q(3,2),Q(2)]:
 old=None
 for n in[8,12,16,20]:
  a,b=marker(x,n);assert a<=b
  if old:assert b-a<old[1]-old[0] or a==b
  old=(a,b);rows.append(dict(x=str(x),precision=n,marker='x+x^x',interval=[str(a),str(b)],width=str(b-a),branch='positiveLogandrealexp',retained_input=str(x)))
# Actual branch-selected inverse oftheORIGINALmarker on[1,2]; derivative1+x^x(logx+1)>=2.
a,b=Q(1),Q(2);trace=[]
for k in range(20):
 m=(a+b)/2;n=16
 while True:
  lo,hi=marker(m,n)
  if hi<3:choice='lower';a=m;break
  if lo>3:choice='upper';b=m;break
  n*=2
  if n>512:raise ValueError('bounded comparison undecided')
 trace.append(dict(midpoint=str(m),precision=n,image_interval=[str(lo),str(hi)],dispatch=choice,retained_bracket=[str(a),str(b)]))
assert b-a==Q(1,2**20)
out=dict(schema='Theory397OriginalEMLMarkerRealOutputObserver-v1',tests=[44,53],output_type='computable-realname: nested verifiedrationalenclosures, not a singlefinitewordequaltoatranscendental',exact_marker_inputs=rows,inverse_target='3',inverse_source_branch='x in[1,2], where derivative>=2',inverse_bracket=[str(a),str(b)],full_inverse_dispatch_history=trace,original_marker_retained=True,realization='Everyfinite rationalarithmeticnode can be expandedbythealreadyprovedpartialHash/Huaarithmetic compilerwithitsdenominatorandequalityguards. Theactualcodehere executes rationalintervalarithmetic and retainsallbranchchoices, precisionrequestsandinputaddresses. Itdoesnotcompileexp intoafinitehashvalueor change theoriginalbinarytaginstructiontable.',native_observer='Attach thisallowedexternalreal-outputobserver to a retainednativeinputencoding(x,precision). Nativefullinverse recovers thatinput; theprecision-indexedoutputsequenceisextraobserversemantics, notanascribedprimitive in theoriginaltable.',guard='This inverseisfor theliteralx+x^xmarker onthedeclaredmonotone[1,2]branch. Thewholepositivedomain isnotmonotone andno globalinverseisclaimed. SourceHSI+timespower1lawsdo notautomaticallyincludeLog,Hash,orderdispatchorlimitobservation.',next='Provide a publictypednativeobserverregistration withtheoriginalinstructiontable andquantifiedprecisionresourcebound; thencompare itsretainedfullDAGhistoryunderallowedcomposition.',automatic_promotions=0)
(D/'original-eml-real-observer-v1.json.gz').write_bytes(gzip.compress(json.dumps(out).encode(),mtime=0));print('originalmarkerintervals',len(rows),'inversebisectionsteps',len(trace),flush=True)
