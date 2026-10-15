"""Advisory-only explicit 420 -> 421 opening adapter; does not open a campaign."""
from pathlib import Path
from hashlib import sha256
import ast
import difflib
import json

R = next(p for p in Path(__file__).resolve().parents if (p / 'AGENTS.md').is_file() and (p / 'apoly').is_dir())
HERE = Path(__file__).resolve().parent
SOURCE = R / 'campaign-code/theory420/publication-engineering'
STAGE = HERE / 'proposed-helpers-v1'
TARGET = 'campaign-code/theory421/publication-engineering/'
STAGE.mkdir(exist_ok=True)
changes = []

def pin(path):
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(R)), bytes=len(raw), sha256=sha256(raw).hexdigest())

def exact_literals(source, replacements):
    lines = source.splitlines(keepends=True)
    offsets = [0]
    for line in lines:
        offsets.append(offsets[-1] + len(line))
    edits, used = [], set()
    for node in ast.walk(ast.parse(source)):
        if isinstance(node, ast.Constant) and type(node.value) is str and node.value in replacements:
            start = offsets[node.lineno - 1] + len(lines[node.lineno - 1].encode()[:node.col_offset].decode())
            end = offsets[node.end_lineno - 1] + len(lines[node.end_lineno - 1].encode()[:node.end_col_offset].decode())
            edits.append((start, end, repr(replacements[node.value])))
            used.add(node.value)
    assert used == set(replacements), ('Unused exact literal', set(replacements) - used)
    for start, end, value in sorted(edits, reverse=True):
        source = source[:start] + value + source[end:]
    return source

def freeze(path, raw):
    assert not path.exists() or path.read_bytes() == raw, 'Immutable advisory output differs: ' + str(path)
    if not path.exists():
        path.write_bytes(raw)

def stage(name, literals=None, blocks=()):
    literals = literals or {}
    source = SOURCE / name
    original = source.read_text()
    result = exact_literals(original, literals)
    for before, after, count in blocks:
        assert result.count(before) == count, (name, before, result.count(before), count)
        result = result.replace(before, after)
    ast.parse(result)
    proposed = STAGE / name
    freeze(proposed, result.encode())
    patch = ''.join(difflib.unified_diff(original.splitlines(keepends=True), result.splitlines(keepends=True), fromfile=str(source.relative_to(R)), tofile=TARGET + name))
    freeze(STAGE / (name + '.patch'), patch.encode())
    changes.append(dict(source=pin(source), proposed=pin(proposed), target=TARGET + name,
                        byte_identical=original == result, whole_literal_edits=literals,
                        explicit_block_edits=[dict(before=b, after=a, occurrences=n) for b, a, n in blocks]))

stage('opening_completeness_v1.py')
stage('opening_count_partition_v1.py')
stage('prepare_baseline_advisory_v1.py', {
    'Print a420 baseline proposal for campaign three of the same active five-campaign goal.': 'Print a421 baseline proposal for campaign four of the same active five-campaign goal.',
    'campaign-code/theory420/publication-engineering/': TARGET,
    'Exact actual-clean-closed419 predecessor required': 'Exact actual-clean-closed420 predecessor required',
    'Theory419': 'Theory420',
    'Theory420CampaignBaseline-v1': 'Theory421CampaignBaseline-v1',
    'Actual clean419 predecessor pinned. Same418–422 goal active; root opens complete420 only after fresh frozen blind pass and complete continuity adoption.': 'Actual clean420 predecessor pinned. Same418–422 goal active; root opens complete421 only after fresh frozen blind pass and complete continuity adoption.',
    'theory420-baseline.json': 'theory421-baseline.json',
    'Immediate predecessor must be campaign two of this batch': 'Immediate predecessor must be campaign three of this batch',
}, [
    ("pointer['campaign_index']==2", "pointer['campaign_index']==3", 1),
    ('campaign_index=3,requested_campaign_count=5', 'campaign_index=4,requested_campaign_count=5', 1),
])
stage('verify_predecessor_v1.py', {
    'Read-only exact final419 role check; all expected counts come from its capture.': 'Read-only exact final420 role check; all expected counts come from its capture.',
    'campaign-code/theory420/publication-engineering/predecessor-input-pins-v1.json': TARGET + 'predecessor-input-pins-v1.json',
    'campaign-code/theory420/publication-engineering/predecessor-current-pointer-snapshot-v1.json': TARGET + 'predecessor-current-pointer-snapshot-v1.json',
    'Actual419 exact zero-binding closure required': 'Actual420 exact zero-binding closure required',
    'Actual419 exact zero native addition required': 'Actual420 exact zero native addition required',
    'Actual419 zero-native admission key must remain absent': 'Actual420 zero-native admission key must remain absent',
    'Actual current419 successor portfolio differs': 'Actual current420 successor portfolio differs',
    'Closed419 ledger prefix changed': 'Closed420 ledger prefix changed',
    'Theory420PredecessorCheck-v1': 'Theory421PredecessorCheck-v1',
    'Changed final419 input: ': 'Changed final420 input: ',
    'root_theory419_successor_test_portfolio': 'root_theory420_successor_test_portfolio',
})
stage('predecessor_invariants_v1.py', {
    'Read-only invariants for the exact final419 predecessor; no new checker.': 'Read-only invariants for the exact final420 predecessor; no new checker.',
    'campaign-code/theory420/publication-engineering/': TARGET,
    'campaign-code/theory419/root/official-closure-check-v1.json': 'campaign-code/theory420/root/official-closure-check-v1.json',
    'campaign-code/theory419/root/official-successor-check-v1.json': 'campaign-code/theory420/root/official-successor-check-v1.json',
    'campaign-code/theory419/publication-engineering/official_commitment_check_v1.py': 'campaign-code/theory420/publication-engineering/official_commitment_check_v1.py',
    'Actual419 whole-binding closure must be absent': 'Actual420 whole-binding closure must be absent',
    'Actual419 partition differs': 'Actual420 partition differs',
    'Theory420OperationalHelperInventory-v1': 'Theory421OperationalHelperInventory-v1',
    'Last separate outer freeze/provenance are416 historical inputs;419 actual results use the same sealed397v2 wrapper and419 invocation shim. No missing419 outer freeze is invented.': 'Last separate outer freeze/provenance are416 historical inputs;420 actual results use the same sealed397v2 wrapper and420 invocation shim. No missing420 outer freeze is invented.',
    'campaign-code/theory419/publication-prep': 'campaign-code/theory420/publication-prep',
    'campaign-code/theory419/publication-engineering': 'campaign-code/theory420/publication-engineering',
    'campaign-code/theory420/root/execution-scope-v1.json': 'campaign-code/theory421/root/execution-scope-v1.json',
    'campaign-code/theory420/executed-scope-v1.json': 'campaign-code/theory421/executed-scope-v1.json',
    'planning/after-theory420/scope-v1.json': 'planning/after-theory421/scope-v1.json',
}, [
    ('# Actual419 has zero newly closed bindings; reconstruct occurrences instead', '# Actual420 has zero newly closed bindings; reconstruct occurrences instead', 1),
])
stage('capture_predecessor_v1.py', {
    'Capture committed Theory419 authority, preserving exact versioned roles.\n\nAdvisory outputs only. Campaign three continues the same active418–422 goal after actual closed419.\n': 'Capture committed Theory420 authority, preserving exact versioned roles.\n\nAdvisory outputs only. Campaign four continues the same active418–422 goal after actual closed420.\n',
    'Frozen419 scope header retains opening419 source/discovery counts. Current420 opening derives all counts from actual419 final portfolio and exact consumers; no sealed header is rewritten.': 'Frozen420 scope header retains opening420 source/discovery counts. Current421 opening derives all counts from actual420 final portfolio and exact consumers; no sealed header is rewritten.',
    'The inherited415 noncyclic role map is historical provenance only. Current419 authority comes from the exact published root-role map, contract-pinned publication decisions, explicit continuity advisory, producer precedence and current roles. No synthetic419 context role map is asserted.': 'The inherited415 noncyclic role map is historical provenance only. Current420 authority comes from the exact published root-role map, contract-pinned publication decisions, explicit continuity advisory, producer precedence and current roles. No synthetic420 context role map is asserted.',
    'campaign-code/theory419/publication-engineering/predecessor-input-pins-v1.json': 'campaign-code/theory420/publication-engineering/predecessor-input-pins-v1.json',
    'campaign-code/theory419/publication-engineering/finish_campaign_v7.py': 'campaign-code/theory420/publication-engineering/finish_campaign_v7.py',
    'campaign-code/theory419/publication-engineering/compact_ledger_events_v1.py': 'campaign-code/theory420/publication-engineering/compact_ledger_events_v1.py',
    'campaign-code/theory419/review-continuity/advisory-packet-v': 'campaign-code/theory420/review-continuity/advisory-packet-v',
    'campaign-code/theory419/root/execution-scope-v1.json': 'campaign-code/theory420/root/execution-scope-v1.json',
    'campaign-code/theory419/root/ledger-encoding-admission-v1.json': 'campaign-code/theory420/root/ledger-encoding-admission-v1.json',
    'campaign-code/theory419/root/ledger-encoding-validation-v1.json': 'campaign-code/theory420/root/ledger-encoding-validation-v1.json',
    'campaign-code/theory419/root/operative-successor-view-v1.json': 'campaign-code/theory420/root/operative-successor-view-v1.json',
    'campaign-code/theory419/root/public-execution-adoption-v1.json': 'campaign-code/theory420/root/public-execution-adoption-v1.json',
    'root_theory419_successor_test_portfolio': 'root_theory420_successor_test_portfolio',
    'Theory419': 'Theory420',
    'Theory420ExactPredecessorInputs-v1': 'Theory421ExactPredecessorInputs-v1',
}, [
    ("readiness['campaign']==419 and readiness['successor_campaign']==420", "readiness['campaign']==420 and readiness['successor_campaign']==421", 1),
    ("checked(pointer['actual_clean_closure'])['campaign']==419", "checked(pointer['actual_clean_closure'])['campaign']==420", 1),
    ("pointer['campaign_index']==2", "pointer['campaign_index']==3", 1),
    ('campaign_index=3,requested_campaign_count=5', 'campaign_index=4,requested_campaign_count=5', 1),
])
stage('prepare_opening_scope_v2.py', {
    'campaign-code/theory420/root/': 'campaign-code/theory421/root/',
    'campaign-code/theory420/root/opening/': 'campaign-code/theory421/root/opening/',
    'Opening outputs confined to420 root/inventory': 'Opening outputs confined to421 root/inventory',
    'campaign-code/theory420/publication-engineering/predecessor-current-pointer-snapshot-v1.json': TARGET + 'predecessor-current-pointer-snapshot-v1.json',
    'campaign-code/theory420/publication-engineering/predecessor-input-pins-v1.json': TARGET + 'predecessor-input-pins-v1.json',
    'campaign-code/theory420/publication-engineering/operational-helper-inventory-v1.json': TARGET + 'operational-helper-inventory-v1.json',
    'campaign-code/theory420/publication-engineering/prepare_opening_scope_v2.py': TARGET + 'prepare_opening_scope_v2.py',
    'campaign-code/theory419/publication-prep': 'campaign-code/theory420/publication-prep',
    'campaign-code/theory419/publication-prep/compact_questions_v1.py': 'campaign-code/theory420/publication-prep/compact_questions_v1.py',
    'campaign-code/theory420/blind/': 'campaign-code/theory421/blind/',
    'campaign-code/theory420/halo/blind/': 'campaign-code/theory421/halo/blind/',
    'campaign-code/theory420/halo-blind/': 'campaign-code/theory421/halo-blind/',
    'campaign-code/theory420/blind-halo/': 'campaign-code/theory421/blind-halo/',
    'Theory420BlindRootAdjudication-v1': 'Theory421BlindRootAdjudication-v1',
    'Theory420SealedBlindAdvisory-v1': 'Theory421SealedBlindAdvisory-v1',
    'Theory420ProspectiveResearchContract-v1': 'Theory421ProspectiveResearchContract-v1',
    'Theory420OpeningHistoricalOwnerCurrentProducerRouting-v1': 'Theory421OpeningHistoricalOwnerCurrentProducerRouting-v1',
    'Theory420CompleteOpeningInventory-v1': 'Theory421CompleteOpeningInventory-v1',
    'Theory420OpeningInventorySeal-v1': 'Theory421OpeningInventorySeal-v1',
    'Theory420OpeningExecutionTestPortfolio-v1': 'Theory421OpeningExecutionTestPortfolio-v1',
    'Theory420OpeningRoutingAdjudication-v1': 'Theory421OpeningRoutingAdjudication-v1',
    'Theory420OpeningQualification-v1': 'Theory421OpeningQualification-v1',
    'Theory420OpeningValidation-v1': 'Theory421OpeningValidation-v1',
    'Theory420OpeningRoleView-v1': 'Theory421OpeningRoleView-v1',
    'Theory419': 'Theory420',
    'Theory420': 'Theory421',
    '.research-frontier-current.theory420.tmp': '.research-frontier-current.theory421.tmp',
    'theory420-complete-execution-v1': 'theory421-complete-execution-v1',
    'theory420-baseline.json': 'theory421-baseline.json',
    'historical_theory419_scope_header_counts': 'historical_theory420_scope_header_counts',
    'historical_theory419_context_projection': 'historical_theory420_context_projection',
    'historical_theory419_assignments': 'historical_theory420_assignments',
    'Use the unchanged pinned Theory419 resolver; all original question cores, addenda and context occurrence indices remain unchanged.': 'Use the unchanged pinned Theory420 resolver; all original question cores, addenda and context occurrence indices remain unchanged.',
    'Current execution portfolio and routing select every inherited test. Complete current inputs preserve all exact final419 source/discovery/literal consumers, completed clauses and qualification dependencies. Older snapshots remain historical; no synthetic discussion addendum.': 'Current execution portfolio and routing select every inherited test. Complete current inputs preserve all exact final420 source/discovery/literal consumers, completed clauses and qualification dependencies. Older snapshots remain historical; no synthetic discussion addendum.',
    'Actual419 postactivation service/manual/native execution is a completed input. Continue each original runtime and mathematical interface; current standalone/registered/native boundaries remain separate. No broad original predicate is closed.': 'Actual420 postactivation service/manual/native execution is a completed input. Continue each original runtime and mathematical interface; current standalone/registered/native boundaries remain separate. No broad original predicate is closed.',
    'Only the reconstructed Theory420 scheduling/count view is current. Frozen predecessor scope headers, historical routing rows and earlier projections remain historical inputs. Counts come from the actual complete successor portfolio and operative partition; original context payloads remain unchanged.': 'Only the reconstructed Theory421 scheduling/count view is current. Frozen predecessor scope headers, historical routing rows and earlier projections remain historical inputs. Counts come from the actual complete successor portfolio and operative partition; original context payloads remain unchanged.',
    'Theory420 open with every inherited test and consumer; published atlas remains Theory419 until reviewed Theory420 publication.': 'Theory421 open with every inherited test and consumer; published atlas remains Theory420 until reviewed Theory421 publication.',
}, [
    ('([418,419,420,421,422],5,3)', '([418,419,420,421,422],5,4)', 2),
    ("predecessor['campaign_index']==2", "predecessor['campaign_index']==3", 1),
    ("contract['campaign']==420", "contract['campaign']==421", 1),
    ('campaign=420,', 'campaign=421,', 1),
    ('campaign_index=3,', 'campaign_index=4,', 2),
    ('successor_campaign=421,', 'successor_campaign=422,', 1),
    ('complete_theory420_opening_inventory=', 'complete_theory421_opening_inventory=', 1),
    ('# Preserve inherited schema questions; actual419 adoption has no invented future_schema_question.', '# Preserve inherited schema questions; actual420 adoption has no invented future_schema_question.', 1),
    ('if 419 not in completed:completed.append(419)', 'if 420 not in completed:completed.append(420)', 1),
    ('assert completed==[418,419] and len(clean_receipts)==2', 'assert completed==[418,419,420] and len(clean_receipts)==3', 1),
    ('last_published_campaign=419,', 'last_published_campaign=420,', 1),
    ('theory420_current_execution_scope=scope_ref, theory420_opening_qualification=qualification,', 'theory421_current_execution_scope=scope_ref, theory421_opening_qualification=qualification,', 1),
])

manifest = dict(schema='Theory421MechanicalOpeningHelperStage-v1', root_adjudicated=False,
                automatic_promotions=0, previous_campaign=420, campaign=421, successor_campaign=422,
                campaign_index=4, authorized_campaigns=[418,419,420,421,422], requested_campaign_count=5,
                actual421_opening_performed=False, baseline_assumed=False, same_active_goal_required=True,
                mathematical_execution_credit=0, source_execution_credit=0, helpers=changes,
                limits='Seven opening helpers only. Root must inspect/install after actual clean420 capture; no fresh blind packet, scope or baseline is fabricated.')
freeze(HERE / 'opening-helper-stage-map-v1.json', (json.dumps(manifest, sort_keys=True, indent=2, ensure_ascii=False) + '\n').encode())
print(json.dumps(dict(status='ADVISORY-STAGED', helper_count=len(changes), map=pin(HERE / 'opening-helper-stage-map-v1.json'), actual_baseline_captured=False, campaign_opened=False)))
