"""Assemble root-reviewed questions, not mathematical promotions.

Run once after the advisory packets are frozen. No corpus writes, campaign
opening, logical-ledger mutation, or atlas/grammar changes occur here.
"""
import collections
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OUT = Path(__file__).resolve().parent

def pin(path):
    path = Path(path)
    data = path.read_bytes()
    try:
        label = str(path.relative_to(ROOT))
    except ValueError:
        label = str(path)
    return dict(path=label, bytes=len(data), sha256=hashlib.sha256(data).hexdigest())

def read(name):
    return json.loads((OUT/name).read_text())

def rows(name):
    return [json.loads(line) for line in (OUT/name).read_text().splitlines() if line.strip()]

def write(name, value, jsonl=False):
    path = OUT/name
    assert not path.exists(), f'Frozen version exists: {path}'
    data = ''.join(json.dumps(row, ensure_ascii=False)+'\n' for row in value) if jsonl else json.dumps(value, ensure_ascii=False, indent=2)+'\n'
    path.write_text(data)
    return pin(path)

assert not (OUT/'receiver-leads-v1.jsonl').exists(), 'Use a new integration version.'
inventory = {r['arxiv_id']:r for r in rows('inventory-v1.jsonl')}
scope = json.loads((ROOT/'planning/after-theory433/scope-v2.json').read_text())
parents = {q['commitment_id'] for q in scope['questions']}

# These receiver bindings were selected by root, rather than inferred from
# lexical scores. A binding records an open question, never a proven transfer.
bindings = {}
def bind(ids, *parent_ids):
    assert set(parent_ids) <= parents
    for suffix in ids.split():
        bindings['2610.'+suffix] = list(parent_ids)

bind('19069', 'compiler-cm-primitive-field-extension', 'hodge-kuga-satake-tensor')
bind('20466 20801 21065 07543', 'prismatic-filtered-native-receiver', 'poly-snc-integral-weight-comparison')
bind('11326 13192', 'poly-snc-integral-weight-comparison', 'compiler-global-retained-choice')
bind('21093 08776 20213 20649', 'compiler-global-retained-choice', 'compiler-general-higher-fillers')
bind('07528', 'compiler-global-retained-choice', 'compiler-definable-algebraization')
bind('20239 22082', 'hermitian-integral-saturation', 'poly-snc-integral-weight-comparison')
bind('20404', 'compiler-definable-algebraization')
bind('08655', 'group-tree-path-presentation', 'compiler-genus2-jacobian-gluing')
bind('21981', 'group-tree-path-presentation', 'search-prospective-cross-lineage')
bind('07195 13209 11594', 'categorical-moment-floer-adapter', 'object-variety-law-adapter')
bind('13331', 'foxh-positive-heat-producer', 'categorical-moment-floer-adapter', 'affine-pochhammer-full-period-producer')
bind('13803 07769', 'poly-snc-integral-weight-comparison', 'poly-work2-polynomial-extension')
bind('11390', 'compiler-general-higher-fillers', 'prismatic-filtered-native-receiver')
bind('12296', 'discrete-lie-boundary-building', 'object-variety-law-adapter')
bind('21953 12839', 'object-variety-law-adapter', 'poly-work2-polynomial-extension')
bind('09945', 'object-variety-law-adapter', '376-fold-full-tail-history', 'openai312-elementary-expansion')
bind('13877 19434', 'discrete-lie-boundary-building', 'group-tree-path-presentation')
bind('06531', 'object-jacobian-metric-gamma-rdic', 'metric-attachment-response', 'work2-original-nonuniform-radius')
bind('19653', 'object-jacobian-metric-gamma-rdic', 'categorical-moment-floer-adapter')
bind('16499 09678 12017', 'gamma-relative-optimal-entropy', 'gamma-native-finite-ancilla', 'rdic-normalized-diffuse-gamma')
bind('11021 19023 20266 10278', 'rdic-normalized-diffuse-gamma', 'object-jacobian-metric-gamma-rdic')
bind('02983 09603 07989', 'recorder-native-chain-forcing-observer', 'semigroup-difference-regularity')
bind('10578 09256', 'foxh-positive-heat-producer', 'affine-pochhammer-full-period-producer')
bind('21010 08032', 'rdic-normalized-diffuse-gamma', 'discrete-lie-boundary-building')
bind('11077', 'ricci-spectral-rdic-bridge', 'poly-affine-metric-distortion', 'categorical-moment-floer-adapter')
bind('13897', 'ricci-spectral-rdic-bridge', 'search-prospective-cross-lineage')

sources = [('geometry/findings.json','findings'), ('integral-group/findings.json','leads'),
           ('analysis/findings.json','findings'), ('cross-review/review.json','findings'),
           ('original-lines/findings.json','findings')]
collected = collections.defaultdict(list)
for filename, key in sources:
    packet = read(filename)
    for ordinal, f in enumerate(packet[key]):
        ident = f['arxiv_id']
        if filename.startswith('original-lines/'):
            assert set(f['parent_question_ids']) <= parents
            bindings[ident] = f['parent_question_ids']
        collected[ident].append(dict(packet=pin(OUT/filename), json_pointer=f'/{key}/{ordinal}', advisory=f))
assert set(collected) <= set(bindings), set(collected)-set(bindings)

# Retain every selected broad-screen candidate and every explicit reader
# referral. These are source-triage questions, not presumed mathematical bridges.
contexts = collections.defaultdict(list)
screen_counts = collections.Counter()
covered = []
for lane in ['geometry','integral-group','analysis']:
    filename = f'{lane}/screening.jsonl'
    for ordinal, r in enumerate(rows(filename)):
        ident = r['arxiv_id']; covered.append(ident)
        disposition = r.get('disposition', r.get('status'))
        screen_counts[disposition] += 1
        if disposition == 'candidate':
            contexts[ident].append(dict(path=str((OUT/filename).relative_to(ROOT)), line=ordinal+1,
                                        origin='bounded broad screening candidate', record=r))
assert len(covered)==len(set(covered))==len(inventory)==1321
assert set(covered)==set(inventory)

referrals = [('geometry/cross-lane-referrals.json',None),
             ('analysis/cross-shard-questions.json',None),
             ('integral-group/findings.json','retained_context_questions')]
for filename, key in referrals:
    payload = read(filename)
    for ordinal, r in enumerate(payload[key] if key else payload):
        contexts[r['arxiv_id']].append(dict(packet=pin(OUT/filename),
            json_pointer=f'/{key}/{ordinal}' if key else f'/{ordinal}',
            origin='explicit reader referral; source verification pending unless separately read', record=r))
repairs = rows('metadata-repair/repairs.jsonl')
repair_by_id = {r['arxiv_id']:r for r in repairs}
for ordinal, r in enumerate(repairs):
    if r.get('promising_question'):
        contexts[r['arxiv_id']].append(dict(packet=pin(OUT/'metadata-repair/repairs.jsonl'), line=ordinal+1,
            origin='metadata/header reader question', question=r['promising_question'], guards=r['guards']))
for ordinal, r in enumerate(read('geometry/findings.json')['context_reads']):
    contexts[r['arxiv_id']].append(dict(packet=pin(OUT/'geometry/findings.json'),
        json_pointer=f'/context_reads/{ordinal}', origin='primary-source context/control read', record=r))

def title(ident):
    return repair_by_id.get(ident,{}).get('recovered_title') or inventory[ident]['title']

leads = []
for ident, variants in sorted(collected.items()):
    questions = []
    for v in variants:
        f = v['advisory']
        # Geometry's generic umbrella question is sharpened by its own
        # receiver and first useful test, both retained verbatim below.
        question = f.get('persistent_question',f.get('question'))
        first_test = f.get('first_test',f.get('first_concrete_future_test',f.get('first_future_test',f.get('first_useful_test'))))
        receiver = f.get('receiver',f.get('receiver_parent_binding'))
        guards = f.get('guards',f.get('hypotheses_and_guards',f.get('missing_map_and_guards')))
        falsifier = f.get('falsifier',f.get('cheapest_falsifier'))
        assert question and first_test and receiver and guards and falsifier, (ident, v['packet'])
        questions.append(dict(question=question, receiver=receiver, first_test=first_test,
            guards=guards, falsifier=falsifier, provenance=v))
    lead_id = 'wave46-'+ident.replace('.','-')
    leads.append(dict(id=lead_id, arxiv_id=ident, title=title(ident), official_url=inventory[ident]['official_url'],
        status='pending', root_adoption='accepted research question only; no claim promotion',
        parent_commitment_ids=bindings[ident], question_variants=questions,
        screening_contexts=contexts.pop(ident,[]), source_archive=inventory[ident].get('source_archive'),
        version=inventory[ident]['version'], automatic_promotions=0, mathematical_execution_credit=0,
        source_execution_credit=0, independent_training_examples=False,
        next_scope_requirement='Give every retained receiver question a substantive source/receiver pass; preserve unresolved facets and all review guards.',
        completion_test='Pinned receiver-local construction or precisely bounded obstruction to this exact source transfer, with remaining broader question and reopening producer retained.',
        cannot_close_parent=True,
        reopening='Changed receiver, source version, comparison map, coefficient/domain guard, or newly supplied watched producer.'))
lead_pin = write('receiver-leads-v1.jsonl',leads,True)

triage = []
for ident, origin in sorted(contexts.items()):
    triage.append(dict(id='wave46-triage-'+ident.replace('.','-'), arxiv_id=ident, title=title(ident),
        official_url=inventory[ident]['official_url'], status='pending-source-triage',
        parent_commitment_ids=['search-prospective-cross-lineage'], contexts=origin,
        source_archive=inventory[ident].get('source_archive'), version=inventory[ident]['version'],
        first_test='Inspect exact source statement and hypotheses against the named receiver or referral; distinguish a usable method, a hostile control, and vocabulary-only proximity.',
        completion_test='Pinned substantive source assessment with concrete receiver question or bounded non-match and reopening conditions. A priority label or lexical score does not complete triage.',
        automatic_promotions=0, source_execution_credit=0,
        cannot_close_parent=True, receiver_adaptation_promised=False,
        reopening='New producer, clarified metadata, source version or changed receiver.'))
triage_pin = write('source-triage-v1.jsonl',triage,True)

report = dict(schema='Wave46ScoutIntegration-v1', baseline_commit=read('inventory-report-v1.json')['baseline_commit'],
    user_scope='Pre-campaign literature relevance, overlap and advancement scouting with Sol-6.1 subagents.',
    counts=dict(requested_ids=len(inventory), available_sources=sum(r['available'] for r in inventory.values()),
        unavailable_ids=[i for i,r in inventory.items() if not r['available']],
        broad_screen_dispositions=dict(screen_counts), focused_source_papers=len(collected),
        source_question_variants=sum(len(v) for v in collected.values()),
        additional_primary_context_reads=len(read('geometry/findings.json')['context_reads']),
        missing_metadata_rows_revisited=len(repairs), receiver_leads=len(leads), source_triage=len(triage)),
    coverage='All IDs inventoried and assigned a bounded lexical/title/selected-abstract disposition; selected sources received theorem/hypothesis/mechanism reads. Not a semantic full-abstract or full-proof audit of the corpus.',
    source_version='Unversioned retrieval snapshots identified by archive and TeX digests; no verified arXiv version number.',
    all_selected_reader_questions_retained=True, receiver_leads=lead_pin, source_triage=triage_pin,
    metadata_repairs=pin(OUT/'metadata-repair/repairs.jsonl'),
    blind_frontier=pin(OUT/'blind-frontier.json'),
    model='gpt-6.1-sol', fresh_roles=['blind frontier sentinel','geometry/categorical reader','integral/group reader',
        'analysis reader','skeptical overlap reviewer','metadata repair reader','original-lines surprise reader'],
    unchanged=dict(campaign_opened=False, atlas_promotions=0, native_rules_added=0,
        checked_services_added=0, literature_executions=0, learned_training=False,
        search_manual_and_default_backend=True, source_mirror_read_only=True),
    remaining_debt=['Receiver adapters and proofs are future work.', 'Source papers were not independently correctness-certified.',
        'No exhaustive novelty determination or proven duplicate of an in-house receiver theorem.',
        '2610.18943 is PDF bytes named .tex; PDF text extraction remains pending.',
        'Unavailable IDs require future corpus-provider resolution; no redownload attempted.',
        'Pending supplement must be merged into the logical ledger and complete successor scope at authorized opening.'])
report_pin = write('integration-report-v1.json',report)

supplement = dict(schema='PendingResearchDiscussionSupplement-v1',
    id='wave46-pre-theory434-source-followups', status='pending-mandatory-opening-merge',
    root_adjudicated=True, authority='Root adoption of persistent questions and source-triage obligations only.',
    automatic_promotions=0, campaign_opened=False, next_campaign_authorized=False,
    immutable_base_scope=pin(ROOT/'planning/after-theory433/scope-v2.json'),
    continuation_rule='Add every receiver lead and source-triage item; retain all earlier commitments and mandatory addenda unchanged. Sequence work without dropping questions.',
    receiver_leads=lead_pin, source_triage=triage_pin, integration=report_pin,
    mandatory_question_ids=[r['id'] for r in leads], mandatory_source_triage_ids=[r['id'] for r in triage],
    opening_requirement='Use the reviewed logical-ledger adapter to register these source-bound facets and merge this supplement into the complete authorized scope before its freeze. Carry unresolved questions into every successor; no automatic close from source proximity or bounded failed transfer.',
    paper_to_execution_requirement='At authorized campaign opening retain at least25percent substantive paper-to-execution effort; distinguish native composition, checked services and written results. Scouting receives zero execution credit.',
    successor_coverage_checker_required=True,
    completion_test='Every retained item receives a substantive source/receiver pass or exact producer obligation, with pinned evidence and unchanged broad-parent completion predicates.')
write('successor-supplement-v1.json',supplement)
print(json.dumps(report['counts'],indent=2))
