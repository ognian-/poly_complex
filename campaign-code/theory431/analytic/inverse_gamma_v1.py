"""Fresh finite-prefix inverse Gamma/Beta enclosures with exact positive-series coefficients."""
from sage.all import *
from service_common_v1 import run,rational,pin

def cdf(a,x,bits):
 if x==0:return QQ(0),QQ(0),0
 R=RealBallField(bits+80);factor=R(x)**a*(-R(x)).exp()/R(a+1).gamma();term=QQ(1);total=term;j=0
 while True:
  j+=1;term*=x/(a+j);total+=term;ratio=x/(a+j+1)
  if ratio<1:
   tail=term*ratio/(1-ratio)
   if (factor*tail).upper()<QQ(1)/2**(bits+8):break
  if j>4096:raise ValueError('explicit positive-series term cap4096 exceeded')
 # Interval [sum,sum+tail]; symmetric ball is conservative and cannot omit the positive tail.
 val=factor*R(total,tail);lo=max(QQ(0),QQ(val.lower()));hi=min(QQ(1),QQ(val.upper()))
 return lo,hi,j

def quantile(a,prefix,n):
 b=len(prefix);u=QQ(int(prefix,2))/2**b;v=u+QQ(1)/2**b
 if u==0 or v==1:return dict(status='REFINE',reason='prefix touches uniform endpoint',suggested_more_bits=16,uniform_interval=list(map(str,[u,v])),quantile_interval=['0','infinity'])
 lo=QQ(0);hi=QQ(1);calls=[]
 while True:
  cl,ch,j=cdf(a,hi,b+24);calls.append(dict(x=str(hi),CDF=[str(cl),str(ch)],terms=j))
  if cl>v:break
  if hi>=128:return dict(status='REFINE',reason='public upper bracket cap128; writtenalgorithmcontinuesdoubling',uniform_interval=list(map(str,[u,v])),quantile_interval=[str(lo),'infinity'])
  hi*=2
 for _ in range(40):
  if hi-lo<=QQ(1)/2**n:break
  mid=(lo+hi)/2;cl,ch,j=cdf(a,mid,b+24);calls.append(dict(x=str(mid),CDF=[str(cl),str(ch)],terms=j))
  if ch<u:lo=mid
  elif cl>v:hi=mid
  else:return dict(status='REFINE',reason='prefixCDFcomparisonambiguous; preserveprefixandrequestmorefreshbits',suggested_more_bits=16,uniform_interval=list(map(str,[u,v])),quantile_interval=list(map(str,[lo,hi])),comparisons=calls)
 if hi-lo>QQ(1)/2**n:raise ValueError('explicit bisection cap exceeded')
 return dict(status='ENCLOSED',uniform_interval=list(map(str,[u,v])),quantile_interval=list(map(str,[lo,hi])),comparisons=calls)

def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','mode','shapes','prefixes','source_ids','dyadic_bits','fresh_independent_streams'}or z['schema']!='Theory431InverseGammaRequest-v1'or z['receiver']!='positive-Gamma-Beta-inverse-unread-prefixes':raise ValueError('exact inverseGamma/Beta receiver required')
 mode=z['mode'];n=z['dyadic_bits'];shapes=z['shapes'];prefixes=z['prefixes'];ids=z['source_ids'];count=1 if mode=='Gamma'else 2 if mode=='Beta'else 0
 if count==0 or type(n)is not int or not 4<=n<=16 or type(shapes)is not list or type(prefixes)is not list or type(ids)is not list or len(shapes)!=count or len(prefixes)!=count or len(ids)!=count:raise ValueError('literal Gamma/Beta shapes,prefixes,ids andprecision4..16 required')
 if z['fresh_independent_streams']is not True or any(type(s)is not str or not 1<=len(s)<=64 for s in ids)or len(set(ids))!=len(ids):raise ValueError('distinct declared fresh independent source addresses required')
 aa=[rational(a,QQ,QQ(1)/8,8)for a in shapes]
 if any(type(p)is not str or not 16<=len(p)<=160 or set(p)-set('01') for p in prefixes):raise ValueError('literalbinaryprefixes16..160 required')
 rows=[quantile(a,p,n)for a,p in zip(aa,prefixes)];ok=all(r['status']=='ENCLOSED'for r in rows);interval=None
 if ok:
  bounds=[list(map(QQ,r['quantile_interval']))for r in rows]
  if mode=='Gamma':interval=list(map(str,bounds[0]))
  else:
   a,b=bounds[0];c,d=bounds[1];interval=list(map(str,[a/(a+d),b/(b+c)]))
 return dict(schema='Theory431InverseGammaOutput-v1',status='PASS',request=z,result_status='ENCLOSED'if ok else'REFINE',result_interval=interval,quantile_receipts=rows,retained_history=[dict(source_id=s,consumed_prefix=p,unused_tail_start=len(p),old_prefix_recoverable=True)for s,p in zip(ids,prefixes)],law_statement='Conditional ondeclaredsource streamsbeingfreshiidfairbitsindependentofretainedhistory, X=GammaCDF_inverse(U) hasGamma(shape,1)law. For twoindependentstreams,X/(X+Y)hasBeta(a,b)law bytheprimarybeta-Gamma identity. Computedintervalsencloseevery continuationofeachfiniteprefix.',unbounded_algorithm='Writtenalgorithm removespubliccaps,doublespositiveupperbracket,andrefinesprefix/arithmeticuntiltheCDFgridcomparisonsresolve. Atfixedoutputgrid2^-n,Pr(unresolvedatm bits)<=256exp(-2^(k-1))+2^(k+n+2-m) foranyintegerk>=0, up toseparatelychosenCDFroundingbudget. Takingk=floor(m/2) givesfiniteallpolynomialbit-precisionmoments.',bound_proof='GammaMGF Eexp(X/2)=2^a<=256 controlsupperbrackettail. Atmost2^(k+n) deterministicgridCDFthresholdsin[0,2^k]; unionboundofwidth2^(1-m)uniformbinsandcertifiedCDFuncertainty. No invalidconditioningonanadaptive same-Uthreshold.',authority='Exactrationalseriescoefficientsandcertifiedballprefactor; finiteprefixenclosurecheck. Declaredrandom-sourceindependenceisamathematicalhypothesis,notverifiedphysicaliidproduction. ThisisaseparatelycallableType2partialconstructor,notnativeSource.',public_caps='Shape1/8..8,prefix16..160,grid4..16,upper128,4096series terms,40bisections. NestedREFINEisnotacompletedsample.',remaining='RationalGamma-prefactorbitcomplexity, totalunboundedinner-arithmeticcost, nativeunusedsource/stateports andphysicaliidclock remain; Gamma-Thorin/GEMcompositionrequires itsactualjointprogram.',sources=[pin('campaign-code/theory430/analytic/sources/8.7.E1.txt'),pin('campaign-code/theory401/analytic/james-roynette-yor-0708.3932v2.pdf')],automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
