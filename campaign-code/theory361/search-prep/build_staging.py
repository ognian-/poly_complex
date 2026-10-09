#!/usr/bin/env python3
"""Prepare reviewable files only below search-prep/staged; never install them.

Pure JSON/AST ingress avoids executing a constructor or importing Sage. Root
must review/admit the rows, install the drafts and freeze/activate separately.
"""
import argparse
import ast
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[2]
STAGE=HERE/'staged'
PARENT='adjudication/theory360/manifest.json'


def raw(path):
    staged=STAGE/path
    return (staged if staged.is_file() else ROOT/path).read_bytes()


def read(path): return json.loads(raw(path))
def pin(path): return dict(path=path, sha256=sha256(raw(path)).hexdigest())


def write(path, value):
    target=(STAGE/path).resolve()
    if not target.is_relative_to(STAGE): raise ValueError('staging path escaped')
    data=value if type(value) is bytes else (json.dumps(value, indent=2, sort_keys=True)+'\n').encode()
    target.parent.mkdir(parents=True, exist_ok=True)
    if target.exists() and target.read_bytes() != data:
        raise ValueError('refuse changed staged draft; use a fresh --stage path: '+path)
    target.write_bytes(data)


def literal_ast(node, names):
    if isinstance(node, ast.Name) and node.id in names: return names[node.id]
    if isinstance(node, ast.Constant): return node.value
    if isinstance(node, (ast.List, ast.Tuple)): return [literal_ast(v, names) for v in node.elts]
    if isinstance(node, ast.Call) and isinstance(node.func, ast.Name) and node.func.id == 'dict' and not node.args:
        return {kw.arg: literal_ast(kw.value, names) for kw in node.keywords}
    if isinstance(node, ast.Dict):
        return {literal_ast(k, names): literal_ast(v, names) for k, v in zip(node.keys, node.values)}
    raise ValueError('fixture changed beyond safe literal AST subset: '+ast.dump(node))


def fixture(path, **parameters):
    tree=ast.parse((ROOT/path).read_text())
    clock_tree=ast.parse((ROOT/'apoly/theory360_mellin.py').read_text())
    clock=next(ast.literal_eval(n.value) for n in clock_tree.body if isinstance(n, ast.Assign) and any(isinstance(t, ast.Name) and t.id == 'CLOCK' for t in n.targets))
    names=dict(CLOCK=clock)
    for node in tree.body:
        if isinstance(node, ast.Assign):
            try: value=ast.literal_eval(node.value)
            except (ValueError, TypeError): continue
            for target in node.targets:
                if isinstance(target, ast.Name): names[target.id]=value
    fn=next(n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name == 'fixture')
    names.update({arg.arg: literal_ast(default, names) for arg, default in zip(fn.args.args[-len(fn.args.defaults):], fn.args.defaults)})
    names.update(parameters)
    returns=[n for n in fn.body if isinstance(n, ast.Return)]
    if len(returns) != 1: raise ValueError('literal fixture return required')
    return literal_ast(returns[0].value, names)


def validate_ready():
    ready=['campaign-code/theory361/root-review-ready-v1.json',
           'campaign-code/theory361/root-native-period/review-ready-v1.json',
           'campaign-code/theory361/root-native-work2/review-ready-v1.json',
           'campaign-code/theory361/root-eml-stein/review-ready-v1.json']
    for path in ready:
        manifest=read(path)
        for ref in manifest.get('pins', manifest.get('paths', [])):
            if pin(ref['path'])['sha256'] != ref['sha256']:
                raise ValueError('changed frozen review-ready bytes: '+ref['path'])
    return [pin(path) for path in ready]


def prepare(args):
    ready=validate_ready()
    spec=json.loads(Path(args.spec).read_text())
    profiles=deepcopy(spec['profiles'])
    if len(profiles) != 11 or len({p['interface'] for p in profiles}) != 8:
        raise ValueError('reviewed eight-port/eleven-profile scope required')
    parent=read(PARENT)
    prefix=raw(parent['records']['path'])
    inherited=[json.loads(line) for line in prefix.splitlines()]
    if len(inherited) != 69 or not prefix.endswith(b'\n'):
        raise ValueError('complete newline-terminated69-row parent required')
    pins={ref['path']: ref for ref in parent['pins']}
    rows=[]
    for p in profiles:
        if p['input_path'] is None:
            module='apoly/theory361_clock_cells.py' if p['profile'] == 'clock-cells' else 'apoly/theory361_crossed_carrier.py'
            parameters={} if p['profile'] == 'clock-cells' else dict(probe='complex-density-transfer' if p['profile'] == 'crossed-density' else 'trace-and-domain')
            p['input_path']='campaign-code/theory361/search-fixtures/'+p['profile']+'-input.json'
            write(p['input_path'], fixture(module, **parameters))
            p['fixture_origin']=pin(module)
        packet=read(p['input_path'])
        expected=read(p['expected_output_path'])
        if packet.get('input_sort') != p['input_sort'] or type(packet.get('automatic_promotions')) is not int or packet['automatic_promotions'] != 0:
            raise ValueError('literal reviewed input mismatch: '+p['profile'])
        if expected.get('accepted') is not True or expected.get('input_sort') != p['input_sort'] or expected.get('output_sort') != p['output_sort'] or type(expected.get('automatic_promotions')) is not int or expected['automatic_promotions'] != 0:
            raise ValueError('frozen expected-output mismatch: '+p['profile'])
        native=p['native_binding']
        obj='input_t361_'+p['profile']
        write(native['input_path'], [dict(id=obj, type=p['input_sort'], value=packet)])
        write(native['request_path'], dict(interface=p['interface'], inputs=[obj]))
        write(native['goal_path'], dict(label=p['interface'], output_type=p['output_sort'], accepted_statuses=['constructed', 'obstructed'], alternatives=[dict(rule=p['interface'], inputs=[dict(object=obj)])]))
        evidence=[pin(path) for path in (p['input_path'], p['expected_output_path'], p['proof_path'])]
        if 'fixture_origin' in p: evidence.append(p['fixture_origin'])
        row=dict(schema='Theory361ManualReceiverBinding-v1', id='t361-binding-'+p['profile'],
                 title='Actual '+p['profile']+' construction', receiver='literal '+p['input_sort'],
                 tags=p['tags'], native_binding=native, evidence=evidence,
                 mathematical_family=p['mathematical_family'],
                 authority_class='root-adjudicated scoped written proofs and independently reconstructed finite inputs',
                 guards=['literal actual operands and exact coefficient/branch/orientation/state/domain guards',
                         'written geometry/analysis and native finite arithmetic retain separate authority',
                         'no source-card cast, inferred input, standing-target cast or automatic receiver adapter'],
                 residual='Complete original parent/facet debt retained in theory361-commitment-adjudication-v2.json',
                 adjudicated_by='root', source_card_cast=False,
                 universal_benchmark_discharge=False, automatic_promotions=0)
        rows.append(row)
        for ref in evidence+[pin(native[k]) for k in ('input_path', 'request_path', 'goal_path')]: pins[ref['path']]=ref
    record_path='adjudication/theory361/records.jsonl'
    suffix=b''.join((json.dumps(row, sort_keys=True)+'\n').encode() for row in rows)
    write(record_path, prefix+suffix)
    write('adjudication/theory361/manifest.json', dict(
        schema='Theory361ManualReceiverRegistry-v1', parent_manifest=pin(PARENT),
        records=pin(record_path), pins=sorted(pins.values(), key=lambda r:r['path']),
        inherited_records=69, inherited_prefix_bytes=len(prefix), inherited_prefix_sha256=sha256(prefix).hexdigest(),
        new_records=11, record_count=80, new_native_interfaces=8,
        adjudicated_by='root', automatic_promotions=0))
    profile_path='campaign-code/theory361/native-profiles.json'
    write(profile_path, dict(schema='Theory361LiteralProfiles-v1', profiles=[dict(row, service_function=p['service_function'], expected_output_path=p['expected_output_path']) for row,p in zip(rows,profiles)],
                            companion_receipts_not_independent_families=True,
                            family_grouping=spec['family_grouping'], automatic_promotions=0))
    for source in (HERE/'templates/apoly').glob('*.py'):
        ast.parse(source.read_text())
        write('apoly/'+source.name, source.read_bytes())
    config=read('theory360-search-current-v2.json')
    config.update(backend='theory361_live_search_current', entrypoint='apoly/theory361_search.py',
                  data=dict(atlas=args.atlas, grammar=args.grammar, coordinates=args.coordinates,
                            registry=config['data']['registry']),
                  current_root_adjudication=args.adjudication,
                  current_context_publication=args.publication,
                  status='Theory361 scoped actual constructions; complete original parents and standing gates retained')
    config['manual_receiver_bindings'].update(manifest='adjudication/theory361/manifest.json', records=80,
                                             native_interfaces=len({r['native_binding']['interface'] for r in inherited+rows}),new_native_interfaces=8)
    config['retained_question_context'].update(manifest=args.context)
    if (ROOT/args.context).is_file():
        context=read(args.context)
        config['retained_question_context']['original_questions']=len(context['rows'])
        config['retained_question_context']['source_parent_associations']=sum(len(r.get('source_ids',[])) for r in context['rows'])
    config['reviewed_portable_native_contracts'].update(manifest='theory361-mechanism-contracts.json', contracts=22, new_contracts=8)
    config['source_context_manifest']='theory361-source-context-manifest-v2.json'
    config['source_context_refinement']='theory361-source-context-refinement.json'
    config['candidate_evidence_refinement']='theory361-candidate-evidence-refinement.json'
    config['literal_profiles']=profile_path
    config['bindings_module']='theory361_adjudication'
    config['runtime_revision']=dict(version=1, actual_native_ports_changed=True, new_ports=8, new_profiles=11,
                                    goal_convention='constructed+obstructed; each positive fixture must construct',
                                    automatic_promotions=0)
    config['documentation_revision']=dict(version=1, manual_snapshot='theory361-search-manual.md',
                                           previous_configuration=pin('theory360-search-current-v2.json'),
                                           history_manual='theory360-search-manual-v2.md',operational_backend_and_data_changed=True)
    config['recurrent_lanes']=dict(blind='campaign-code/theory361/blind/freeze-manifest.json',
                                   conditioned='halo-deltas/theory361/manifest.json',trajectory='theory361-policy-lane.json',
                                   readiness='closed',automatic_promotions=0)
    write('theory361-search-current.json', config)
    manual=(HERE/'manual-draft.md').read_bytes()
    write('theory361-search-manual.md', manual)
    files=sorted(str(p.relative_to(STAGE)) for p in STAGE.rglob('*') if p.is_file())
    write('campaign-code/theory361/search-staging-receipt.json',dict(
        schema='Theory361SearchStagingReceipt-v1', automatic_promotions=0, installed=False,
        service_activation='PENDING', immutable_review_ready=ready,
        inherited_registry_prefix=pin(parent['records']['path']),
        inherited_records=69, new_profiles=11, new_ports=8,
        files=[pin(path) for path in files],constructor_calls=0,
        required_root_review='Root owns admissions and installation; draft metadata does not promote claims'))
    print('STAGED80 rows with exact69-row prefix;8 ports;11 profiles;0 constructor calls;PENDING')


if __name__ == '__main__':
    parser=argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--stage', default=str(STAGE))
    parser.add_argument('--spec', default=str(HERE/'profile-spec.json'))
    parser.add_argument('--atlas', default='atlas-deltas/theory361-current/atlas/manifest.json')
    parser.add_argument('--grammar', default='atlas-deltas/theory361-compact/grammar-manifest.json')
    parser.add_argument('--coordinates', default='theory361-compact-coordinate-delta.json')
    parser.add_argument('--context', default='theory361-question-context-v2.json')
    parser.add_argument('--adjudication', default='theory361-commitment-adjudication-v2.json')
    parser.add_argument('--publication', default='theory361-current-context-publication.json')
    args=parser.parse_args()
    STAGE=Path(args.stage).resolve()
    if not STAGE.is_relative_to(HERE): raise ValueError('stage must remain below search-prep')
    prepare(args)
