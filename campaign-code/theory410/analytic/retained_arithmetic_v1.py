"""Finite rational log/sqrt execution of retained actual clock prefixes."""
from fractions import Fraction as Q
from pathlib import Path
import json
D=Path(__file__).resolve().parent
def minuslog(u,N=320):
 z=(1-u)/(1+u);s=2*sum((z**(2*k+1)/Q(2*k+1)for k in range(N)),Q(0))
 e=2*z**(2*N+1)/(Q(2*N+1)*(1-z*z));return s,s+e
def sqrtrange(u,N=100):
 lo=Q(0);hi=Q(1)
 for _ in range(N):
  mid=(lo+hi)/2
  if mid*mid<u:lo=mid
  else:hi=mid
 return lo,hi
def power(u,uclock):
 if uclock==2:return u,u
 if uclock==1:return u*u,u*u
 return sqrtrange(u)
rows=[]
for uclock,depth,count in[(1,5,4),(2,6,5),(4,7,6)]:
 low=Q(0);high=Q(0);prodlo=Q(1);prodhi=Q(1);trace=[];den=3**depth
 for i in range(count):
  ks=[(17+31*i+11*j)%(den-20)+10 for j in range(3)]
  ranges=[(Q(k,den),Q(k+1,den))for k in ks]
  ul,uh=ranges[0];vl,vh=ranges[1];wl,wh=ranges[2]
  pl=power(ul,uclock)[0];ph=power(uh,uclock)[1];prodlo*=pl;prodhi*=ph
  evlo=minuslog(vh)[0];evhi=minuslog(vl)[1];ywlo=minuslog(wh)[0];ywhi=minuslog(wl)[1]
  kl=Q(3,4)*evlo/ywhi**2;kh=Q(3,4)*evhi/ywlo**2
  low+=prodlo*kl;high+=prodhi*kh
  trace.append({'jump':i+1,'ternary_prefixes':ks,'uniform_interval_endpoints':[[str(a),str(b)]for a,b in ranges],'prefixes_and_unread_tails_retained':True})
 # Large rationals are unnecessary inpublicreceipt; outward decimalrationalbounds.
 scale=10**12;lo=Q((low*scale)//1,scale);hi=Q(-((-high*scale)//1),scale)
 assert lo<=low<high<=hi
 rows.append({'u':uclock,'depth':depth,'finite_jumps':count,'finite_sum_rational_enclosure':[str(lo),str(hi)],'input_trace':trace,'log_series_terms_per_endpoint':320,'sqrt_bisections_per_endpoint':100 if uclock==4 else 0,'native_status':'finite rational arithmetic execution only; original seven-rule lowering not supplied'})
out={'schema':'Theory410RetainedPrefixArithmetic-v1','automatic_promotions':0,'rows':rows,'proof':'For0<u<1 setz=(1-u)/(1+u). -logu=2sum z^(2k+1)/(2k+1), with positive tail<=2z^(2N+1)/((2N+1)(1-z²)). Monotonicity propagates intervalprefixes through actualK=(3/4)(-logV)/(-logW)^2 and cumulativeU^(2/uclock). At uclock1,2,4 only square,identity or rational square-root bisection isneeded.','initialization':'Every disjoint triple uses inherited407 addressing aftertheactual20/81conditioning; prefixlabels andallunreadtailsremain. This is notresamplingorindependentclockreplacement.','CIR_handoff':'The same rationalenclosure discipline applies to409Gaussianbrackets; retain extreme prefixes andsamepath stoppedclock. Newlog/powerinstructiontrace is finite andexplicit; seven-rule state-machine andvariable-loop costs still need peer lowering.','hostile_controls':[{'input':'uniformprefixincludes0or1','reject':'finite-log endpointguard fails; retain unresolvedtail'},{'input':'uclock3','reject':'square-root-onlykerneldoesnotimplementcube-root powers'},{'input':'clock independent ofconditionedCIRpath','reject':'physicalsamepath semantics changed'}],'guards':['Finitejump sum differsfromthefulloriginalclock; inheritedfractionalresidual and365TV GEMbounds have differentcouplings andmust notbeinterchanged.','Three actual finiteprefixrequests are computational instances; no global native law compilation.','Variable precisionandunboundedloop semanticsremain.'],'native_composable':False}
(D/'retained-arithmetic-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS3finite rationalretainedclockprefixcomputations')
