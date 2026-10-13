"""Countably many reducing supports with summable entropy and unbounded rates."""
from sage.all import QQ,RealBallField,RealIntervalField
from pathlib import Path
import json
D=Path(__file__).parent;B=RealBallField(240);R=RealIntervalField(200);enc=lambda x:[str(R(x).lower().exact_rational()),str(R(x).upper().exact_rational())]
rows=[]
for j in [1,3,7,12]:
 d=2**j;rate=j*j
 for t in [QQ(1)/100,QQ(1)/3]:
  q=(-B(rate*t)).exp();a=(1+(d-1)*q)/d;b=(1-q)/d
  ent=a*(d*a).log()+(d-1)*b*(d*b).log();prod=rate*QQ(d-1)/d*q*(a/b).log()
  assert R(ent).lower()>0 and R(prod).lower()>0 and R(ent).upper()<R(B(d).log()).upper()
  rows.append({'j':j,'support_rank':d,'ambient_rank':2*d,'time':str(t),'entropy':enc(ent),'production':enc(prod),'global_floor':'0'})
tails=[]
for n in [4,8,16,32]:tails.append({'cutoff':n,'conditional_entropy_tail':enc(B(QQ(n+2)/2**n)*B(2).log()),'tail_mass':str(QQ(1)/2**n)})
out={'schema':'Theory399InfiniteReducingCornerEntropy-v1','tests':[35,34],'receiver':'OriginalscalarPsi cusp semigroup tensoredwith explicitlychanged direct-product algebra product_(j>=1) M_(2^(j+1)), faithfulstate sum2^-j normalizedmatrixtrace. EachP_j hasrank2^j andis preservedby its diagonalpinching. This is a newinfiniteamplification, not an identification withthe originalPFtower.',
 'initial_state':'Mass2^-j ineach corner; normalizedquantumR_j is pureuniformvector onP_j. Reference sigma_j=P_j/2^j. Originalcritical-log scalarcusp is the samefactor. Allambientfloors remainzero.',
 'generator':'SameactualscalarPsi plus directsum pinchingj²(I-E_j). Infinite quantumgenerator is unbounded; its positivecontractivesemigroup iscoordinatewise. Relative support isfixed and reducing.',
 'entropy':'D_j(0)=jlog2, so weightedinitialquantumentropy=sum2^-j*jlog2=2log2. Exacttail sum_(j>N)2^-j*jlog2=(N+2)2^-N log2.',
 'production_identity':'In eachfinitecorner dD_j/dt=-I_j>=-infinity withthe displayed positiveformula. Tonelli onnonnegativeI_j yields integral sum2^-jI_j=sum2^-j(D_j(0)-D_j(t)); summableinitialentropy gives dominatedendpointconvergence andno initialatom. Add theindependently established originalscalarcusp entropyidentity onthe productstate.',
 'finite_checks':rows,'uniform_tail_receipts':tails,'source_guard':'This equality uses explicitreducingcorners andsummableentropies; thefinite-entropy sourcegeneralextension gives only itsstated inequality. Movingnonreducing support adds generatorcommutators andis notcovered.',
 'automatic_promotions':0,'native_composition':False}
(D/'infinite-corner-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('infinitecorner finitechecks',len(rows),'exactsummabletail')
