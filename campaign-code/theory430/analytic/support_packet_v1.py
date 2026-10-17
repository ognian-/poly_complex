from pathlib import Path
import json,hashlib,shutil
D=Path(__file__).parent
from record_specs_v1 import F

def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,z):(D/n).write_text(json.dumps(z,indent=2,sort_keys=True)+'\n')
# Pin consumed current donor contents without making later peer edits invalidate history.
p=D/'current-donor-consumption-v1.json';d=json.loads(p.read_text());sd=D/'donor-snapshots-v1';sd.mkdir(exist_ok=True)
for row in d['rows']:
 for i,e in enumerate(row['evidence']):
  src=Path(e['path']);assert pin(src)==e;target=sd/(row['id']+'-'+str(i)+src.suffix);target.write_bytes(src.read_bytes());row.setdefault('original_provenance',[]).append(e);row['evidence'][i]=pin(target)
save('current-donor-consumption-v1.json',d)
oldp=Path('campaign-code/theory429/analytic/original46-analytic-source-actions-v1.json');old=json.loads(oldp.read_text())
comparisons=[
'The exact CM3 arc normalization now gives a literal complex curve period marking, while32 affine-path crossings obstruct a stationary realization of that particular new kinematic ansatz. Neither identifies original complex thirdjets, nonlinear coordinate transition or fullmetric; the separate cubic/quaternion metric guards remain.',
'The new strictNPT product-corner family approaches the exact asymmetric classicalreset quotient1.98650317, improving the oldupper witness. Its reference is recomputed; the global lowerbound remains1/2 inalpha units. Finite-defect optimality, graphmixing and sharpness are not inferred.',
'The new strictNPT family remains faithful for everypositive delta and approaches a rankdeficientPPT state. This is an actual boundarylimit producer for the original conditional quotient, not proof of infimumattainment or sharp arbitraryancilla/nontracial endpoint behavior.',
'The real betaP1 observer now performs actual temporalcontinuation and inverse-parameter enclosure. The original Gamma law now has a realpositive Hankel densityinverse foralpha<=1. Neither supplies allcomplexcontour constants or weakstar analyticity of the originalRDIC generator.',
'The actual base-densityscore is now numerically certified on a positivecompact domain and combines with the inherited sharp selectionscore guard. The nonfaithful entropyexample has infinite rightderivative, so a blanketfiniteC1 extension fails. Originalgap/branch andnativeobserver comparisons remain distinct.',
'The actual time-dependentflow remains complete, but32 different-time crossings ruleout stationary realization of those affinepaths. This provides an exact changedreceiver obstruction under the original weighteddivergence/force/pressure problem without claiming endpoint-only impossibility or an ALE adjointboundary solution.',
'The actual Gamma law has a certified base density and derivative with explicit low/highintegral tails, independently checked byBromwich inversion. These onevariable positivebranch estimates do not create independenttwoleg compactobservers or unrestrictedFourier/RKHS bounds.',
'The numerical base-score producer removes a concrete missing input for theFisherchart, whilealpha>1 andall81originalobserver maps remain open. No finiteatomic chart, redundancy theorem or wholelaw scoretail estimate is inferred from the compactpositive inversion.',
'The actual scalarperiod inverse and root finite8root Haarcup diagonalization are now concrete different maps. Their measures and generator meanings remain different. Source contactheat coefficients and shortgeodesic collapse still need an actual spectral-to-period/metric adapter.',
'The explicit nonfaithful noncentral family has integrable logdivergent production, hence a valid improper entropyidentity but no finiteC1endpoint. The new convexregularization preserves the actualconditionalmarginal. A maximal unbounded/logenergy domain and closedproduction limit remain pending.',
'Full-cable retainedresolvents now converge through a dense formcore, and peer deRham/localization periods retain denominator3. Neither supplies originalcontact spectralmultiplicities or trace residues. Algebraic trace, Hilbert heattrace and massloss controls are preserved separately.',
'The full degree1 cable now has a proved nestedP1 formcore and convergent finite-retained Laplaceresolvents, repairing the constantGalerkin convergence gap. Every old signedorthant obstruction remains. No positiveCP cone, originalPF state map, Work2energy equality or physicalclock is created by the formcore alone.'
]
rows=[]
for i,r in enumerate(old['rows']):
 z={k:v for k,v in r.items()if k not in['exact_previous_application','new_receiver_local_hypothesis_comparison','new_result_families']};z.update(exact_previous_application=dict(manifest=pin(oldp),json_pointer='/rows/'+str(i),full_record_preserved=True),new_receiver_local_hypothesis_comparison=comparisons[i],new_result_families=list(F));rows.append(z)
save('original46-analytic-source-actions-v1.json',dict(schema='Theory430Original46AnalyticSourceActions-v1',rows=rows,new_original_action_executions=0,new_whole_parent_closures=0,protected_execution_credit=0,automatic_promotions=0))
components=[
(3,True,'OriginalGGC positiveHankel inversion, explicitendpoint/tailbounds, densityscore implementation and independentBromwich construction'),
(1.5,True,'ActualCM3 oval/arc beta andreflection evaluation, branch normalization and changeddegree service'),
(1.5,True,'Sourceconditional-expectation mechanism on actualnonfaithful fixedmarginal states and strictNPTproduct boundary'),
(1.5,True,'Sourceform-core/Gramenergy strategy rebuilt on full324cable and exactnestedP1 controls'),
(1.5,True,'TruncatedlogWitt source andFVRd identities on actualnonconstant rootfamily'),
(1.5,True,'ActualweightedP1 continuation/inverse composition and positiveGammaCDF conditionalcomparison'),
(3,False,'Primary analytic synthesis and exactstationarypath obstruction, originalguard reasoning'),
(5,False,'StrictCLI/API implementation, failure correction, dependency pins and changed/hostile validation'),
(3,False,'Substantive originalfacets/source/action and currentpeer/root receiver comparisons'),
(2.5,False,'Necessary fullscope evidence resolution, packetconsistency and finalengineering'),
(2,False,'Primarysource/search reading and mechanismselection; no protectedcredit')]
whole=sum(x[0]for x in components);protected=sum(x[0]for x in components if x[1]);save('effort-v1.json',dict(schema='Theory430AnalyticEffortEstimate-v1',measurement='Retrospective coarse active-agent minute-equivalents, about35percent uncertainty; effortestimates, not stopwatchmeasurements. Concurrentpeer/rootwork excluded.',components=[dict(minutes=a,protected=b,work=c)for a,b,c in components],substantive_agent_minutes_estimate=whole,protected_paper_to_execution_minutes_estimate=protected,protected_fraction_estimate=protected/whole,excluded='Reading alone, downloaded/transcribed formulas, generatedconsumerjoins, unchangedreplay, CPUwaiting and peerwork earnzero protectedcredit.',distinct_mathematical_families=9,separately_callable_new_services=9,native_new_constructors=0,additional_source_companion_independent_credit=0,automatic_promotions=0))
print('PASS support',len(rows),whole,protected,protected/whole)
