"""Freeze conditioned questions after root admission, before public execution."""
from runtime_common_v1 import *
import argparse, copy

def main():
    ap = argparse.ArgumentParser(); ap.add_argument('--config', required=True); args = ap.parse_args()
    cfg = read(args.config); reg = read(cfg['checked_source_services']['manifest'])
    admission = read(cfg['checked_source_services']['admission'])
    assert admission['adjudicated_by'] == 'root' and admission['status'] == 'ADMITTED-CHECKED-INSTANCES'
    rows = [r for r in reg['services'] if r['id'].startswith('t385-')]
    assert {r['id'] for r in rows} == set(GROUPS)
    analytic = {s['service_id']: s for s in read('campaign-code/theory385/review-analytic/reviewed-service-contracts-v1.json')['services']}
    cases = []
    def add(row, role, data, expected_status='checked', terminal='validated', inherited=None):
        name = row['id'] + '--' + role; out = HERE / 'inputs' / (name + '.json')
        if out.exists():assert read(out)==data
        else:write(out, data)
        family, question = GROUPS[row['id']]
        cases.append(dict(id=name, service=row['id'], canonical_family=family, question=question,
                          role=role, input=pin(out), expected_status=expected_status,
                          expected_terminal=terminal, inherited_fixture=inherited))
    for row in rows:
        for role in ('positive', 'changed', 'hostile'):
            ref = row.get(role + '_example', row.get(role + '_input'))
            if ref is None and row['id'] in analytic:
                ref = analytic[row['id']][role + '_input']
            if ref is None and row['id'] in {'t385-local','t385-law','t385-jets','t385-exterior','t385-transpose','t385-sevenary'} and role=='hostile':
                ref=pin('campaign-code/theory385/integral-history/'+row['id'].removeprefix('t385-')+'-hostile-bool-input-v1.json')
            if ref is None and row['id']=='t385-cm-solid-prefix' and role=='hostile':
                ref=read('campaign-code/theory385/root/prismatic/candidate-service-v2.json')['hostile_example']
            if ref is None and row['id'] == 't385-geometry-k3-clifford-component-v1' and role == 'hostile':
                data = read(row['positive_example']); data['d'] = True
            else:
                assert ref is not None, (row['id'], role)
                data = read(ref)
            hostile = role == 'hostile'
            status = 'checked' if row['id'] == 't385-stein' else ('guard-rejected' if hostile else 'checked')
            add(row, role, data, status, 'invalid' if hostile else 'validated', ref)
    def get(key):
        return next(r for r in rows if r['id'] == key)
    def positive(key):
        return read(next(c['input'] for c in cases if c['service'] == key and c['role'] == 'positive'))
    row=get('t385-gamma'); d=positive(row['id']); d['prefixes']=[[0]*len(x) for x in d['prefixes']]
    add(row, 'stopped-fallback', d, terminal='useful-partial')
    row=get('t385-angular'); d=positive(row['id']); d.update(q='99/20', amplitude='1/10000', ancilla_weight='1/3')
    add(row, 'unresolved-hessian', d, terminal='useful-partial')
    row=get('t385-stein'); d=positive(row['id']); p=d['source']['producer']; p.update(attempts=1, left_prefixes=[[0,0,0]], right_prefixes=[[0,0,0]])
    add(row, 'stopped-producer-fallback', d, terminal='useful-partial')
    d=positive(row['id']); d['source']['producer']['schema']='UnprovidedProducer-v1'
    add(row, 'hostile-structured-producer', d, terminal='invalid')
    d=positive(row['id']); d['source']['physical_source_claim']='certified-physical-independence'
    add(row, 'hostile-physical-independence', d, terminal='invalid')
    row=get('t385-local'); d=positive(row['id']); d['character']=[1,1,1,1]
    add(row, 'trivial-local-system', d)
    d=positive(row['id']); d['character']=[1,1,-1,1]
    add(row, 'shifted-negative-axis', d)
    missing=HERE/'inputs/missing-native-producer--hostile.json'
    write(missing, dict(schema='UnsuppliedNativeGeometricH1Source-v1', source_maps=None, target='four rational geometric H1 factors'))
    cases.append(dict(id='missing-native-producer--hostile', service=None, canonical_family='missing-native-producer-control',
                      question='Construct missing rational geometric H1 maps with native composition', role='hostile-native',
                      input=pin(missing), expected_status='bounded-no-path', expected_terminal='bounded-no-path'))
    b=read('theory385-baseline.json')
    write(HERE/'case-freeze-v1.json', dict(schema='Theory385RuntimeProspectiveCases-v1', status='FROZEN-BEFORE-PUBLIC-EXECUTION',
          baseline=pin('theory385-baseline.json'), repository_commit=b['repository_commit'], atlas=b['written_atlas'],
          grammar=b['written_grammar'], coordinates=b['coordinates'], inherited_registry=b['checked_services'],
          configuration=pin(args.config), registry=cfg['checked_source_services']['manifest'], root_admission=cfg['checked_source_services']['admission'],
          families=[dict(id=r['id'],canonical_family=GROUPS[r['id']][0],description=GROUPS[r['id']][1], input_schema=r['input_schema'],
                         output_schema=r['output_schema'], implementation=r['implementation']) for r in rows],
          cases=cases, policies=['typed-schema-then-id','lexical-overlap-then-id'], checker_budget_per_question=1,
          mathematical_family_count=len(set(x[0] for x in GROUPS.values())), blindness=False, training=False,
          learned_model=False, fixture_independence_claimed=False, automatic_promotions=0))
    print(json.dumps(dict(status='FROZEN', cases=len(cases), services=len(rows))))

if __name__=='__main__':main()
