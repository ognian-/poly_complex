"""Validate final advisory references and seal only owned bounded artifacts."""
from common_v1 import *
import ast

def main():
    T=ROOT/'campaign-code/theory416/trajectory';validated={}
    def pins(obj):
        if type(obj)is dict:
            if {'path','bytes','sha256'}<=obj.keys()and type(obj['path'])is str:
                p=Path(obj['path'])
                if not p.is_absolute()and '..' not in p.parts:
                    key=(obj['path'],obj['bytes'],obj['sha256'])
                    if key not in validated:checked(obj);validated[key]=True
                else:
                    # External source-body pins are read-only provenance and
                    # occur only in source packets, not executable dep specs.
                    q=ROOT/p;raw=q.read_bytes()
                    assert len(raw)==obj['bytes']and sha256(raw).hexdigest()==obj['sha256'],obj['path']
            for value in obj.values():pins(value)
        elif type(obj)is list:
            for value in obj:pins(value)
    role=read(D/'publication-role-map-v2.json');pins(role)
    for r in role['roles'].values():pins(read(r['path']))
    for n in ['runtime-literal-coverage-v2.json','literal-variant-passes-v2.json','source-consumer-passes-v2.json','discovery-consumer-passes-v2.json',
              'consumer-handoff-v2.json','proposed-records-v2.json','advisory-packet-v2.json','search-feedback-v2.json',
              'candidate-service-contract-proposals-v2.json','proposed-service-registry-v2.json','native/candidate-admission-v2.json']:
        pins(read(D/n))
    for c in read(T/'canonical-trajectories-v2.json.gz')['records']:
        for r in c['policy_companions']:pins(read(r['path']))
    cfg=read(D/'search-current-snapshot-v1.json');old=read(cfg['checked_source_services']['manifest']['path'])
    reg=read(D/'proposed-service-registry-v2.json')
    assert reg['services'][:270]==old['services'] and len(reg['services'])==275
    assert len(read(D/'runtime-literal-coverage-v2.json')['rows'])==23
    assert len(read(D/'literal-variant-passes-v2.json')['rows'])==10
    assert len(read(D/'discovery-consumer-passes-v2.json')['rows'])==8
    assert len(read(D/'source-consumer-passes-v2.json')['rows'])==4
    assert read(D/'native-api-review-v2.json')['actual_native_checker_calls']==18
    evaluation=read(T/'evaluation-v2.json');assert evaluation['canonical_cases']==36 and evaluation['raw_trajectory_records']==72
    assert evaluation['readiness_gate'] is False
    scripts=[]
    for directory in [D,T]:
        for p in directory.rglob('*.py'):
            ast.parse(p.read_text(),filename=str(p));scripts.append(str(p.relative_to(ROOT)))
    validation=put('validation-v1.json',dict(schema='Theory416RuntimeValidation-v1',status='PASS',automatic_promotions=0,
        final_role_map=pin(D/'publication-role-map-v2.json'),unique_current_pins_verified=len(validated),parsed_python_files=len(scripts),
        inherited_registry_prefix_exact=True,literal_bindings=23,literal_variants=10,source_consumers=4,discovery_consumers=8,
        canonical_cases=36,raw_actual_trajectories=72,independent_review_required=True,root_admission_performed=False,
        recurrent_lanes=dict(trajectory='Fresh actual deterministic evaluation; no model training/readiness.',
            source_to_execution='Direct OAI376 source read and new native checkpoint/cost transfer,18/56 estimated substantive units.',
            benchmark='Root frozen four-client blind packet consumed; native outputs do not discharge benchmark gate types.'),
        qualification='v2 reference projections canonicalize paths only; historical v1 arithmetic and execution receipts remain immutable.'))
    files=[]
    for directory in [D,T]:
        for p in sorted(directory.rglob('*')):
            if p.is_file() and '__pycache__'not in p.parts and p.name!='seal-v1.json':files.append(pin(p))
    put('seal-v1.json',dict(schema='Theory416RuntimeSeal-v1',status='PASS',validation=validation,files=files,
        owned_directories=['campaign-code/theory416/runtime','campaign-code/theory416/trajectory'],automatic_promotions=0,
        authoritative_edits=0,public_admission_performed=False,independent_review_required=True))
    print('PASS',len(validated),'unique current pins;',len(scripts),'Python files;',len(files),'sealed owned artifacts')

if __name__=='__main__':main()
