"""Independent receiver consumption of root zeta, PF memory, and weighted-tail surprises."""
from pathlib import Path
from fractions import Fraction as Q
import json,hashlib,math
D=Path(__file__).parent
sources=['campaign-code/theory396/root/shifted-af-zeta-derivation-v1.md','campaign-code/theory396/root/shifted-af-zeta-probe-v1.json','campaign-code/theory396/source-surprise/derivations-v1.md','campaign-code/theory396/geometry/graded95-algebraic-v1.json','campaign-code/theory396/integral-history/original-graded95-relative-v1.json']
def pin(p):b=Path(p).read_bytes();return{'path':p,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
# Independent exact removablevalue coefficients: Z(-m)=R_m+C_m/log6.
rows=[];a=Q(26,5);c=Q(46,5);delta=Q(6,5)
for m in range(5):
 rational=Q(314568)*4**m;logcoef=Q(0)
 for u,mult in [(a,3),(c,32)]:
  for j in range(m+1):
   rising=math.prod(-m+k for k in range(j));rational+=419004*mult*Q(rising,math.factorial(j))*delta**j*u**(m-j)/(1-6**(2+m-j))
  logcoef+=419004*mult*Q((-1)**m,(m+1)*(m+2))*delta**(m+2)/u**2
 rows.append({'m':m,'rational_part':str(rational),'coefficient_of_inverse_log6':str(logcoef)})
assert Q(3)/a**2!=Q(32)/c**2
out={'schema':'Theory396CrossProducerConsumption-v1','tests':[26,27,52,62,64,65,70],'input_pins':[pin(p)for p in sources],'root64_review':'Independently checked binomialmajorant|(s)_j/j!|<=binomial(j+8,8) for|s|<9; tailratiobound(3/13)(J+9)/(J+1); singled denominator derivative log6; realremovable Pochhammerzero coefficient(-1)^m/((m+1)(m+2)); nonrealpolecancellationexcludedbyunequalabsoluteamplitudes3/a²and32/c². Root owns primaryconstruction/servicecredit.','additional_exact_removable_values':rows,'service_guard':'The firstboundedrootservice rejectsremovabledenominatorpoints. Theseexactexpressions arewritten/evaluatedcoefficientmath, notanAPIextensionorPFstatevalue.','PF_memory_transport':'On thechangedgeometricmatrixmodule enlargedto M81 tensorM6, useactualPFprefixdensity tensortr6 andtransportthecopyprojectionsbyW. J(e_ab tensorE03) remainsaneigenvectorof transported(ARA)^n witheigenvalue3^-n; itsGNSnormsquared isrho_prefix[b,b]/6 times9^-n, unchangedbyunitaryWandnormalizedbasevolume. Finitegeometricextensionthusretainsratherthanerase theorthogonal-surprisemode.','weighted_tail_localization':'Source-surprise weightedc0insertion retainsxviau_j=3^j x. TheanalyticoriginalRoos F isneverthelessnullhomotopic. Topologicaldecay alonecannotidentifythetwokernels: one receiverhasweightsinthetransition, theotherinthecomparisonmap. TheactualS mustbepinnedbeforetransfer.','graded95_revisit':'ActualalgebraicU andits81punctures remove395fillingobstruction andsupply80residueclasses. TheanalyticweightedHodgeandcurvaturecomputations nowactonthatproducer; theydonotrestoreoriginalsmoothdensity/force oraffineness.','automatic_promotions':0,'native_composition':False}
(D/'cross-producer-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('rootzetaexactremovablevalues',len(rows),'PFandweightedtailnewmoduleconsumed')
