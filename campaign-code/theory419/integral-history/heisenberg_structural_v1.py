from sage.all import *
from pathlib import Path
from random import Random
import json
D=Path(__file__).parent
s=Path('campaign-code/theory417/integral/heisenberg_coherence_v1.py').read_text();ns={};exec(s[s.index('def mul('):s.index('P=PolynomialRing')],ns);mul,alpha,delta=[ns[k]for k in ['mul','alpha','delta']]
def choose(x,k):return prod(x-j for j in range(k))/factorial(k)
def parking(Y):
 n=len(Y);dp={0:ZZ(1)}
 for j,y in enumerate(Y,1):
  cap=j if j<n else n;next={}
  for degree,c in dp.items():
   for k in range(cap-degree+1):next[degree+k]=next.get(degree+k,0)+c*choose(y,k)
  dp=next
 return dp.get(n,0)
def T(n,g):
 Y=[g[2*i][1]+g[2*i+1][1]for i in range(1,n)]+[g[2*n][1]]
 return-prod(alpha(g[2*i],g[2*i+1])for i in range(n))*parking(Y)
rng=Random(419);rows=[]
for n in[7,8,12]:
 for k in range(40):
  g=tuple(tuple(ZZ(rng.randrange(-3,4))for j in range(3))for i in range(2*n+2));lhs=delta(lambda *args:T(n,args),g);rhs=sum(T(j,g[:2*j+1])*T(n-j,g[2*j+1:])for j in range(1,n));assert lhs==rhs and T(n,g[:-1])in ZZ
 rows.append(dict(arity=n,exact_integer_tuple_checks=40,universal_polynomial_proof=False))
# A universalcoordinatebound viaabsolute binomialrisingproductsandVandermonde.
for n in range(1,10):
 for _ in range(20):
  M=ZZ(3);g=tuple(tuple(ZZ(rng.randrange(-3,4))for j in range(3))for i in range(2*n+1));A=M*M+M*M*(M+1)/2;bound=A**n*binomial((2*n-1)*M+n-1,n);assert abs(T(n,g))<=bound
out=dict(schema='Theory419HeisenbergStructuralCoherence-v1',status='PASS-WRITTEN-STRUCTURAL-AND-BOUNDED-EXACT',automatic_promotions=0,all_arity_existence='Everyclosedintegraldegree3cochain theta onactualintegerHeisenbergbarreceiver admitsintegralhigherTn withdeltaTn=sumTi cupTn-i. TheactualR3nilmanifold isK(G,1)ofdimension3, soallpositiveobstructionsinH^(2n+2)(G,Z),n>=2, vanish. Associativityandodddegree makeeachobstructionclosed. NoexplicitallarityCatalanformula theorem is inferred.',Catalan_generic_cocycle='Universalindependentedgepotentialpolynomialchecks provearities2and3foranyintegral2cocyclealphaandadditive1cocycley, broaderthantheHeisenbergcoordinates. Onasimplex every2cocycleisdeltaofedgepotentials, so thesechecks areuniversal atstatedarities.',Catalan_allarity='CONJECTURE: dynamicprogramnowevaluateswithoutCatalanenumeration, butboundednewchecksarenotproof.',rows=rows,coordinate_bound='If everygroupcoordinate<=M inabsolutevalue, |Tn| <= [M²+M²(M+1)/2]^n binom((2n-1)M+n-1,n). Integerbinomialvaluesatnegativearguments retained.',remaining='ProveactualCatalanidentityforalln orconstructexplicitfinitecellular/barcontraction; transportthroughactualV/K/Lmapswith16systems84/175marks. ExistencehastrivialZcoefficients only; notarbitrarylocal systems.')
(D/'heisenberg-structural-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS structuralexistenceplusnewboundedn7/8/12anduniversalnormbound')
