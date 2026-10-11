"""Root-reviewed exporter: export frozen actual events, without running any checker.

Use --check-inputs alone for read-only validation. Publication requires explicit
--output-dir, --admission, --published-records and --manual-adjudication paths.
The admission JSON must pin evaluation, published_records and manual_adjudication
and declare root_adjudicated=true, export_allowed=true, training_allowed=false,
automatic_promotions=0. Dataset admission changes no event's mathematical status.
"""
from pathlib import Path
import argparse
import collections
import hashlib
import json

ROOT = Path(__file__).resolve().parents[3]
EVALUATION = 'campaign-code/theory377/trajectory/evaluation-v1.json'
TERMINALS = {'validated-scoped-computation': 'validated', 'invalid': 'invalid',
             'separator': 'separator', 'useful-partial': 'useful-partial'}


def canonical(value):
    # Match the original driver's state hash, including its default ASCII form.
    return json.dumps(value, sort_keys=True, separators=(',', ':'), allow_nan=False).encode()


def digest(value):
    return hashlib.sha256(canonical(value)).hexdigest()


def path(value):
    return (ROOT/value).resolve()


def pin(value):
    p = path(value)
    raw = p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)), bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())


def read(value):
    return json.loads(path(value).read_text())


def verify(ref):
    assert pin(ref['path']) == ref, 'Changed frozen input: '+ref['path']


def load_actual():
    evaluation = read(EVALUATION)
    verify(evaluation['freeze'])
    freeze = read(evaluation['freeze']['path'])
    for value in freeze.values():
        if isinstance(value, dict) and {'path','bytes','sha256'} <= value.keys():
            verify(value)
    baseline = read(freeze['baseline']['path'])
    assert evaluation['automatic_promotions'] == 0
    assert evaluation['independent_family_ESS'] == 1
    assert evaluation['training_effective_sample_size'] == 0
    assert not any(evaluation[k] for k in ('training','model_calls','RL','return_conditioned_training','readiness_gate'))
    assert not evaluation['temporal_holdout']['scored']
    assert not evaluation['whole_lineage_holdout']['scored']
    assert len(evaluation['runs']) == 2 and len(freeze['actions']) == 10
    assert {r['policy'] for r in evaluation['runs']} == {'typed_symbolic','uniform_fixed_seed'}
    grouped = collections.defaultdict(list)
    for ri, run in enumerate(evaluation['runs']):
        assert (run['checker_budget'],run['checker_calls'],run['arithmetic_calls']) == (10,10,7)
        assert len(run['events']) == 10
        assert sorted(e['action_index'] for e in run['events']) == list(range(10))
        assert collections.Counter(e['checker_result']['terminal'] for e in run['events']) == {
            'validated-scoped-computation':3,'invalid':4,'separator':1,'useful-partial':2}
        assert sum(e['checker_result']['arithmetic_calls'] for e in run['events']) == 7
        for si, event in enumerate(run['events']):
            i = event['action_index']
            assert event['state_hash'] == digest(event['state'])
            assert event['state']['typed_action'] == freeze['actions'][i]
            assert event['state']['environment'] == evaluation['freeze']
            assert event['state']['remaining_checker_budget'] == 10-si
            assert event['checker_calls'] == 1 and event['authority_mutations'] == 0
            grouped[i].append(dict(policy=run['policy'], step=si,
                json_pointer=f'/runs/{ri}/events/{si}', event=event))
    for occurrences in grouped.values():
        assert len(occurrences) == 2
        assert occurrences[0]['event']['checker_result'] == occurrences[1]['event']['checker_result']
    return evaluation, freeze, baseline, grouped


def export(evaluation, freeze, baseline, grouped, args):
    admission = read(args.admission)
    assert admission['root_adjudicated'] is True and admission['export_allowed'] is True
    assert admission['training_allowed'] is False and admission['automatic_promotions'] == 0
    for key, value in [('evaluation',EVALUATION), ('published_records',args.published_records),
                       ('manual_adjudication',args.manual_adjudication)]:
        assert admission[key] == pin(value), 'Admission must pin '+key
    published = read(args.published_records)
    record_list = published['records'] if isinstance(published,dict) else published
    theorem_id = 't377-native-integral-degree-two-stabilizers'
    matches = [r for r in record_list if r['id'] == theorem_id]
    assert len(matches) == 1 and not matches[0].get('full_parent_closed', False)
    evidence = dict(evaluation=pin(EVALUATION), environment_freeze=evaluation['freeze'],
        postpublication_export_admission=pin(args.admission), published_records=pin(args.published_records),
        manual_adjudication=pin(args.manual_adjudication), exporter=pin(str(Path(__file__).relative_to(ROOT))))
    family_id = 'marked-integral-degree-two-torus-descent'
    rows = []
    for index, occurrences in sorted(grouped.items()):
        action = freeze['actions'][index]
        event = occurrences[0]['event']
        result = event['checker_result']
        action_hash = digest(action)
        residual = result.get('residual_ast')
        question = dict(source_interface=event['state']['source_interface'],
            target_interface=event['state']['target_interface'],
            predicate='Can this supplied marked integral period/subgroup input meet the declared target with the retained guards?',
            origin='Canonical projection of the actual frozen pre-probe state; post-discovery diagnostic, not blind discovery.')
        proposal = dict(typed_action=action, construction_ast=event['state']['construction_ast'],
            substitutions={}, guards={k:action[k] for k in ('coefficient','atomwise','marking')},
            input_domain='Strict integral marked four-coordinate grid; actual native/geometric target inputs remain separately required.')
        probe = dict(request=dict(operator='trajectory_environment_v1.execute', typed_action=action),
            arithmetic_request=(dict(operator='AnalyzeDegreeTwoDescent', input=action['input'])
                                if result['arithmetic_calls'] else None),
            result=result, actual_occurrences=[dict(policy=o['policy'],step=o['step'],
                evaluation_pointer=o['json_pointer'],state_hash=o['event']['state_hash'],
                state=o['event']['state'],checker_calls=o['event']['checker_calls'],
                arithmetic_calls=o['event']['checker_result']['arithmetic_calls']) for o in occurrences],
            replay_performed_by_exporter=False)
        feedback = dict(terminal_class=TERMINALS[result['terminal']], residual_ast=residual,
            hostile_witness=result.get('reason', result.get('arithmetic',{}).get('subgroup')),
            authority_before=event['authority_before'], authority_after=event['authority_after'],
            postpublication_dataset_admission=evidence['postpublication_export_admission'],
            manual_adjudication=evidence['manual_adjudication'],
            related_published_theorem=dict(record_id=theorem_id, source=evidence['published_records']),
            event_authority_rewritten=False, training_label_admitted=False,
            reopening='Changed supplied guards/input or an actual missing receiver producer; a local rejection says nothing about other inputs.')
        stages = {'question':question,'proposal':proposal,'probe':probe,'feedback':feedback}
        rows.append(dict(schema='AtlasTrajectory-v1', trajectory_id='t377-degree2-'+action_hash[:20],
            campaign='Theory377', frozen_commit=baseline['repository_commit'],
            origin_class='post-discovery-actual-symbolic-environment-diagnostic',
            mathematical_family=family_id, family_effective_sample_size=1, training_effective_sample_size=0,
            version_pins={**{k:freeze[k] for k in ('atlas','grammar','coordinates','environment','driver','blind','configuration')},
                          'benchmark_halo_seal':freeze['blind']},
            initially_visible_slice=dict(atlas=freeze['atlas'], grammar=freeze['grammar'],
                actions=freeze['actions'], visibility='The frozen ten-action post-discovery typed diagnostic.'),
            canonicalization=dict(action_sha256=action_hash, duplicate_occurrences=2,
                rule='Sorted object keys and exact duplicate semantic actions; all marked coordinates, generator orders and periods retained.',
                alpha_renaming='No bound symbols occur.', global_addresses='No arbitrary global cell-address names occur; marked coordinate indices are semantic.',
                commuting_order_quotient='None asserted. Both actual policy orders and budget-dependent state hashes are retained.'),
            source_interface=question['source_interface'], target_interface=question['target_interface'],
            construction_ast=proposal['construction_ast'], dependency_partial_order=[['question','proposal'],['proposal','probe'],['probe','feedback']],
            stages=stages, stage_hashes={k:digest(v) for k,v in stages.items()},
            terminal_class=feedback['terminal_class'], authority_before=event['authority_before'],
            authority_after=event['authority_after'], provenance=evidence,
            flags=dict(blind=False,retrieval=False,learned_model=False,model_calls=0,training=False,
                decoding_budget=None,actual_checker_budget_per_order=10,manual_export_admission=True,
                semantic_native_ports_added=0,native_realization_inferred=False,automatic_promotions=0)))
    card = dict(schema='Theory377ActualTrajectoryExportModelCard-v1', origin='Actual frozen events, read without replay',
        raw_probe_occurrences=20, canonical_action_records=10, mathematical_families=1,
        independent_family_ESS=1, training_effective_sample_size=0, duplicate_quotient_sizes=[2]*10,
        checker_calls_per_symbolic_order=10, arithmetic_calls_per_symbolic_order=7,
        symbolic_orderings=[dict(policy=r['policy'],action_indices=[e['action_index'] for e in r['events']]) for r in evaluation['runs']],
        symbolic_outcomes_equal=True, learned_or_efficiency_advantage_claimed=False,
        temporal_holdout=evaluation['temporal_holdout'],whole_lineage_holdout=evaluation['whole_lineage_holdout'],
        hostile_abstention=evaluation['hostile_abstention'],useful_partials=evaluation['useful_partials'],
        leakage_audit='No feature matrix or training labels. Paths, claim IDs, manual outcomes and benchmark verdicts occur only in provenance; dependent receipts and two orderings are one family.',
        no_path_claim=False, training=False,model_calls=0,readiness_gate=False,return_conditioned_training=False,RL=False,
        automatic_promotions=0,provenance=evidence)
    out = path(args.output_dir)
    out.mkdir(parents=True, exist_ok=True)
    def write_once(name, content):
        p = out/name
        if p.exists():
            assert p.read_bytes() == content, 'Refusing to replace existing artifact: '+str(p)
        else:
            p.write_bytes(content)
        return pin(str(p.relative_to(ROOT)))
    dataset = write_once('canonical-actual-trajectories-v1.jsonl',b''.join(canonical(row)+b'\n' for row in rows))
    model_card = write_once('actual-trajectory-model-card-v1.json',canonical(card)+b'\n')
    manifest = dict(schema='Theory377ActualTrajectoryExportManifest-v1',dataset=dataset,model_card=model_card,
        evidence=evidence, independent_family_ESS=1,training_effective_sample_size=0,automatic_promotions=0)
    write_once('actual-trajectory-export-manifest-v1.json',canonical(manifest)+b'\n')
    print(json.dumps(manifest,sort_keys=True))


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--check-inputs',action='store_true')
    for name in ('output-dir','admission','published-records','manual-adjudication'):
        parser.add_argument('--'+name)
    args = parser.parse_args()
    actual = load_actual()
    if args.check_inputs:
        print('PASS: frozen hashes and 20 actual state hashes; 2 symbolic orders x 10 checks / 7 arithmetic calls; no replay, output or training.')
    else:
        if not all((args.output_dir,args.admission,args.published_records,args.manual_adjudication)):
            parser.error('Export requires all four publication arguments; otherwise use --check-inputs.')
        export(*actual,args)
