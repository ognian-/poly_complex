import csv
import hashlib
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[3]
EARLIER = OUT.parent


def load(path):
    return json.loads(path.read_text())


def pin(path):
    path = Path(path)
    raw = path.read_bytes()
    literal = str(path.relative_to(ROOT)) if path.is_relative_to(ROOT) else str(path)
    return {'path': literal, 'bytes': len(raw), 'sha256': hashlib.sha256(raw).hexdigest()}


def write(name, data):
    (OUT/name).write_text(json.dumps(data,indent=2,ensure_ascii=False)+'\n')


frozen = load(OUT/'questions-proposals-frozen-v1.json')
old = load(EARLIER/'complete-operative-coverage-advisory-v2.json')
earlier_packet = load(EARLIER/'advisory-v1.json')
for p in earlier_packet['pins']+earlier_packet['cross_line_input_pins']:
    assert pin(ROOT/p['path']) == p, ('Changed earlier frozen evidence',p['path'])
old_pins=[pin(EARLIER/'advisory-v1.json')]+earlier_packet['pins']+earlier_packet['cross_line_input_pins']

sources = {
    'ARG': ['campaign-code/theory369/analytic/coverage-addendum/new-receiver-arguments-v1.md'],
    'ARG-A': ['campaign-code/theory369/analytic/coverage-addendum/new-receiver-arguments-v1.md'],
    'ARG-B': ['campaign-code/theory369/analytic/coverage-addendum/new-receiver-arguments-v1.md'],
    'ARG-C': ['campaign-code/theory369/analytic/coverage-addendum/new-receiver-arguments-v1.md'],
    'ARG-D': ['campaign-code/theory369/analytic/coverage-addendum/new-receiver-arguments-v1.md'],
    'ARG-E': ['campaign-code/theory369/analytic/coverage-addendum/new-receiver-arguments-v1.md'],
    'AN1': ['campaign-code/theory369/analytic/proof-v1.md','campaign-code/theory369/root/mathematical-adjudication-v1.md'],
    'AN2': ['campaign-code/theory369/analytic/proof-v1.md','campaign-code/theory369/root/mathematical-adjudication-v1.md'],
    'AN3': ['campaign-code/theory369/analytic/proof-v1.md','campaign-code/theory369/root/mathematical-adjudication-v1.md'],
    'AN4': ['campaign-code/theory369/analytic/proof-v1.md','campaign-code/theory369/root/mathematical-adjudication-v1.md'],
    'AN5': ['campaign-code/theory369/analytic/proof-v1.md','campaign-code/theory369/root/mathematical-adjudication-v1.md'],
    'AN6': ['campaign-code/theory369/analytic/proof-v1.md','campaign-code/theory369/root/mathematical-adjudication-v1.md'],
    'AN7': ['campaign-code/theory369/analytic/proof-v1.md','campaign-code/theory369/root/mathematical-adjudication-v1.md'],
    'AN8': ['campaign-code/theory369/analytic/proof-v1.md','campaign-code/theory369/root/mathematical-adjudication-v1.md','campaign-code/theory369/review/analytic/skeptical-reconstruction-v1.md'],
    'AN9': ['campaign-code/theory369/analytic/proof-v1.md','campaign-code/theory369/integral-history/fibre-square-full-jet-receipt-v1.json'],
    'INT1': ['campaign-code/theory369/integral-history/advisory-proof-v2.md'],
    'INT2': ['campaign-code/theory369/integral-history/advisory-proof-v2.md'],
    'INT4': ['campaign-code/theory369/integral-history/advisory-proof-v2.md'],
    'INT7': ['campaign-code/theory369/integral-history/advisory-proof-v2.md'],
    'INT10': ['campaign-code/theory369/integral-history/advisory-proof-v2.md'],
    'INT12': ['campaign-code/theory369/integral-history/advisory-proof-v2.md'],
    'INT14': ['campaign-code/theory369/integral-history/advisory-proof-v2.md'],
    'LIE': ['campaign-code/theory369/review/integral/filtered-Lie-reconstruction-v1.md'],
    'DAG': ['campaign-code/theory369/review/integral/semialgebraic-term-equality-probe-v1.md','campaign-code/theory369/review/integral/semialgebraic-and-source-guard-receipt-v1.json'],
    'THETA': ['campaign-code/theory369/geometry/theta-actual-full-jet-adapter-v1.md','campaign-code/theory369/geometry/theta-actual-full-jet-receipt-v1.json'],
    'GRASS': ['campaign-code/theory369/review/geometry/corrected-Grassmann-successor-seeds-v1.json','campaign-code/theory369/review/geometry/independent-controls-v2.json'],
    'PDE': ['campaign-code/theory369/integral-history/coverage-addendum/changed-density-and-adjoint-receipt-v1.json'],
    'ROOT': ['campaign-code/theory369/root/mathematical-adjudication-v1.md'],
}

with (OUT/'individual-investigations-v1.tsv').open() as f:
    authored=list(csv.DictReader(f,delimiter='\t'))
assert len(authored)==105 and {int(x['index']) for x in authored}==set(range(105))
assert len({x['hypothesis_or_design'] for x in authored})==105
assert len({x['executed_guard_argument_or_prospective_probe'] for x in authored})==105

qualitative_indices={14,55,56,59,60,61}
facets=[]
for row in authored:
    index=int(row['index']); proposal=frozen['queries'][index]
    original=old['distinct_facet_probes'][index]
    assert original['facet_id']==proposal['facet_id']
    references=list(dict.fromkeys(path for key in row['new_input_refs'].split(';') for path in sources[key]))
    record={
        'index': index,
        'facet_id': original['facet_id'],
        'status': 'UNADJUDICATED-INDIVIDUAL-RECEIVER-PASS',
        'full_original_facet_variant': proposal['full_original_variant'],
        'literal_current_question': proposal['literal_current_question'],
        'literal_current_remaining_operand': proposal['literal_current_remaining_operand'],
        'fresh_reviewed_proposal': proposal['fresh_reviewed_proposal'],
        'new_source_hypothesis_or_design': row['hypothesis_or_design'],
        'individual_changed_input_argument_or_prospective_probe': row['executed_guard_argument_or_prospective_probe'],
        'exact_falsifier':row['falsifier'],
        'exact_missing_registered_producer':row['exact_missing_registered_producer'],
        'new_input_pins':[pin(ROOT/x) for x in references],
        'question_proposal_probe_feedback_address': 'facet:'+original['facet_id'],
        'substantive_individual_guard_investigation_completed':True,
        'registered_missing_target_execution_claimed':False,
        'broader_facet_closed':False,
        'original_coefficient_domain_branch_orientation_variance_native_guards_retained':True,
        'authority':'Individual mathematical source-hypothesis/guard argument and precise prospective target; root adjudication required. Supplied constructor facts retain their separately reviewed scope. A prospective native target is not executed.',
        'native_checker_calls':0, 'Source_instances':0,'automatic_promotions':0,
    }
    if index in qualitative_indices:
        record['new_unbounded_qualitative_receiver_result']={
            'statement':'For the actual finite tracial full-G receiver, F_R(Q_u rho) converges in L1 to Q_u rho for every normal density, and D_E(Q_u F_R rho) converges to D_E(Q_u rho) in the extended sense.',
            'proof':'campaign-code/theory369/analytic/coverage-addendum/new-receiver-arguments-v1.md#F',
            'foundations':'Normal-UCP Araki/Umegaki DPI and predual-norm lower semicontinuity are explicitly imported; the latter is separately pinned to Araki1977 Theorem3.7(1).',
            'uniform_error_or_native_stopping_bound':False,
            'monotonicity_in_R_claimed':False,
            'original81_channel_supplied':False,
            'typeIII_trace_formula':False,
            'broad_original_target_closed':False,
            'automatic_promotions':0,
        }
    facets.append(record)

byid={x['facet_id']:x for x in facets}
pairs=[]
for original in old['operative_pair_feedback']:
    fid=original['facet_id'];parent=original['commitment_id']; local=byid[fid]
    pairs.append({'commitment_id':parent,'facet_id':fid,
                  'full_inherited_binding':original['full_actual_inherited_binding'],
                  'full_original_parent_question':original['original_question'],
                  'full_original_completion_test':original['original_completion_test'],
                  'individual_facet_pass_index':local['index'],
                  'individual_facet_pass_ref':'campaign-code/theory369/analytic/coverage-addendum/individual-coverage-feedback-v1.json#/individual_facets/'+str(local['index']),
                  'actual_registered_target_test':local['exact_missing_registered_producer'],
                  'receiver_local_feedback':local['individual_changed_input_argument_or_prospective_probe'],
                  'falsifier':local['exact_falsifier'],
                  'all_original_guard_variants_and_source_actions_retained':True,
                  'substantive_individual_pass_completed':True,
                  'full_parent_closed':False,'full_facet_closed':False,
                  'native_checker_calls':0,'Source_instances':0,'automatic_promotions':0})
assert len(pairs)==len({(r['commitment_id'],r['facet_id']) for r in pairs})==346
assert {r['facet_id'] for r in pairs}==set(byid)
assert len({r['commitment_id'] for r in pairs})==17
record={'schema':'Theory369AnalyticIndividualCompleteCoverage-v1',
        'status':'FROZEN-UNADJUDICATED-INDIVIDUAL-ADVISORY',
        'original_packet_preserved':pin(EARLIER/'advisory-v1.json'),
        'question_proposal_freeze':pin(OUT/'questions-proposals-frozen-v1.json'),
        'individual_facets':facets,'operative_parent_facet_feedback':pairs,
        'facet_count':105,'operative_pair_count':346,'parent_count':17,
        'semantic_family_label_alone_used_as_coverage':False,
        'prospective_native_target_execution_claimed':False,
        'original_source_backend':368,'reviewed_written_records_version':369,
        'Source_instances':0,'native_checker_calls':0,'automatic_promotions':0,
        'broad_parent_closures':0,'broad_facet_closures':0}
write('individual-coverage-feedback-v1.json',record)

action_indices={
    'object-variety-law-adapter':[0,2,3,15,45,46,76,90],
    'gamma-relative-optimal-entropy':[4,11,13,40,48,52,55,59],
    'gamma-native-finite-ancilla':[11,14,40,55,56,60,61],
    'rdic-normalized-diffuse-gamma':[7,13,47,48,58,59,70,71,91,92],
    'ricci-spectral-rdic-bridge':[54,70,72,73],
    '376-rdic-smooth-core':[82,83,85,86,87,94,96],
    'gamma-stein-jump':[9,17,23,27,39,78,89],
    'gamma-stein-charts':[6,12,18,22,24,25,30,33,37,38,77,79,80,81],
    'ricci-integral-period-heat-bridge':[49,50,54,70,74,75,76,92],
    'gamma-diffuse-torus-subordination':[4,7,13,14,40,47,48,55,56,57,58,59,60,61,62,63,67,68],
    'ricci-normalized-spectral-trace-choice':[70,71,74],
    'cosine-metric-gamma-native-adapter':[34,41,55,59,64,95,100],
}
carried=load(EARLIER/'accepted-source-action-feedback-v2.json')
actions=[]
for old_action in carried['feedback']:
    cid=old_action['commitment_id'];indices=action_indices[cid]
    actions.append({'commitment_id':cid,
                    'full_original_accepted_source_action_unchanged':old_action['full_original_accepted_action_preserved'],
                    'prior_actual_source_feedback_preserved':old_action,
                    'new_individual_facet_pass_indices':indices,
                    'new_specific_guard_tests':[{'facet_id':facets[i]['facet_id'],
                                                'probe':facets[i]['individual_changed_input_argument_or_prospective_probe'],
                                                'falsifier':facets[i]['exact_falsifier'],
                                                'missing_target':facets[i]['exact_missing_registered_producer']} for i in indices],
                    'all_source_hypotheses_and_native_guards_retained':True,
                    'source_action_closed':False,'original_fields_rewritten':False,
                    'new_source_action_promoted':False,'automatic_promotions':0})
assert len(actions)==12
write('individual-source-action-feedback-v1.json',{
    'schema':'Theory369AnalyticIndividualCarriedSourceActions-v1','feedback':actions,'count':12,
    'original_source_fields_rewritten':False,'Source_instances':0,'native_checker_calls':0,
    'automatic_promotions':0})

primary=ROOT/'campaign-code/theory369/analytic/coverage-addendum/sources/araki1977-relative-entropy-II-primary.pdf'
assert primary.read_bytes().startswith(b'%PDF')
native=Path('/home/ogi-agent/github/poly-assist/sources/arxiv/2607.07997v2/source/general_VNA.tex')
native_raw=native.read_text().splitlines()
anchors=[]
for first,last,role in [(672,713,'normal-UCP Araki data processing'),(805,818,'tracial Araki/Umegaki and CPTP interface'),(840,878,'Renyi lower-semicontinuity guard; not imported as an Araki statement')]:
    excerpt='\n'.join(native_raw[first-1:last])+'\n'
    anchors.append({'first_line':first,'last_line':last,'role':role,'excerpt_sha256':hashlib.sha256(excerpt.encode()).hexdigest(),
                    'authority':'primary-native guard/foundation read; local new construction remains separate'})
write('new-foundation-and-postchange-source-pins-v1.json',{
    'schema':'Theory369AnalyticNewFoundationPins-v1',
    'inherited_primary':pin(native),'native_anchors':anchors,
    'fresh_primary':pin(primary),
    'primary_url':'https://ems.press/content/serial-article-files/41913?nt=1',
    'primary_article':'https://ems.press/journals/prims/articles/2844',
    'exact_new_anchor':'Araki1977 Theorem3.7(1), printed page180; proof pages184-186. Nonfaithful normal positive functionals, predual-norm lower semicontinuity, extended value.',
    'browser_primary_navigation_and_source_read_completed':True,
    'local_pdf_text_extractor_available':False,
    'local_pdf_download_succeeded':True,
    'failed_optional_extraction':'pdftotext executable absent; no mathematical claim depends on an inferred extraction.',
    'postchange_PDE_input':pin(ROOT/sources['PDE'][0]),
    'postchange_PDE_guard':'Exact symbolic r=1+x+x² control is not the global theta scalar. The stationary dual-mean and literal Sobolev-index guards retain their declared periodic source receiver.',
    'mirror_read_only':True,'automatic_promotions':0})

all_new_files=[p for p in OUT.rglob('*') if p.is_file() and p.name!='integrity-receipt-v1.json']
assert all(p.stat().st_size<100_000_000 for p in all_new_files)
for p in old_pins:
    assert pin(ROOT/p['path'])==p
shadows=load(OUT/'new-exact-shadows-v1.json')
assert shadows['status']=='PASS' and shadows['exact_check_count']==11
write('integrity-receipt-v1.json',{
    'schema':'Theory369AnalyticIndividualIntegrity-v1','status':'PASS',
    'parents':17,'facets':105,'unique_operative_pairs':346,'carried_source_actions':12,
    'distinct_authored_hypotheses':105,'distinct_authored_probe_texts':105,
    'fresh_reviewed_only_queries':105,'new_exact_shadows':11,'new_numerical_shadows':3,
    'original_frozen_packet_pins_unchanged':True,
    'all_new_files_below_100MB':True,
    'pins':[pin(p) for p in sorted(all_new_files)],
    'cross_sources':[pin(ROOT/x) for x in sorted(set(path for values in sources.values() for path in values))],
    'source_owner_instances':0,'native_checker_calls':0,'atlas_mutations':0,
    'automatic_promotions':0,'broad_parent_closures':0,'broad_facet_closures':0,
    'authority':'Integrity is address and byte conservation. Root semantic receiver-local adjudication remains required; presence of a row is not a theorem or full target execution.'})
print(json.dumps({'status':'PASS','facets':105,'pairs':346,'actions':12,'exact_shadows':11,
                  'structured_packet':pin(OUT/'individual-coverage-feedback-v1.json'),
                  'integrity':pin(OUT/'integrity-receipt-v1.json')}))
