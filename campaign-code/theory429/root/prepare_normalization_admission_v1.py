"""Root's explicit normalization of already adjudicated current receiver records."""
from pathlib import Path
import json,hashlib
R=Path(__file__).resolve().parents[3];D=Path(__file__).resolve().parent;P=D.parent/'publication-engineering'
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def put(n,j):
 p=D/n;assert not p.exists();p.write_text(json.dumps(j,indent=2)+'\n');return pin(p)
q=json.loads((D/'receiver-qualifications-v1.json').read_text());q['previous_qualification']=pin(D/'receiver-qualifications-v1.json');q['schema']='Theory429RootReceiverQualifications-v2'
q['decisions'] += [dict(id='initialized-machines-completion-precedence',record_ids=['t429-integral-choice'],tests=[40],decision='The individual initializedTheory411 head/tape machines are supplied and bound to both exactlaws. Old missing-initialization prose is superseded only there. Remaining are a COMBINED native joint-coupling instruction retaining bothregisters and the actual unread-source physicalclock; the standalone arithmetic decoder is not thatcombinedmachine.'),dict(id='common-time-kinematic-completion-precedence',record_ids=['t429-integral-choice','t429-analytic-physical'],tests=[36],decision='One time-dependent common-time kinematic carrier for all12actualendpoints is now supplied. The remaining common-time obligation is the ORIGINAL stationary forced/CK/PDE, pressure/boundary/thirdcoordinate and physicalclock realization, with required history/stateintertwining. The kinematic constructor is not missing.')]
qp=put('receiver-qualifications-v2.json',q)
a=json.loads((P/'root-inputs-v1/normalization-admission-template.json').read_text());m=json.loads((D/'mathematical-adjudication-v1.json').read_text())
a.update(root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,implementation=pin(P/'prepare_root_inputs_v2.py'),configuration=pin(P/'campaign_config_v1.py'),receiver_qualifications=qp,mathematical_adjudication=pin(D/'mathematical-adjudication-v1.json'),independent_reviews=m['independent_reviews'],record_families=m['record_families']);a.pop('missing_current_fields',None)
receivers={
'conductor-resolution':'Actual fixed-ambient local conductor A=Q[r,v,u,s], B=Q[r,t], v=t^m,u=rt,s=t^(m+1), and its unrestricted Artin module deformations.',
'theta':'Actual degree72 isogeny phi:G→F and degree81 theta cover h(x,y)=(9x,y-phi(x)), with retained periodmatrix[[-18,-36],[2,0]] and cyclicmod9kernelgeneratedby(0,1).',
'filtered-crystal':'Entire F-equivariant Hom from actual AS3 lift to specified A5 overunramifieddegree24 andJ7 overdegree12, with givenF,V and Hodgefiltrations.',
'moment':'Changed formal12dimensional cotangent double of the actual6dimensional Q(g) response L-infinity complex, gnonzero, with addeddualcohomology.',
'moment-homotopy':'Same changed12dimensional Q(g) cotangentdouble, perfectdegree-3chainpairing and explicitcycliccontraction; gnonzero.',
'cubic':'Five named additional DVRpaths on actual eightparameter cubic receiver exceptional a4=-1/3 locus, row-saturated quadratic limits.',
'mixed':'Actual9472secondgenerators and151552degree6multiples in128couplingcomponents, exactmod103ranklowerbounds on28components.',
'support':'Actual K3V²=t*z*(t²-z²)*(t²-4z²)-u6, original174catalogue and retainedNS18marking; actual12elementu/decksubgroup.',
'cm19':'Literal genus9curve W²=(Z-2)(D19(Z)+6), known realcyclotomicdegree9operator and goodordinaryreductions191/229.',
'cm15':'Actual C15:y²=x15-1 primitivefourfold withCMtype{1,2,4,7}, compared with chosen originalQ8abeliansurface H1donors.',
'cm11':'OrdinaryMilnorK2 of k(xP,xQ), k=F_(3^10), underactual C11×C11hyperelliptic xprojection toP1×P1.',
'conic':'Actual three completedK3phasepairs49/65,54/72,69/80 and their primitiveisotropicNSclasses.',
'prym':'Root actualgeometric C49rank24graphimage with its retainedS8observer; chosenoriginalQ8abeliansurfaces are separatecandidatecomparisoncarriers.',
'octic':'Actual smooth two-parameter degree8fourfold; retained original64primitivepresentations, six inverseplaneclasses, joint36algebraicspan and its union66 withold36.'}
for k,v in receivers.items():a['record_overrides']['t429-geometry-'+k]={'actual_receiver':v}
a['record_overrides']['t429-geometry-octic'].update(additional_consumer_test_ordinals=[79,88],additional_evidence=[pin(D.parent/'geometry/plane-transport-word-validation-v1.json')],callable_services=['t429-octic-primitive-plane-inverse-checked-v1'])
a['record_overrides']['t429-geometry-prym']['shared_mathematical_family']='RootC49producer consumedwithzeroindependentfamilycredit.'
a['record_overrides']['t429-geometry-moment-homotopy']['shared_mathematical_family']='Same actualcotangentdouble as geometry-moment; companionpairingcheck is notanotherindependentconstruction.'
a['record_overrides']['t429-root-octic-plane-cups-and-distinct-actions']={'callable_services':['t429-octic-plane-action-cup-checked-v1']}
a['record_overrides']['t429-root-typed-plane-construction-transport']={'authority_class':'root-adjudicated-scoped-typed-execution-and-software-boundary','remaining_operand':'Originalmarking, broaderpositive-lineage composition andlearnedranking evidence remain. Publicregistration/validation is separatelytracked in thiscampaign publication receipt.','next_exact_test':'Aftercurrentpublicvalidation, extendtypedcompositiononlywhenanotherreviewedgeometriccomparisonexists;retainexacttwo-childbudgetandsemanticguards.','callable_services':['t429-octic-equation-transport-pipeline-checked-v1']}
for name in ['period','entropy','af','gamma','pd','bits','npt']:a['record_overrides'].setdefault('t429-analytic-'+name,{})['callable_services']=['t429-'+name+'-checked-v1']
for name,service in [('q8','q8-integral-section'),('boundary','actual-boundary-density'),('choice','history-pair-prefix'),('postnikov','native-pi5-action')]:a['record_overrides'].setdefault('t429-integral-'+name,{})['callable_services']=['t429-integral-'+service+'-checked-v1']
a['test_overrides']={'36':dict(remaining_operand='Original forced/CK stationaryphysicalrealization, pressure/boundary/thirdcoordinate andclock, combinednativehistory-to-flow/stateintertwining. The common-time time-dependent endpointcarrier is supplied.',next_exact_test='Test the supplied common-time kinematiccarrier against one actualforced/CK/clockconstraint, keeping individual initializedmachines and arithmeticjointdecoder as distinctcompletedinputs.',additional_guards=['Completed kinematic common-timecarrier is not reopened by inheritedmissing-common-time prose.']), '40':dict(remaining_operand='COMBINED native joint-coupling instruction with bothregisters and actualunread-sourcephysicalclock; individualinitialized411head/tapemachinesare supplied.',next_exact_test='Compile one actualjointcoupling prefixstepinto a retainedtwo-registernativeinstruction,thencompareitsstate/clockwiththephysicalreceiver.',additional_guards=['Supplied individualinitializedmachines are completedoperands; arithmeticdecoder alone is notcombinednativeexecution.']), '87':dict(remaining_operand='Publicregistration/validationtrackedseparately; broaderpositive-lineagecomposition, originalmarking andlearnedranking evidence remain.',next_exact_test='Consume finalpublicexecutionreceipt andextendthetypedplanechainonlyafteranactualnewreviewedreceivercomparison.')}
a['root_reasoning']='Explicit35recordselection and30constructionclustersadmittedafterthreeindependentmathreviews. Mandatorynormalization/sign/marking/freshnesscorrections are pinned. GeometrycopiedIDs correctedappend-only. Individual411machines andcommon-timekinematicflowremaincompletedinputs. All originalbroadparentsremainpending.'
put('normalization-admission-v1.json',a)
print('Root normalization admission prepared with14explicitgeometryreceivers andcurrentcompletionprecedence.')
