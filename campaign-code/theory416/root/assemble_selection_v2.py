"""Serialize explicit root416 reviewed mathematics; no global publication.

Historical guard text is preserved by full references. Current qualifications
replace only the explicitly named completed subclauses, not their parents.
"""
from pathlib import Path
from hashlib import sha256
import argparse,json
R=Path(__file__).resolve().parents[3]
D='campaign-code/theory416/';H=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 p=Path(p);p=p.relative_to(R)if p.is_absolute()else p;b=(R/p).read_bytes()
 return dict(path=str(p),bytes=len(b),sha256=sha256(b).hexdigest())
def checked(x):
 y=pin(x['path']);assert (y['bytes'],y['sha256'])==(x['bytes'],x['sha256']),x['path'];return y
def ref(p,i):return dict(manifest=pin(p),json_pointer=f'/records/{i}',full_record_preserved=True)
def put(p,j):
 b=(json.dumps(j,indent=2,ensure_ascii=False,sort_keys=True)+'\n').encode();f=R/p
 assert not f.exists()or f.read_bytes()==b,'Use a new immutable revision: '+p
 if not f.exists():f.write_bytes(b)

def build(revision,extras):
 reviews={'integral':D+'review-integral/adjudication-v1.json','geometry':D+'review-geometry/review-packet-v1.json','analytic':D+'review-analytic/advisory-packet-v1.json','root-marking':D+'review-marking/advisory-packet-v2.json','root-runtime':D+'review-runtime/advisory-review-v2.json'}
 for p in reviews.values():assert read(p)['automatic_promotions']==0
 for lane in ['root-marking','root-runtime']:
  j=read(reviews[lane]);assert j['status']=='PASS-ADVISORY'and j['independent_of_primary']is True
 assert read(H+'marking/anti-monodromy-certificate-v7.json')['status']=='ALL_THREE_LOOPS_CERTIFIED'
 paths={'integral':D+'integral/proposed-records-v1.json','geometry':D+'geometry/proposed-records-v1.json','analytic':D+'analytic/proposed-records-v1.json','root-marking':H+'marking/proposed-records-v1.json','root-runtime':D+'runtime/proposed-records-v3.json'}
 previous='campaign-code/theory415/root/selected-records-input-v2.json'
 old={r['ordinal']:r for r in read(previous)['records']};outline=read(H+'publication-outline-v1.json')
 extra=[]
 for p in extras:
  j=read(p);assert j['root_adjudicated']is True and j['adjudicated_by']=='root'and j['automatic_promotions']==0
  for x in j['evidence']:checked(x)
  extra.append((p,j))
 quals=[]
 def qualification(name,consumers,statement,remaining,evidence):
  quals.append(dict(id='t416-current-'+name,consumer_test_ordinals=consumers,completed_input=statement,qualification=statement,remaining_boundary=remaining,evidence=[pin(p)for p in evidence],full_parent_closed=False,automatic_promotions=0))
 qualification('principal132',[23,24,29,32,33,76,78,80,81,82,86,88],
 'The determinant support/Picard proof is reviewed and principal114 constructs the complete132 relation kernel; no further local cofactor review or construction is missing.',
 'Construct remaining60 full192 directions, original312 product witnesses, broader degree/precision bounds and actual family Chow composition.',[H+'marking/principal114-direct-checks-v1.json',D+'review-marking/advisory-packet-v2.json'])
 qualification('NS-geometric',[1,3,23,24,29,38,39,52,53,76,78,80,82,83,84,85,89],
 'Actual finite and outer loops now certify the full retained NS18 complement/gluing transport; image144, kernel16 nonabelian, marking covergenus49. The previous numerical-only transport boundary is superseded.',
 'Original relative18/special84/integral134, transcendentalrank4, marking-cover equations and function-level descent remain.',[H+'marking/anti-monodromy-certificate-v7.json',H+'marking/anti-monodromy-outer-certificate-v1.json',D+'review-marking/advisory-packet-v2.json'])
 qualification('CM11-seven',[31,43,47,68,69],
 'Actual divisor arithmetic selects the seven-primary kernel eigenlines[1,4]; no four-candidate selection debt remains on that exact receiver.',
 'Embedded three-primary Dieudonne/polarization maps, originaldelta7/state and properGysin comparisons remain.',[D+'review-geometry/review-packet-v1.json'])
 qualification('signed16-17',[5,39],
 'The actual signed16/17 matrices and primitive image argument now prove integralH4,H5,H6 vanish; these two bounded checkpoints are completed inputs.',
 'Uniformhigherstrands, signedF3/F3d and originalgeometric/cochain comparison remain.',[D+'review-integral/adjudication-v1.json'])
 qualification('cable-nonclosable',[7,9,10,12,37,55,56,59,61,64,75],
 'The same originalL2 cable action is not closable: fn tends0 while rho(E00)fn tends a nonzero fixed correction. The graph Hilbert star representation remains valid.',
 'An originalstate/energy/clock adapter or a different actualL2 representation must respect this obstruction.',[D+'review-analytic/advisory-packet-v1.json'])
 qualification('AS3-mod9',[26,27,31,42,43,48,51,68],
 'AS3 actualmod3 fullsixdimensional F,V/cup/deck are available. AffineB9 solves the equation but B9^3(y)-y=3mod9, so it is not an order3 lift.',
 'Global integralcrystal, saturatedbasis, originalquotients and derived/solid maps remain.',[D+'review-integral/adjudication-v1.json'])
 qualification('Mellin-final-error',[8,13,14,41,49,64],
 'The v1 output is a valid enclosure with normalizer-error input; only the separate v2 wrapper checks the final quotient radius. Hard inputs may be refused.',
 'Generalq/complexMellin, widerprecision and globalobserver/Fisher comparison remain.',[H+'analytic-service-repair/selected_shape_mellin_v2.py',D+'review-analytic/advisory-packet-v1.json'])
 qualification('NPT-segment',[9,45],
 'Allfive displayed states are positive; the1e-7 state isNPT, and thefour larger testedsteps arePPT. QuotientEP/D bounds sourcealpha withfactor1/2.',
 'ActualNPT constrainedoptimality or certified positiveMLSI remains.',[D+'review-analytic/advisory-packet-v1.json'])
 qualification('recorder-cost',[8,11,14,40,44,49,56,63,65,72,75,87],
 'Reachable continuation is checked; runtime accounts for both sourcehistoryreplays, actual seven-rule transitions and speculativebudgetprobes.',
 'Nativeiid bits, atomlessoutput, originalphysicalendpoints and clock remain.',[D+'review-runtime/advisory-review-v2.json',D+'review-analytic/advisory-packet-v1.json'])
 qualification('End-trace',[20,33,86],
 'TransportedEnd multiplication obeysLeibniz andassociativity, but an actualgradedcommutator hastrace2g; naive tracezero is not the required dgLie.',
 'Constructtracehomotopyfiber/highercoherences and originalFloer/physical insertionmaps.',[D+'review-geometry/review-packet-v1.json'])
 qualification('trajectory-terminal',[87],
 'Blanket authority_after metadata is qualified by terminalclass: invalid is guardrejection, bounded-no-path constructs nothing, partial checks only its actualsubdata.72traces quotientto36cases; trainingESS0 andreadinessclosed.',
 'Useful independently generalizing proposalpolicy, atomictransitivesnapshots and permanentABA detection remain.',[D+'review-runtime/terminal-authority-qualification-v1.json'])
 pp=H+f'current-producer-precedence-v{revision}.json'
 put(pp,dict(schema='Theory416CurrentProducerPrecedence-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,qualifications=quals,original_predicates_preserved=True,mathematical_adjudication=pin(H+'mathematical-adjudication-v1.md')))
 rows=[]
 for lane,p in paths.items():
  for i,c in enumerate(read(p)['records']):
   n=c['ordinal'];prev=old[n];statement=c['statement'];debt=c['remaining_operand'];nxt=c['next_exact_test']
   # Literal current corrections only. Original strings remain in candidate refs.
   substitutions={
    'fullNS8/index16 gluing':'comparison with completed fullNS18/index16 geometric transport',
    'fullNS8transport/index16gluing':'comparison with completed fullNS18transport/index16gluing',
    'Three proposed numerical loops yield integral NS18 isometries preserving the checked lattice data.':'Three actual certified generator loops and the outer loop give the full integral NS18 geometric monodromy, image144, preserving index16 gluing.',
    'a saturated candidate relation span growing from90 to114':'a reviewed saturated relation span growing from90 to114',
    'Certify the actual geometric continuation paths and full NS18 monodromy, then original relative18/special84/134 marked transport.':'Use the completed actual NS18 geometric monodromy and construct the original relative18/special84/134 marked transport.',
    'Complete/review the geometric Picard and exact support proof for the24 determinant functions; construct':'Use the reviewed geometric Picard and exact support proof for the24 determinant functions; construct',
   }
   for a,b in substitutions.items():statement=statement.replace(a,b);debt=debt.replace(a,b);nxt=nxt.replace(a,b)
   guards=['Fixed actual receiver, original coefficients, retained orientations/branches/places, grading, variance, domain and state are binding. Original full guards are preserved in exact candidate/opening references.',
    'Current explicit qualifications supersede only named completed subclauses. Every other original predicate, watched producer and broad parent remains.',
    'Written proof, exact and interval computation, separately callable service and native composition retain distinct authority. This scoped row has no native port or formal Lean theorem.',
    'Peer joins share their producer evidence; they are not independent experiments or missing-interface constructions.']
   ev=[checked(x)for x in c.get('evidence',[])]+[pin(reviews[lane]),pin(H+'mathematical-adjudication-v1.md'),pin(pp)]
   if isinstance(c.get('proof'),dict):ev.append(checked(c['proof']))
   for q in quals:
    if n in q['consumer_test_ordinals']:
     guards += [q['qualification'],'Remaining boundary: '+q['remaining_boundary']]
     ev += q['evidence']
   for ep,e in extra:
    if n in e['consumer_test_ordinals']:
     statement+=' '+e['accepted_statement'];guards+=e['guards'];nxt+=' '+e['next_exact_test'];ev+=[pin(ep)]+[checked(x)for x in e['evidence']]
   parents=list(dict.fromkeys(prev['parents']+c.get('parents',c.get('parent_commitment_ids',[]))))
   sources=list(dict.fromkeys(prev['source_action_ordinals']+c.get('source_action_ordinals',c.get('source_ids',[]))))
   rows.append(dict(schema='Theory416RootSelectedScopedRecord-v1',ordinal=n,id=c['id'],title=outline['titles'][str(n)],campaign='Theory416',lane=lane,integration_lane=lane,
    statement=statement,actual_receiver=c['actual_receiver'],inherited_receiver_description=c['actual_receiver'],guards=guards,remaining_operand=debt,next_exact_test=nxt,
    original_candidate_next_exact_test=c['next_exact_test'],original_candidate_remaining_operand=c['remaining_operand'],parents=parents,test_ordinals=[n],source_action_ordinals=sources,consumes_record_ids=[prev['id']],
    evidence=list({x['path']:x for x in ev}.values()),original_candidate=ref(p,i),full_original_record_refs=[ref(p,i)],full_original_guards_ref=dict(manifest=pin(p),json_pointer=f'/records/{i}',full_record_preserved=True),
    opening_test_ref=dict(manifest=pin(H+'execution-test-portfolio-v1.json'),json_pointer=f'/tests/{n-1}',full_record_preserved=True),current_receiver_ref=ref(previous,n-1),
    authority_class='reviewed-scoped-written-result-with-selective-exact-reconstruction',record_kind='scoped-result',status='ADMITTED-SCOPED-WITH-GUARDS',reviewed_verdict='admitted-with-explicit-receiver-qualifications',
    root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,full_parent_closed=False,native_ports=0,native_composable=False,semantic_executable=False,native_input_inferred=False,
    no_global_formal_proof_inferred=True,original_completion_tests_pending=True,independent_review_required=False,root_adjudication_required=False,
    independent_review_depth='Exact independent depth and its limits are retained in the named family review; consumer joins do not claim independent reproof.',
    callable_services=[],callable_service_admission='Separate exact runtime/root/public registry admission required; no native authority inferred from a written row.',continuity_association_boundary='Completed local producers become inputs; original compound predicates remain until exact independent closure.'))
 rows.sort(key=lambda r:r['ordinal']);assert [r['ordinal']for r in rows]==list(range(1,90))
 destination=H+f'selected-records-input-v{revision}.json'
 put(destination,dict(schema='Theory416RootSelectedRecords-v1',root_adjudicated=True,adjudicated_by='root',automatic_promotions=0,records=rows,current_qualifications=[pin(pp)]+[pin(p)for p,j in extra],publication_outline=pin(H+'publication-outline-v1.json'),fresh_reviews=[pin(p)for p in reviews.values()]))
 return pin(destination)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--revision',type=int,required=True);p.add_argument('--extra-admission',action='append',default=[]);a=p.parse_args();assert a.revision>0
 print(json.dumps(build(a.revision,a.extra_admission),indent=2))
