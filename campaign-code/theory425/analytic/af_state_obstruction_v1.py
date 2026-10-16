"""Receiver-wide amenable-action/state obstruction and quantitative normality gate."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;c=QQ(4)/7;bound=(1/c+3*c)/4;assert bound==QQ(97)/112 and bound<1
letters=(1,-1,2,-2)
def multiply(g,h):
 r=list(g)
 for a in h:
  if r and r[-1]==-a:r.pop()
  else:r.append(a)
 return tuple(r)
words={()}
for _ in range(6):words|={multiply(w,(a,))for w in list(words)for a in letters}
checks=[]
for n in range(6):
 vals={sum(c**(len(multiply((a,),w))-len(w))for a in letters)/4 for w in words if len(w)==n};assert len(vals)==1;v=next(iter(vals));assert v<=bound;checks.append(dict(length=n,Schur_row_sum=str(v),words=sum(len(w)==n for w in words)))
def defect(mu):
 keys=set(mu)|{k+1 for k in mu};return sum(abs(mu.get(k,0)-mu.get(k-1,0))for k in keys)
rows=[]
for N in [3,8,19]:
 for changed in [False,True]:
  mu={k:QQ(1)/N for k in range(N)}
  if changed:mu={k:QQ(k+1)/(N*(N+1)/2)for k in range(N)}
  delta=defect(mu);mx=max(mu.values());assert 2*mx<=delta
  for R in [0,1,4]:
   mass=sum(v for k,v in mu.items()if -R<=k<=R);assert mass<=min(1,(2*R+1)*delta/2)
   rows.append(dict(N=N,triangular_changed=changed,R=R,defect=str(delta),window_mass=str(mass),tightness_bound=str(min(1,(2*R+1)*delta/2))))
out=dict(schema='Theory425AFInvariantStateAndNormalityGate-v1',status='PASS-EXACT-RECEIVER-WIDE-JOINT-GUARD-OBSTRUCTION',receiver='OriginalunitalAFreceiverwithspecifiednormalizedPFstate; hypotheticalF2amenableaction preservingthatstate. SeparateZ-suspendedbuildingmarginalnormalityreceiver.',theorem='NoF2actiononanyunitalCstaralgebracanbothhavethefull-to-reducedcrossedproductmapinjectiveandpreserveastate. HenceanamenableactionofthetypeinthepinnedsourcecannotpreservetheoriginalPFstate; thisjointoriginalinterfaceisobstructed.',proof=['Aninvariantstatephi hascovariantGNS(pi,U,Omega)withU_gOmega=Omega. Theintegratedfullcrossedproductrepresentationthereforeassignsnorm>=1 toS=(u_a+u_a^-1+u_b+u_b^-1)/4.','If full=reduced, S liesinthecanonicalisometriccopyofC*_r(F2)insidethereducedcrossedproduct.','WeightedSchurtestonthe4regulartreewithw(g)=(4/7)^|g|givesrowsum4/7attherootand97/112elsewhere. Hence||lambda(S)||<=97/112<1, contradiction. Thealllengthargumentisexact; finitewordchecksarechangedimplementationcontrols.'],Schur_controls=checks,normality_theorem='Foreveryprobabilitymu onZ, delta=||Smu-mu||1>=2sup_k mu{k}. Thusmu([-R,R])<=(2R+1)delta/2. Anysequencewithdelta->0escapeseveryfixedfinitewindowandcannotbetightorconvergetoanormalprobability.',normality_proof='Foranyk,telescopevariationfrom-negativeinfinitytokandfromktopositiveinfinity; ell1 probabilitiesvanishatbothends,soeachsidecontributesatleastmu{k}. Sumandboundawindowbyitsatomcount. Thiscoversallprobabilities,notonlyuniformslicelaws.',normality_controls=rows,hostile=['AmenabilityofachangedAFactiondoesnotimplyinvarianceofchosenoriginalstate.','AmenablegroupZhasaverageoperatornorm1andallowsinvariantstates; theF2strictbound isessential.','WeakstarstatesatboundaryorinvariantmeansarenotnormalprobabilitiesonZ.','NoidentificationofF2CantorboundarywithZ-suspendedbuildingisallowed.'],source='2610.01460sourceAmenable_AF.tex lines201-233, particularly amenabilityimpliesfull=reduced; actualGNSandSchuradapterreconstructedhere',remaining='AmenableAFselfactionswithoutinvariantPFstate, sourcefree-Hminimal/simplecarrierandactualPF/cable/clockadaptersremainseparate. Originalbuildingrank3panels/overlaps/oppositionandunsuspendedactionremain; quantitativeescapealone doesnotconstructthem.',automatic_promotions=0,root_adjudicated=False,native_composable=False)
(D/'af-state-obstruction-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS Schurbound',bound,'normalitycases',len(rows))
