"""Rational enclosures for an actual stopped-block Gamma(1) primitive."""
from pathlib import Path
from fractions import Fraction as Q
import json,itertools,math
D=Path(__file__).parent
def log_interval(x,terms=24):
 if not isinstance(x,Q) or x<=0:raise ValueError('positive rational required')
 scale=0
 while x<1:x*=2;scale-=1
 while x>=2:x/=2;scale+=1
 def core(y):
  t=(y-1)/(y+1);v=2*sum(t**(2*j+1)/Q(2*j+1)for j in range(terms));tail=2*t**(2*terms+1)/(Q(2*terms+1)*(1-t*t));return(v,v+tail)
 lo,hi=core(x);a,b=core(Q(2))
 return(lo+scale*(a if scale>=0 else b),hi+scale*(b if scale>=0 else a))
def gamma_integer(blocks,digits,terms=24):
 if type(digits)is not int or not 1<=digits<=20:raise ValueError('digits1..20')
 if not isinstance(blocks,list) or not 1<=len(blocks)<=8:raise ValueError('one through eight independent blocks')
 n=3**digits;lo=Q(0);hi=Q(0)
 for b in blocks:
  if type(b)is not int or not 0<=b<n:raise ValueError('ternary block outside retained range')
  a,c=log_interval(Q(2*b+1,2*n),terms);lo-=c;hi-=a
 return lo,hi
rows=[]
for digits,blocks in [(2,[0]),(3,[4,13]),(4,[1,31,79]),(5,[0,121,242,17])]:
 lo,hi=gamma_integer(blocks,digits);n=3**digits;_,logupper=log_interval(Q(2*n));bound=len(blocks)*logupper/n
 assert lo>0 and hi-lo<Q(1,10**15)
 rows.append({'ternary_digits_per_stream':digits,'integer_shape':len(blocks),'retained_blocks':blocks,'output_interval':[str(lo),str(hi)],'W1_bound_to_true_integer_Gamma':str(bound),'used_digits':digits*len(blocks),'maximum_block_value':n-1})
host=[]
for digits,blocks in [(0,[0]),(2,[9]),(3,[-1]),(2,[True]),(2,[])]:
 try:gamma_integer(blocks,digits);raise AssertionError('hostile accepted')
 except ValueError as e:host.append({'digits':digits,'blocks':blocks,'rejected':str(e)})
# Two-stage block addition/restart law, unlike398singlecarry marginal.
trans=[]
for n in [3,9,27]:
 hist={}
 for a,b,c in itertools.product(range(n),repeat=3):
  c1,r1=divmod(a+b,n);c2,r2=divmod(r1+c,n)
  assert a+b+c==r2+n*(c1+c2)
  hist[(r2,c1,c2)]=hist.get((r2,c1,c2),0)+1
 assert all(sum(v for(r,c1,c2),v in hist.items()if r==x)==n*n for x in range(n))
 # Incomingcarry is not extra independent randomness. Keep bothcarrytags.
 trans.append({'modulus':n,'triple_inputs':n**3,'output_cells':len(hist),'doublecarry_mass':str(Q(sum(v for(r,c1,c2),v in hist.items()if c1==c2==1),n**3)),'sum_recovery_exact':True})
out={'schema':'Theory399NativeStoppedGammaAndRestart-v1','tests':[8,11,14,30,49,65],'producer':'Existing actual stopped ternary native tape, graphlabels andtau retained; changed arithmetic consumes disjoint later blocks. Integral lane owns native transition execution.',
 'quantile':'ForN=3^m, U_N=(k+1/2)/N andX_N=-log U_N. gamma_integer sums disjoint streams for integerGamma shape. Rational logarithms use binaryrange reduction and artanh positive series with explicit remainder.',
 'coupling_bound':'With genuine uniformU andk=floor(NU), first cell integrated error is(log2)/N; latercell errors sum atmost(logN)/N. ThereforeW1(X_N,Exp1)<=log(2N)/N, andintegerGamma(k) sum error<=klog(2N)/N plus returned numericalwidth.',
 'finite_native_guard':'A deterministicfiniteoutput remainsatomic and has totalvariationdistance1 from anydiffuseGamma law. The rationalenclosure evaluator is separatelycallable; parsing a retainedinteger is not native logarithm code or a physicalclock.',
 'shared_streams':'If onegamma numerator is used twice, retain the same blockandinterval inboth outputs. Independence applies onlytodisjointpoststop primitive streams; denominatorbounds are necessary before quotient error propagation.',
 'original_law_attempt':'The actual timefiveThorin transform is not(1+c)^-k: its rightMellin boundary5/2 andinfinitefirstmoment excludeintegerGamma identification. This newprimitive supplies sourceexponentials andintegerGamma only. Original inverseCDF/density bounds andfractional-small-shape DAG remain a specific registeredproducer debt.',
 'derivative_tail':'For the originaldampedsourcechart, bounded-Lipschitz tests can consumetheW1primitive error; derivatives involving exponentialauxiliaryE acquire their actual boundedderivative constant. The alreadyproved originaltheta derivative-tail envelope stays separate and doesnotidentifyX_N with the originalThorinX.',
 'changed_valid':rows,'hostile':host,'two_stage_carry':trans,'physical_observation_test':'For the originalstripdensityrho=1+x andfixedforce(0,x), subtract two initializedshears with identicalinitialandcompatiblehomogeneousboundary data. Half time derivative integralrho|w|²=-integralrho|wx|², so w=0. The398nonautonomoussameforceshear cannotmeet those identicalinitial/boundarydata. Higherdimensionalorchangedboundary observers remaineligible.',
 'automatic_promotions':0,'native_composition':False}
(D/'native-gamma-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('changedGamma',len(rows),'hostiles',len(host),'carry',trans)
