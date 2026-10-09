"""Root reviewed mechanism contracts and mathematical probe trajectories."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
import json
R=Path(__file__).resolve().parents[2]
def read(p):return json.loads((R/p).read_text())
def pin(p):return dict(path=p,sha256=sha256((R/p).read_bytes()).hexdigest())
def write(p,d):
 q=R/p;assert not q.exists(),p;q.write_text(json.dumps(d,sort_keys=True,indent=2)+'\n')
p='campaign-code/theory361/search-prep/profile-spec.json';profiles=read(p)['profiles'];contracts=deepcopy(read('theory360-mechanism-contracts.json')['contracts']);oldcount=len(contracts)
scopes={
'graph':('Actual closed graph-product family','Literal three root-curve loops, signs, placement, branches and retained native marking; source-premised angular comparison.','Primitivecycles outsidefamily, compactmarkedpositions, boundary/MHS map','theory361-period-adjudication.md'),
'complement':('Retained full complement fibre','Actual quotientZ84, normalizedblockchoices; ordinaryZ versus uniqueequivariant Z[1/3]; sparse64 pilot notfull2540expressionparser.','Geometricsections/integralMHS and integraldeckequivariance','theory361-period-adjudication.md'),
'changed_work2':('Sharp changed uniform and mixed Work2 cones','Every324f/486h0/integralJ0/85phaseconstraint; uniformboundedunbalanced orbalancedoppositesign common-sink equality.','General mixedsinkmismatch, arbitrary84/global polynomialdegree3','theory361-work2-adjudication.md'),
'heisenberg':('Actual central group/filtered comparison','Literal integralHeis multiplication/word orientation, boundedPBWweight2..4; writtenall-degreeproof separate; ordinary2adicpoint notprism.','Higherbar/Frobeniussemilinear maps, nativecommutatordisk andgeneralHseries','theory361-work2-adjudication.md'),
'crossed':('Actual diffuse crossed algebra and geometric seams','Allthreebranches, fullnormalizedmetricstate, retainedBorelselector, actualdeckGamma and finiteancilla map; notgeometricH1embedding.','Faithful smoothdomain/relativeE entropy and optimalcompleteconstant','campaign-code/theory361/root-crossed-carrier-proof.md'),
'clock_cells':('Actual clock cell enclosure','Original exponent/time/rate andtrueLaplace moments; dyadicoutwardquadrature andquadratic/highmomentbounds; no lawatoms.','Finecells/SteinMellincharts andgenuineFoxHidentity','campaign-code/theory361/root-clock-cells-proof.md'),
'algebraic_eml':('Operation-stable algebraic EML class','Positivecubic parameters andfiniteinversejet; constants/division/derivatives/noncritical generatedinverses; externalchartscertificate required.','Generalauxiliarygraphcompiler/criticalbranches anddistincttranscendentalgenerator','theory361-source-adjudication.md'),
'schwartz_stein':('Actual Schwartz pointwise operator hostile','LiteralprintedfiniteGamma operators d=n=alpha=s=1,x0, SchwartzflatGaussian test; pointwiseclaimonly.','Correctedprecomposition/expectationidentity and originalGammaSteinchart','theory361-source-adjudication.md')}
for fn,(title,guard,debt,proof) in scopes.items():
 ps=[x['native_binding']for x in profiles if x['service_function']==fn];assert ps
 contracts.append(dict(schema='Theory361ReviewedPortableMechanism-v1',id='t361-contract-'+fn,title=title,adjudicated_by='root',question=guard+' Can this mechanism transfer with a supplied changed receiver?',proposal='Retain every declared coefficient/domain/branch/orientation/variance/state/native-realization guard; supply exact new operands before probing.',native_probes=ps,receiver_guards=[guard],remaining_producer=debt,exact_feedback=pin(proof),visibility='searchable written atlas contract and explicitly supplied local literal probe; no inferred input',automatic_receiver_adapter=False,inherited56proposal_service_extension=False,automatic_promotions=0))
write('theory361-mechanism-contracts.json',dict(schema='Theory361ReviewedPortableContracts-v1',parent=pin('theory360-mechanism-contracts.json'),contracts=contracts,inherited_contracts=oldcount,new_contracts=8,total=len(contracts),automatic_promotions=0,proposal_service_extension=False,root_adjudication=pin('theory361-commitment-adjudication-v2.json')))
rows=[]
for x in profiles:
 rows.append(dict(schema='Theory361MathematicalTrajectory-v1',profile=x['profile'],mathematical_family=x['mathematical_family'],authority='root-adjudicated local mathematical result with independently reconstructed frozenprobe; software operational replay pending',question_and_proposal=pin('campaign-code/theory361/execution-scope.json'),source_search_before_choice=pin('campaign-code/theory361/root-search/retrieval.json') if x['service_function']in ['crossed','clock_cells','algebraic_eml','schwartz_stein']else pin('campaign-code/theory361/period-frontier/manifest.json')if x['service_function']in ['graph','complement']else pin('campaign-code/theory361/work2-frontier/manifest.json'),probe=pin(x['expected_output_path']),root_feedback=pin(scopes[x['service_function']][3]),native_binding=x['native_binding'],generated_companion_not_independent=True,operational_current_backend_evaluation='separate current361 runtime lane receipt, only afteractualexecution',learned_proposal=False,automatic_promotions=0))
write('theory361-mathematical-trajectories.json',dict(schema='Theory361CanonicalMathematicalTrajectories-v1',trajectories=rows,mathematical_family_upper_bound=len({r['mathematical_family']for r in rows}),independent_training_effective_sample_size=0,companion_leakage_audit='Sharedsource/ancestry/profilefamilies grouped; no labels/benchmarks used totrain orrank.',model=None,readiness_gate='closed',automatic_promotions=0))
print('PASS',oldcount,'inherited+8new reviewed contracts and11mathematicaltrajectories',len({r['mathematical_family']for r in rows}),'conservativegroups')
