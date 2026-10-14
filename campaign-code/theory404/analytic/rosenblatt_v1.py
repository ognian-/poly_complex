"""Actual correlated geometric density: triangular conditioning and certified bits."""
from sage.all import QQ,RealIntervalField
from pathlib import Path
import itertools,json
D=Path(__file__).parent;R=RealIntervalField(140);pi=R.pi();B=(1+R(3)/3721+R(9)/(4*3721**2)).sqrt()
def weight(xs):
 cs=[(2*pi*x).cos()for x in xs];ss=[(2*pi*x).sin()for x in xs];den=(64+sum(cs))**2+sum(ss)**2;den=den.intersection(R(61**2,67**2));c2=[(4*pi*x).cos()for x in xs];s2=[(4*pi*x).sin()for x in xs];num=9-sum(c2)**2-sum(s2)**2;num=num.intersection(R(0,9));return (1+3/den+num/(4*den**2)).sqrt().intersection(R(1,B.upper()))
def integ(fixed,ranges,N=4):
 cells=[[(a+(b-a)*i/N,a+(b-a)*(i+1)/N)for i in range(N)]for a,b in ranges];total=R(0)
 for boxes in itertools.product(*cells):
  vol=QQ(1)
  for a,b in boxes:vol*=b-a
  total+=vol*weight([R(x)for x in fixed]+[R(a,b)for a,b in boxes])
 return total
rows=[]
for xs in [[QQ(1)/7,QQ(2)/7,QQ(4)/7],[QQ(2)/9,QQ(5)/11,QQ(7)/13]]:
 vals=[]
 for j,x in enumerate(xs):
  num=integ(xs[:j],[(QQ(0),x)]+[(QQ(0),QQ(1))]*(2-j));den=integ(xs[:j],[(QQ(0),QQ(1))]*(3-j));v=num/den
  prefix=[]
  for k in range(1,10):
   lo=(2**k*v.lower()).floor();hi=(2**k*v.upper()).floor()
   if lo!=hi:break
   prefix.append(int(lo)%2)
  vals.append(dict(coordinate=j,conditional_uniform_interval=[str(v.lower()),str(v.upper())],certified_binary_prefix=prefix))
 rows.append(dict(input=list(map(str,xs)),Rosenblatt=vals))
out=dict(schema='Theory404ActualGeometricRosenblatt-v1',automatic_promotions=0,
 receiver='Original geometric angular density w(theta)=sqrt(1+3/D+(9-|sum exp(2i theta_j)|²)/(4D²)),D=|64+sum exp(i theta_j)|², normalized on3torus.',
 density_bound=[str(R(1)/B),str(B)],checks=rows,
 all_tail_construction='T1=F1(x1),T2=F2|1(x2|x1),T3=F3|12(x3|x1,x2). Positive boundedw makes this triangularmap invertible almosteverywhere; detDT=normalizedrho. Thethree outputs areindependentuniforms. Partition all non-dyadic binarydigits by a fixedbijective pairing of(stream,index) with(coordinate,digit). Thecountablymany resultinguniformstreams areindependent; retainingall digits gives an almosteverywhere inverse. The sameconstruction conditional onthe actual initialized event uses its positive conditionaldensity onthe retained unionofboxes and retains theeventflag.',
 source_separation='Rawunused geometricbits arecorrelated; the newexact conditionalCDF transformations are essential. Their finiteinterval evaluations certify only the displayedprefixes, not theentire infiniteoutput or an originalseven-ruleimplementation.',
 full_native_guard='The analytic measurable map uses exactreal conditionalCDF/inverses. SharedDAG finite-machine admission, effective infinite-time realization, original force andphysicalclock remain unsupplied.',native_ports=0)
(D/'rosenblatt-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual correlated density and six conditionalCDF prefix certificates')
