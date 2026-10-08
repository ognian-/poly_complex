"""Conditioned bounded four-client halo; advisory only."""
from pathlib import Path
import json,hashlib,sys
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
import theory357_geometry as geometry

def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def canon(v):return hashlib.sha256(json.dumps(v,sort_keys=True,separators=(',',':')).encode()).hexdigest()
blind_path='campaign-code/theory357/blind/sentinel-packet.json'
blind=json.loads((ROOT/blind_path).read_text())
manifest=json.loads((ROOT/'benchmark-clients/manifest-v31.json').read_text())
assert manifest['digest']==blind['benchmark_registry_digest']
geom_path='campaign-code/theory357/geometry/attempt-packet.json'
geom=json.loads((ROOT/geom_path).read_text())
probes=json.loads((ROOT/'campaign-code/theory357/geometry/exact-probes-v2.json').read_text())
review=json.loads((ROOT/'campaign-code/theory357/review/gamma-review.json').read_text())
building=geometry.building_certificate();prism=geometry.point_prism_certificate()
assert building['incidence_preserved'] and building['phase_ds_equal_beta']
assert prism['generic_branch_lengths']==[2,2] and prism['crystalline_length']==4

contacts={
'classical-hodge':{
 'source_types':['ActualCMAlgebraicSurfaceMaps','EntireOppositeTypeDivisorKernels','LiteralGaleProperGraph','RationalSNCCohomologyWeightComplex'],
 'new_native_partials':[
  {'receiver':'fixed biquadraticCM abelian product overC','construction':'actual non-permutation switch withQ-cycle coefficient extraction','proof':'geometry/early-derivations.md section4','missing_full_interface':'No general primitiveCM target, marked KugaSatake target, or full same-X filtered period square'},
  {'receiver':'two explicit genus1curves to Fermatquadric','construction':'degree16 proper map and fullH2 push/pull; rationalprimitive cycle','proof':'geometry/early-derivations.md section2','missing_full_interface':'This one declared target is not the global alln Hodge target; filtered period comparison notsupplied'},
  {'receiver':'actual affine Fermatcubic3fold SNC compactification','construction':'rationalH3 weight dimensions(10,30,20,24)','proof':'poly-work2/receiver-results.md','missing_full_interface':'Integral weight extensions/deck marks/all84 periods and native MHS comparison missing'}],
 'bounded_attack':'Inspect complete labels/entire kernels, codimension pushforward and four rational coefficientparts; inspect Gale full Gram/action rather than period proximity.',
 'probe_receipts':{'cm_eigenchecks':all(probes['cm']['eigenchecks']),'cm_kernel_identity':probes['cm']['kernel_identity'],'cm_period':probes['cm']['period'],'gale_push_pull':probes['gale']['push_pull'],'gale_eta':probes['gale']['primitive_source_eta']},
 'new_hostile':'PureK tensor cannot be calledQ class; Q Chow coefficients differ from maps definedoverQ; an actual plane on cubic329 still has notbeenproduced.',
 'outcome':'Useful scoped algebraic cycles and a full one-receiver correspondence; allthree standing gates remain open.'},
'categorical-kahler':{
 'source_types':['SignedMomentLagrangian','CommutatorGammaCPChannel','BoundedSteinTwoLegKernel','MetricTransportedTorusGammaSemigroup'],
 'new_native_partials':[
  {'receiver':'actualS1onS2 signed correspondence','construction':'full localprimitive pullsback tozero; spin/involution/pi1data retained','proof':'geometry/remaining-derivations.md section14','missing_full_interface':'Brane-specific differential/units/response/quiltedcomposition and named categoricalcarrier'},
  {'receiver':'originalA_a diffusematrixalgebra','construction':'actualCP Gamma dephasing withrelativefinitecomplete entropy for a>0','proof':'theory357-gamma-regularity.md','missing_full_interface':'CPchannel/entropy response is not the named categoricaloffdiagonal or nonlinearmoment identity'},
  {'receiver':'actual Gamma law onhalfline','construction':'boundedcharacterizing twoleg observer withtightnessguard','proof':'theory357-gamma-observers.md','missing_full_interface':'No same-object categoricalcomparison or geometricFukaya arrow'}],
 'bounded_attack':'Retain moment/cotangent signs and fullprimitive; inspect responsecarriers instead of inferring categoricalmaps fromnonlinearity orCP.',
 'probe_receipts':{'full_local_primitive_coefficient_dtheta':1-1,'full_local_primitive_coefficient_dphi':1-1,'gamma_review_priority_claims':len(review['priority_verdicts'])},
 'new_hostile':'Keeping only the cotangentprimitive yields a spurious obstruction. A CPcommutator channel and a nonlinearStein observer still lack the conjecture-specific carrier/response.',
 'outcome':'Native analytic/algebraic partials are real, but none supplies the four same-carrier categorical gates.'},
'discrete-lie':{
 'source_types':['SL3FiniteIndexTwistedBimodule','RationalSphericalBuildingChainAutomorphism','SmoothRealFlagBoundaryMap'],
 'new_native_partials':[
  {'receiver':'SL3(Q) sphericalbuilding andSL3(R) flagboundary; A/B subgroupsindex7','construction':'W->gW preservesall rationalflags,boundaries,augmentation,stabilizers and exactcoboundary gauge','proof':'geometry/early-derivations.md section6','missing_full_interface':'Standing declared local-place/panel/opposition receiver plus complete rigidity/covolume hypotheses; no nontrivialendpointH2 or arithmeticexhaustion'}],
 'bounded_attack':'Check actualincidence online/plane, orientedflag boundary, global linear-action compatibility and retained coefficientgauge.',
 'probe_receipts':building,
 'new_hostile':'An invertiblerational g is not an integral-latticeautomorphism; its explicitcommensurator map does not prove the globalrigidity conclusion or turn index7 into avertex count.',
 'outcome':'A substantive scoped global sphericalbuilding/boundary transport is available. The four standing generalgates stayopen pendingfull declaredreceiver certificates.'},
'condensed-perfectoid':{
 'source_types':['ActualAinfCyclotomicPointComplex','FiniteNygaardMatchingCofiber','FiniteFilteredPerfectComplex'],
 'new_native_partials':[
  {'receiver':'SpfO_Cp cyclotomicprism','construction':'actual2-term Ainf quotient(productxi_j)^r; finitefiltration andbranch/crystallengths','proof':'geometry/early-derivations.md section6','missing_full_interface':'Condensed/solidcoefficientsite, finitefreecomparison naturalisomorphism, solidderivedbasechange and completedtensor/infinite-limit exchange'}],
 'bounded_attack':'Distinguish actualpointAinf frompolynomialfixture and finitecutofflengths frominfinitecompletedcomparison.',
 'probe_receipts':prism,
 'new_hostile':'The dividedFrobenius denominator isphi(xi)^r. Actualpointperfection does not identify ordinary versuscompleted tensor or commute completed inverse limits.',
 'outcome':'A genuinely named prismaticpoint partial is supplied, withsource-premisedstandardfacts. The four condensed-perfectoidgates remainopen.'}}

clients=[]
for old in blind['clients']:
 spec=json.loads((ROOT/old['spec_file_pin']['path']).read_text())
 assert spec['digest']==old['spec_canonical_self_digest']
 row={k:old[k] for k in ['client_id','target_type','spec_version','spec_canonical_self_digest','guards','gates','residual_digest_before','guard_digest_before']}
 row.update(contacts[old['client_id']]);row.update({'conditioned_status':'scoped-native-partials; standing hard gates unchanged-open',
 'residual_digest_after':old['residual_digest_before'],'guard_digest_after':old['guard_digest_before'],
 'hard_discharges':[],'new_scoped_instance_discharge':'root-adjudication-pending','automatic_promotions':0,
 'inherited_hostile_control':old['independent_hostile_control']})
 clients.append(row)
paths=[blind_path,'benchmark-clients/manifest-v31.json',geom_path,
 'campaign-code/theory357/geometry/exact-probes-v2.json','campaign-code/theory357/geometry/input-pins.json',
 'campaign-code/theory357/poly-work2/receiver-results.md','campaign-code/theory357/gamma/questions-and-results.json',
 'campaign-code/theory357/review/gamma-review.json','theory357-gamma-observers.md','theory357-gamma-regularity.md']
paths += [c['spec_file_pin']['path'] for c in blind['clients']]
packet={'schema':'Theory357ConditionedHalo-v1','campaign':'Theory357','baseline_commit':blind['repository_commit'],
 'benchmark_registry_version':31,'benchmark_registry_digest':manifest['digest'],'blind_packet_sha256':sha(blind_path),
 'pins':{p:sha(p) for p in paths},'automatic_promotions':0,'role':'conditioned sentinel and bounded typed-trigger attacker',
 'fresh_role_boundary':'Original blind packet remained frozen beforeliterature; this new conditioned pass sees all new campaign candidates.',
 'clients':clients,'checks':{'clients':4,'open_gate_count':15,'hard_discharges':0,'native_partial_receivers':sum(len(c['new_native_partials']) for c in clients),
 'all_residual_digests_unchanged':all(c['residual_digest_after']==c['residual_digest_before'] for c in clients),
 'all_guard_digests_unchanged':all(c['guard_digest_after']==c['guard_digest_before'] for c in clients)},
 'bounds':'Cheapallfour sentinel plus boundedCM/Gale/building/pointprism/moment attacks using frozenexactcompanions/writtenproofs; nofull searchorgeneral gate proof.',
 'authority':'advisory typed receipts; root manually adjudicates scoped completion andpublication; no automatic benchmark promotion',
 'nonclaims':['No unchanged-client route exhaustion','No whole-client discharge','No arbitrary source-card-to-receiver cast']}
packet['canonical_self_digest']=canon(packet)
for p in [OUT/'packet.json',ROOT/'theory357-conditioned-halo.json']:p.write_text(json.dumps(packet,indent=2,sort_keys=True)+'\n')
text='''# Theory357 conditioned benchmark halo

All four v31 clients received a conditioned sentinel and bounded typed attacks.
All15 hard gates, residual digests and guard digests remain unchanged and open;
automatic_promotions=0. Root adjudication is required for any scoped instance.

The strongest Hodge partials are actual non-permutation CM cycle parts and
a fullH2 Gale graph action on one Fermat quadric. The actual SL3 rational
building/real-boundary map preserves incidence and twists on its declared
receiver. A genuine cyclotomic Ainf point now realizes finite filtered
matching; it supplies no solid/completed perfectoid comparison. The signed
moment primitive and new Gamma channels/observers leave the categorical
carrier, brane response and nonlinear naturality adapters missing.

These contacts enrich the primary research frontier without replacing it.
Exact missing inputs, source/target sorts, attacks, hostile controls and all
15 gate IDs are preserved in theory357-conditioned-halo.json. The Gamma
claims use the separately pinned independent review, not finite tests as
proof of analytic or categorical assertions.
'''
(OUT/'summary.md').write_text(text);(ROOT/'theory357-conditioned-halo.md').write_text(text)
print(json.dumps({'clients':4,'open_gates':15,'hard_discharges':0,'digest':packet['canonical_self_digest']},indent=2))
