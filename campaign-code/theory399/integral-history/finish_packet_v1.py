from pathlib import Path
import json,hashlib
D=Path(__file__).parent

def read(p):return json.load(open(p))
def pin(p):
 p=Path(p);b=p.read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def write(n,x):
 if isinstance(x,dict):x.setdefault('automatic_promotions',0)
 (D/n).write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')
T={r['ordinal']:r for r in read(D/'proposed-records-v1.json')['records']}
P={r['ordinal']:r for r in read('campaign-code/theory398/root/successor-test-portfolio-v1.json')['tests']}
specs=[
('work2-next-primal-chamber',1,[1,54,55,7],'work2-next-wall-v1.json'),
('affine-sphere-diagonal-next-coherence',3,[2,3,16,37,46,53,60],'geometric-sphere-aw-v1.json'),
('unaugmented-fox-coherent-quotient',4,[4,38,53,73,74],'unaugmented-fox-and-associator-v1.json'),
('omega7-next-projective-presentation',4,[4,73,74],'next-syzygy-projective-presentation-v1.json'),
('integral-left-degree10-relations',5,[5,16],'signed-next-relations-v1.json'),
('new-positive-original-event-cylinder',6,[6,17,36,40,53],'history-original-event-route-extension-v1.json'),
('density-law-quintic-preimage',6,[6,7,40,44,53],'density-history-law-transport-v1.json'),
('public-marker-composition-service',44,[40,44,53,57,63],'original-marker-typed-service-v1.json'),
('singular-ternary-witt-residue',48,[26,27,42,48,46],'ternary-singular-witt-v1.json'),
('actual-building-partial-coefficient-action',25,[25,67,74],'building-partial-coefficient-action-v1.json'),
('fixed-open-logarithmic-translation-obstruction',39,[7,39,55],'affine-log-puncture-guard-v1.json'),
('compact-isogeny-puncture-cost',42,[3,39,42,46],'prime5-compact-cup-open-guard-v1.json'),
('charged-ternary-cover-physical-clock',28,[7,12,28,36,58,59,67],'charged-ternary-cover-clock-v1.json'),
('work2-adjacent-derivative-transition',54,[1,54,55],'work2-adjacent-facet-transition-v1.json')]
rows=[]
for ident,n,cons,file in specs:
 r=T[n];specific={
  'omega7-next-projective-presentation':'An actual15-dimensional projective P5+P10 presentation of the seven-dimensional module has kernel dimension8. This is an exact presentation, not a claim of minimality.',
  'density-law-quintic-preimage':'The actual normalized N3 density admits an explicit CDF change restoring the original20/81event. Its original rational threshold pulls back to an irreducible quintic with Galois group S5, exposing an actual rational-affine constraint obstruction.',
  'compact-isogeny-puncture-cost':'The compact norm5CM isogeny onE² scales topcup by25, but requires2025punctures in the domain to map into the81-puncture open. Its1944newTate linking directions and exponent15one-motive extension record the rational MHS route and integral cost.'
 }.get(ident,r['statement'])
 rows.append({'id':'t399-'+ident,'origin_test':n,'statement':specific,'evidence':[pin(D/file),pin(D/'derivations-v1.md')]+([pin(D/'cross-lane-source-consumers-v1.json')]if ident=='compact-isogeny-puncture-cost'else []),'guards':r['guards'],'source_provenance':{'question_freeze':pin(D/'question-freeze-v1.json'),'fresh_source_windows':pin(D/'fresh-source-read-windows-v1.json'),'association_is_not_independent_evidence':True},'next_consumers':[{'test_ordinal':k,'question':T[k]['next_exact_test']if k in T else P[k]['next_exact_test'],'full_original_consumer_record':P[k],'producer_specific_question':'Consume '+specific+' under the displayed guards; explicitly construct or reject the missing typed map in the original consumer.','original_predicates_retained':True,'whole_parent_closed':False}for k in cons],'authority':'Advisory exact computation / written receiver-local derivation; root adjudication required','automatic_promotions':0})
write('new-discoveries-and-consumers-v1.json',{'schema':'Theory399IntegralNewDiscoveries-v1','count':len(rows),'rows':rows,'not_independent_experiments_per_consumer':True})
# Make each source-specific application and failure boundary explicit, beyond family associations.
notes={
8:'The new degree10integral relation action tests signed left multiplication and augmented square-ideal image without field division. It preserves the originaldegree4torsion; the source field Groebner/minimality theorem is not exported toZ.',
12:'Two actual integer shears and inverses supply partial lattice-star maps and760composition coefficient checks. No complex toric/reductive producer or globally invariant finite apartment is inferred.',
13:'The changed ternarysingular producer tests residue and F/V atlength2 and exhibits e withoutFrobeniuspreimage; analytic originalxi_h shift supplies a compatible targetonlymod9. Source smooth/perfect derived hypotheses remain unsatisfied onR.',
15:'The new depth11originalevent cylinder has explicit routevertices and fullbox clearance. This is a changed component route; every source semisimplicial whole-boxface map and simultaneous globalrouting still needs construction.',
16:'A changed actual native encodedtail(17,13,24) runs through96560unchangedtable steps with inverse, and newbit4historyroute retainsfinebits. No new tag-simulating instructiontable or allscore/statusrecurrence compilation is claimed.',
17:'The actual newbit4=1 cylinder is disjoint fromalloldbit4=0routings and preserves its fullfineprofile and true nexttransition. Conditional laws on arbitrarycoarseprofiles and graph-to-recorder law remain unsupplied.',
18:'Actual175sphere singular/simplicialAW maps and integralK,L provide a new concrete homotopy receiver. They do not identify the original cubicalnative two-cell or source derivedcofibrancy.',
19:'The actual firstactive loss is crossed with all243sectors and exact85boxcertificate. This supplies a new source input; originalattachment integral filling and liftingvolume do not follow from KKToptimization. No protected credit assigned to this association.',
20:'The actual original arithmetic group receives new unaugmentedFox and sectioncoherence, and nextmodularsyzygy. These are constructive incoming data for the original filteredcomplex; no incomingd2image is computed and no integral/mod2Borel groups are conflated.',
21:'The actual prime5compactCMcup and prime3singularWitt branches are coefficientcontrols. Neither is the originalchar3genus3ArtinSchreierTate/deck basis, which remains required. No paperexecutioncredit for the prime5association.',
22:'The exact normalizedN3densityCDF, fullJacobian and originaleventpullback are computed. Naive oldthreshold gives39040/177147, correctedquinticbranch gives20/81. No independence multiplication or physicalgeometricforce map is assumed.',
23:'Frozenmissinglawquestions and actualtypedpublicmarkerchecks give concreteguardrejection. Root alone supplies equalbudgetranking/holdouts; no independent model or policygain is claimed here.',
24:'The originalx+x^x polynomialmarker is retained in a validnormalizedcomposition. Exactintervalsyntax and domainchecks separate it from x^x. This does not supply floor-log seamcontinuation or unregisterednativeprimitives.',
25:'The actualD3centralchargedcover shows nonzerocharge anddifferent9/81clocks. It does not repair unchangedabelianpi1 or construct the demanded originalnonabeliancentralrelatorcellcomplex; no paperexecutioncredit for this association.',
26:'The originalarithmeticnerve gives genuine nonabelian coherentcomposition and the newprojectivekernel. Source clique-spanner path/tree conditions are not verified for the originalRAAGreceiver; no discreteConduche orBorelaugmentationinverse follows.',
27:'The separatelycallable positiveLog/expintervals operate ondeclared[1,2]branches and retain theirargumentDAG. No inverse/exp/Log addition to the nativeHSIsignature occurs. The newN3inverse requires an explicitlyalgebraicbranchtype.',
30:'Actualaffine spheres have geometriccharacteristic simplices and signedAWchains. This supplies localfreeface data but does not attach the historicaloriginalrelativeword or equate identicalincidence with identicalattachingmaps.',
32:'The originalquotient section has explicit14400nonabeliandefects, innernaturaltransformations and associativity; actualnervefaces/degeneracies explaincoherence. This does not supply a positivity/state-constrained nativeaugmentationsection.',
33:'The newpositiveoriginalevent route is a genuine larger measurable selection with fullfineprofile. It shares the source17family and is counted once; simultaneousinfinitefamilyrouting remains.',
34:'The newliteralFox/groupoidcoherence and sphereAWnextfiller give changedhighercomparisoninputs. They do not supply the originalsignedcubical-to-globularsevenary map or erase the savedzero-lift Conduchecounterexample.',
43:'The actual puncturetranslationstabilizers rule out the four-torsion/logarithmictranslationansatz on the fixedopen. This does not rule out the source owncompactmap, nontranslationcomparisons or enlarged/movingpunctures.',
44:'The originalunchangedinstructiontable carries a genuinelychangedrational/precisiontail and fullinverse. Its inputtransport is not a newtag-simulator; fullnativefloor/log seams, status andphysicalclock remain originalpendingpredicates.'}
write('source-application-guards-v1.json',{'schema':'Theory399IntegralSourceApplicationGuards-v1','rows':[{'source_action_ordinal':n,'actual_implementation_and_source_hypothesis_boundary':v,'literal_source_action_closed':False}for n,v in notes.items()],'count':len(notes)})
for fname in ['advisory-packet-v1.json','successor-proposals-v1.json']:
 x=read(D/fname);x['new_discoveries']=pin(D/'new-discoveries-and-consumers-v1.json');x['cross_lane_consumers']=pin(D/'cross-lane-source-consumers-v1.json');x['source_application_guards']=pin(D/'source-application-guards-v1.json');x['public_checker_invocations']=pin(D/'public-checker-invocations-v1.json');x['replay_instructions']=pin(D/'REPLAY.md');write(fname,x)
# Advisory successor pin must follow the just-updated successor.
x=read(D/'advisory-packet-v1.json');x['successor']=pin(D/'successor-proposals-v1.json');write('advisory-packet-v1.json',x)
print('finished',len(rows),'discoveries',sum(len(r['next_consumers'])for r in rows),'consumerquestions')
