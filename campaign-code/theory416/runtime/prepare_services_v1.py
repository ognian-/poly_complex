"""Prepare four strict candidates; never mutate the admitted service registry."""
from common_v1 import *
import copy, datetime

AN = 'campaign-code/theory416/analytic/'
MK = 'campaign-code/theory416/root/marking/'
RT = 'campaign-code/theory416/runtime/'

def main():
    source_path = '../openai/math/preprints/Finite-Instructions-and-Solenoidal-Shear-Flows-September-27-2026/build/main.tex'
    raw = (ROOT / source_path).read_bytes()
    source_ref = dict(path=source_path, bytes=len(raw), sha256=sha256(raw).hexdigest())
    put('source-read-v1.json', dict(schema='Theory416RuntimeSourceRead-v1', source_id='OAI376', source=source_ref,
        anchor=dict(lines=[145,285], lemma='Finite recording table', equation='eq:count'),
        read_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(), blind_root_receipt=pin('campaign-code/theory416/root/blind-adjudication-v1.json'),
        frozen_question=pin(D/'question-proposal-freeze-v1.json'),
        chronology='Producer and predecessor implementations were visible before direct source inspection. Direct source body was read after frozen blind receipt and before new native continuation implementation. No first-origin discovery credit.',
        receiver_transfer='Checkpoint invariant, full instruction history, inverse-row uniqueness and exact sum cost transferred into history-preserving native continuation followed by principal114 constructor.',
        unchanged_source_producer_credit=0, new_application_only=True, automatic_promotions=0))
    specs = [
        dict(family='recorder-resume', entrypoint=RT+'recorder_accounted_v1.py', function='execute', environment='python',
             input_schema='Theory416RecorderResumeRequest-v1', output_schema='Theory416AccountedRecorderResumeOutput-v1', max_input_bytes=2000000,
             deps=[AN+'recorder_resume_v1.py','campaign-code/theory415/integral-history/binary_multiplication_recorder_v1.py',RT+'common_v1.py'],
             guards=['Operands genuine integers 0..255; budget 1..20000000; complete replay-reachable checkpoint with strict scalar/list types.','Initial replay, final replay, speculative budget probes and literal recorder transitions charged separately. Partial has no product certificate.']),
        dict(family='principal114', entrypoint=MK+'catalog_principal114_v1.py', function='construct', environment='python',
             input_schema='Theory416Principal114Request-v1', output_schema='Theory416Principal114Response-v1', max_input_bytes=20000,
             deps=[MK+'principal114-dependencies-v1.json',MK+'principal114-compilation-v1.json',MK+'section-and-family-derivations-v1.md'],
             guards=['Exactly192 bounded genuine integers, fixed original K3 and individual algebraic places.','Rank114 generated lattice only; remaining60 full-catalog relations unconstructed; no original312 or arbitrary CH2 claim. Exact determinant DAGs preserved.']),
        dict(family='quantum-haar', entrypoint=AN+'quantum_haar_v1.py', function='evaluate', environment='sage',
             input_schema='Theory416QuantumHaarRequest-v1', output_schema='Theory416QuantumHaarOutput-v1', max_input_bytes=4096,
             deps=['campaign-code/theory361/run-python.sh'],
             guards=['Actual81 head, matrix-unit jump realization, UHF Gamma-DX coupling; canonical rational 0<t<=16.','Complete lower bound for positive t; complete upper only t>1. Classical order may not substitute.']),
        dict(family='shape-mellin', entrypoint='campaign-code/theory416/root/analytic-service-repair/selected_shape_mellin_v2.py', function='evaluate', environment='sage',
             input_schema='Theory416ShapeMellinRequest-v1', output_schema='Theory416ShapeMellinOutput-v2', max_input_bytes=4096,
             deps=[AN+'selected_shape_mellin_v1.py','campaign-code/theory412/analytic/regularized_normalizer_v1.py','campaign-code/theory361/run-python.sh'],
             guards=['Original k1 r2 selected law; q=shape, u[1/4,12], shape[1/2,4], requested final absolute error[1e-7,1e-2].','Final quotient radius checked; bounded normalizer may refuse. No general complex Mellin strip or arbitrary precision.'])]
    data = read(MK+'principal114-compilation-v1.json')
    # Exercise a new cofactor direction and an old generator simultaneously.
    r = [3*a - 2*b for a,b in zip(data['relation_basis'][90],data['relation_basis'][3])]
    initial = read(AN+'recorder-resumed-request-v1.json')
    requests = {
        'recorder-resume': dict(initial, additional_recorder_budget=175000),
        'principal114': dict(schema='Theory416Principal114Request-v1', receiver='Theory416-actual-catalog192-rank114-retained-individual-places', divisor_coefficients=r),
        'quantum-haar': dict(schema='Theory416QuantumHaarRequest-v1', receiver='actual81-matrix-unit-head-UHF-Gamma-DX-coupling',time='7/4'),
        'shape-mellin': dict(schema='Theory416ShapeMellinRequest-v1',receiver='original-k1-r2-Gamma-selected-law',u='5',shape='3/2',absolute_error='1/1000000')}
    services=[]; malformed=[]
    for s in specs:
        proof = MK+'section-and-family-derivations-v1.md' if s['family']=='principal114' else AN+'primary-proofs-v1.md'
        deps=closure([s['entrypoint'],proof,*s['deps']])
        man={k:s[k] for k in ['family','entrypoint','function','input_schema','output_schema','max_input_bytes']}
        man['dependencies']=deps
        m=put(s['family']+'-dependencies-v1.json',man)
        wrapper=D/(s['family'].replace('-','_')+'_service_v1.py')
        wrapper.write_text('from strict_adapter_v1 import main\nif __name__ == "__main__":\n    raise SystemExit(main('+repr(m['path'])+','+repr(m['sha256'])+'))\n')
        row={k:s[k] for k in ['family','entrypoint','function','environment','input_schema','output_schema','max_input_bytes','guards']}
        row.update(id='t416-'+s['family']+'-checked-v1',name='Theory416 '+s['family'],implementation=pin(wrapper),dependency_manifest=m,
            dependencies=[pin(D/'strict_adapter_v1.py'),pin(D/'common_v1.py'),m]+deps,evidence=[pin(proof)],arguments=['--input','{input}'],
            timeout_seconds=180,capability='checked-instance',native_source_port=False,native_composable=False,automatic_promotions=0,
            authority='Candidate detached checked instance; independent runtime and mathematical review plus root admission required.')
        request=requests[s['family']]
        row['runtime_changed']=put('requests/'+s['family']+'-changed-v1.json',request)
        hostile=copy.deepcopy(request)
        if s['family']=='recorder-resume':hostile['checkpoint']['history'][2][1]='R'
        else:hostile['receiver']='unproved-substituted-receiver'
        row['hostile']=put('requests/'+s['family']+'-hostile-v1.json',hostile)
        if s['family']=='recorder-resume':row['bounded_partial']=put('requests/recorder-resume-partial-v1.json',dict(request,additional_recorder_budget=1))
        if s['family']=='principal114':
            # An actual class-zero direction outside114 is searched from pinned
            # full relation data in the execution suite, not guessed here.
            nonrel=dict(request,divisor_coefficients=[1]+[0]*191)
            row['nonrelation']=put('requests/principal114-nonrelation-v1.json',nonrel)
        services.append(row)
        raw=json.dumps(request)
        bad={'duplicate':raw[:-1]+',"schema":"'+s['input_schema']+'"}', 'nonfinite':'{"schema":"'+s['input_schema']+'","x":NaN}',
             'extra':json.dumps(dict(request,unannounced=True)), 'oversize':' '*(s['max_input_bytes']+1),
             'deep':'['*20+'0'+']'*20, 'wrong-schema':json.dumps(dict(request,schema='UnverifiedNativeOutput416'))}
        for name,text in bad.items():
            p=D/'requests'/(s['family']+'-'+name+'-v1.json');p.write_text(text+'\n')
            malformed.append(dict(id=s['family']+'-'+name,family=s['family'],input=pin(p)))
    contracts=put('candidate-service-contract-proposals-v1.json',dict(schema='Theory416CandidateServiceContracts-v1',services=services,root_adjudicated=False,automatic_promotions=0))
    cfg=read(D/'search-current-snapshot-v1.json');old=read(cfg['checked_source_services']['manifest']['path']);reg=copy.deepcopy(old)
    reg['services']+=services
    reg.update(root_adjudicated=False,candidate_registry=True,automatic_promotions=0,inherited_services=len(old['services']),new_services=len(services),previous_registry=cfg['checked_source_services']['manifest'],root_admission_pending=True)
    put('proposed-service-registry-v1.json',reg)
    put('detached-suite-v1.json',dict(schema='Theory416DetachedSuite-v1',before_execution=True,contracts=contracts,malformed_cases=malformed,automatic_promotions=0))
    put('geometry-service-decision-v1.json',dict(schema='Theory416GeometryRuntimeDecision-v1',candidate_packet=pin('campaign-code/theory416/geometry/service-candidates-v1.json'),adapters_added=0,
        reason='Eight bounded geometry programs have no mutable request/response service contracts. Wrapping their cached or fixed outputs would not expose a new receiver constructor. Preserve their independent mathematical review and require input parameterization before a runtime service.',automatic_promotions=0))
    print('Prepared',len(services),'new services, preserved',len(old['services']),'inherited rows')

if __name__=='__main__':
    main()
