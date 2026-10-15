"""Prepare exact-input Theory414 publication proposals; writes review-assembly only.

The nested root wording is an advisory proposal. Root must inspect and adopt it.
No atlas, service registry, global alias, mathematical admission or commit occurs.
Adapted from Theory413's explicit-input assembly with current, derived counts.
"""
from __future__ import annotations
import argparse
from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
import gzip
import json
from pathlib import Path
import sys

R = Path(__file__).resolve().parents[3]
D = 'campaign-code/theory414/'
H = D + 'root/'
A = D + 'review-assembly/'
SELECTED = H + 'selected-records-input-v2.json'
MATH = H + 'mathematical-adjudication-v1.md'
PRECEDENCE = H + 'current-producer-precedence-v1.json'
CONTRACTS = H + 'candidate-service-contracts-v1.json'
ADOPTION = H + 'publication-evidence-adoption-v2.json'
PRIMARY = [D + s + '/proposed-records-v1.json' for s in
           ('integral-history', 'analytic', 'geometry', 'root/marking', 'runtime')]
MATH_REVIEWS = [D + s + '/advisory-packet-v1.json' for s in
                ('review-integral', 'review-analytic-history', 'review-geometry-marking')]

def need(ok, message):
    if not ok:
        raise ValueError(message)

def encode(value):
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=False, allow_nan=False) + '\n').encode()

def read(path):
    raw = (R / path).read_bytes()
    return json.loads(gzip.decompress(raw) if path.endswith('.gz') else raw)

def pin(path):
    raw = (R / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())

def check(ref):
    need(pin(ref['path']) == {k: ref[k] for k in ('path', 'bytes', 'sha256')}, 'Changed pin: ' + ref['path'])

def freeze(path, value, raw=False):
    need(path.startswith(A) and Path(path).parent == Path(A), 'Write outside advisory directory')
    b = value if raw else encode(value)
    target = R / path
    target.parent.mkdir(parents=True, exist_ok=True)
    need(not target.exists() or target.read_bytes() == b, 'Frozen advisory differs: ' + path)
    target.write_bytes(b)

def envelope(target, payload):
    raw = encode(payload)
    return dict(schema='Theory414ProposedRootPayload-v1', status='ADVISORY-NOT-ADOPTED',
                root_adjudicated=False, automatic_promotions=0, intended_root_path=target,
                intended_root_pin=dict(path=target, bytes=len(raw), sha256=sha256(raw).hexdigest()),
                authority='Nested payload is proposed root wording only; no admission or publication.', payload=payload)

def family_quotient(rows):
    by = {r['ordinal']: r for r in rows}
    parent = {n: n for n in by}
    joins = []
    def find(n):
        while n != parent[n]:
            parent[n] = parent[parent[n]]
            n = parent[n]
        return n
    def join(kind, label, ordinals, source):
        ns = sorted(set(ordinals))
        need(ns and all(n in by for n in ns), 'Unselected dependency consumer')
        joins.append(dict(kind=kind, label=label, ordinals=ns, source=source))
        for n in ns[1:]:
            x, y = find(ns[0]), find(n)
            parent[max(x, y)] = min(x, y)
    candidate_counts = {}
    for path in PRIMARY:
        candidates = read(path)['records']
        candidate_counts[path] = len(candidates)
        tags = defaultdict(list)
        for r in candidates:
            need(r['ordinal'] in by and r['id'] == by[r['ordinal']]['id'], 'Candidate/selection identity differs')
            for key in ('family_ids', 'semantic_family_ids'):
                for tag in r.get(key, []):
                    tags[(key, tag)].append(r['ordinal'])
        for (key, tag), ns in sorted(tags.items()):
            join('candidate-family-tag', path + ':' + key + ':' + tag, ns, pin(path))
    tag_components = len({find(n) for n in by})
    precedence = read(PRECEDENCE)['qualifications']
    need(len(precedence) == 18, 'Expected eighteen current root precedence groups')
    for i, item in enumerate(precedence):
        join('root-producer-consumers', str(i), item['consumer_test_ordinals'], pin(PRECEDENCE))
    services = defaultdict(list)
    for r in rows:
        for service in r['callable_services']:
            services[service].append(r['ordinal'])
    for service, ns in sorted(services.items()):
        join('shared-callable-service', service, ns, pin(SELECTED))
    groups = defaultdict(list)
    for n in by:
        groups[find(n)].append(n)
    families = {by[n]['id']: by[min(ns)]['id'] for ns in groups.values() for n in ns}
    qualification = ('Conservative transitive dependency components join current candidate family tags, '
        'eighteen root producer-consumer sets and shared-service consumers. Candidate tags are namespaced '
        'by their source packet, preventing an unproved cross-lane identity from an equal short label. '
        'Aggregate records and the runtime record can merge distinct constructions. These components '
        'are neither independent experiments, a mechanism count, training examples nor a frozen ontology. '
        'Eight executed trajectory families and training ESS zero are separate evaluated quantities.')
    audit = dict(schema='Theory414ProposedDependencyFamilyQuotient-v1', root_adjudicated=False,
                 automatic_promotions=0, mathematical_admission=False, selected_records=pin(SELECTED),
                 primary_packets=[pin(p) for p in PRIMARY], candidate_record_counts=candidate_counts,
                 precedence=pin(PRECEDENCE), tag_only_components=tag_components, joins=joins,
                 components=[dict(representative=by[min(ns)]['id'], ordinals=sorted(ns))
                             for ns in sorted(groups.values(), key=min)],
                 component_count=len(groups), qualification=qualification,
                 executed_trajectory_families=8, training_effective_sample_size=0)
    return families, audit

def proposal(args):
    rows = read(SELECTED)['records']
    by = {r['ordinal']: r for r in rows}
    need(set(by) == set(range(1, 90)) and all(r['root_adjudicated'] is True for r in rows), 'Root-selected89 required')
    continuity = read(args.continuity)
    need(continuity['status'] == 'PASS-ADVISORY' and continuity['root_selected'] == pin(SELECTED), 'Wrong continuity selection')
    admission = read(args.binding_admission)
    need(admission['selected_records'] == pin(SELECTED) and len(admission['completed_bindings']) == 12, 'Exact twelve recoveries required')
    need(admission['independent_review'] == pin(args.binding_review), 'Binding review mismatch')
    authority = (R / args.continuity_authority).read_text()
    need(authority.strip(), 'Empty root continuity authority')
    families, family_audit = family_quotient(rows)
    freeze(A + 'family-quotient-proposal-v1.json', family_audit)
    capture_path = D + 'publication-engineering/opening-capture-advisory-v1.json'
    capture = read(capture_path)
    outline = read(H + 'publication-outline-v1.json')
    groups = [dict(number=g['number'], title=g['title'], record_ids=[by[n]['id'] for n in g['ordinals']]) for g in outline['work_groups']]
    lanes = [D + s + '/advisory-packet-v1.json' for s in ('integral-history', 'analytic', 'geometry', 'root/marking', 'runtime')]
    reviews = [*MATH_REVIEWS, D + 'review-runtime/advisory-review-v1.json',
               D + 'review-publication/selected-records-review-v1.json', args.binding_review,
               args.continuity, *args.extra_review]
    # Root's conservative revised source attribution supersedes only this accounting,
    # preserving primary effort files and the original execution evidence verbatim.
    specs = [
        ('Integral/group/recorder source constructions', 110, 44, D + 'integral-history/effort-v1.json'),
        ('Analytic source constructions', 120, 42, D + 'analytic/effort-v1.json'),
        ('Geometric source constructions', 128, 60, D + 'geometry/effort-ledger-v1.json'),
        ('Root marking, monodromy and divisor constructions', 112, 42, H + 'marking/effort-v1.json'),
        ('Runtime and trajectory implementation', 36, 0, D + 'runtime/effort-v1.json'),
        ('Fresh independent runtime review', 16, 0, D + 'review-runtime/effort-v1.json'),
        ('Receiver-local continuity review', 12, 0, args.continuity),
        ('Fresh literal and selected-publication mathematical review', 22, 0, args.binding_effort_evidence),
        ('Root mathematical adjudication and integration', 30, 0, MATH),
        ('Fresh blind benchmark mathematics', 6, 0, H + 'blind-adjudication-v1.json'),
        ('Three fresh independent mathematical reviews', 80, 0, MATH_REVIEWS[0]),
    ]
    effort = [dict(lane=label, total=total, protected=protected, evidence=pin(path),
        estimate='Root retrospective normalized substantive estimate, not elapsed time or independent samples. Reading alone, administration, unchanged replay and duplicate propagation excluded.')
        for label, total, protected, path in specs]
    effort[-1]['all_review_evidence'] = [pin(p) for p in MATH_REVIEWS]
    effort[0]['conservative_source_credit_revision'] = '44 of the primary 58 units retained after receiver/source classification; primary evidence is unchanged.'
    effort[1]['conservative_source_credit_revision'] = '42 of the primary 58 units retained after receiver/source classification; historical proof recovery earns zero new proof or execution credit.'
    total = sum(Fraction(str(e['total'])) for e in effort)
    protected = sum(Fraction(str(e['protected'])) for e in effort)
    need((total, protected) == (672, 188) and protected / total >= Fraction(1, 4), 'Conservative effort reconciliation differs')
    conditioned_path = H + 'conditioned-halo-v1.json'
    conditioned = read(conditioned_path)
    halo = dict(authority='Fresh blind pass preceded conditioning. Current receiver-local changes retain all broad gates.',
        blind_before_literature=True, clients=[c['client_id'] for c in conditioned['clients']],
        client_receipts={c['client_id']: c['exact_new_trigger'] + ' ' + c['changed_typed_inputs'] + ' Guard: ' + c['hostile_check'] for c in conditioned['clients']},
        conditioned=[pin(conditioned_path), pin(D + 'review-runtime/advisory-review-v1.json')],
        hard_gates=15, hard_gates_closed=0, native_admissions=0)
    scope = read(H + 'execution-scope-v1.json')
    prior_ref = scope['complete_current_inputs']['source_followups']
    check(prior_ref)
    prior = read(prior_ref['path'])
    check(continuity['source_followups'])
    sources = read(continuity['source_followups']['path'])
    prefix = len(prior['additional_source_followups'])
    need(sources['source_actions'] == prior['source_actions'] and sources['additional_source_followups'][:prefix] == prior['additional_source_followups'], 'Source history changed')
    source_ids = {r['id'] for r in sources['additional_source_followups'][prefix:]}
    source_growth = {'t414-triangular-2609.17233v3': 17, 't414-doublecover-duality-2609.35724': 32,
                     't414-determinant-2609.23722v1': 21, 'fonollosa-2609.33491-Kummer-valuation-marking': 89}
    need(set(source_growth) == source_ids, 'Four new source identities differ')
    source_probes = continuity['source_consumer_probes']
    check(source_probes)
    source_pairs = len(read(source_probes['path'])['rows'])
    need(len(sources['source_actions']) + len(sources['additional_source_followups']) == 144, 'Current source census differs')
    source = dict(literal_source_actions=len(sources['source_actions']), additional_source_followups=len(sources['additional_source_followups']),
        inherited_supplemental_prefix=prefix, new_supplemental_sources=sorted(source_ids), source_consumer_pairs=source_pairs,
        mirrors_read_only=True, phase_evidence=[pin(p) for p in lanes],
        identity_qualification=pin(D + 'review-continuity/source-alias-identity-evidence-v1.json'),
        authority='Conserve inherited source identities and consumer pairs. Four accepted follow-up identities differ from corpus census membership; two aliases add no new source identity. Reapplication remains an addendum. Root receiver-local adjudication controls authority.',
        orthogonal_surprise='The original Work2 metric fails fixed-E Hermitian compatibility despite actual geometric edge currents. The rank-ten marking cover is a Fermat elliptic curve, whose H1 needs an actual comparison before affecting K3 H2. Same-W canonical geometry, CM15 Kummer targets and polarized Clifford/half-twist comparison create guarded cross-lineage obligations without cycles or broad benchmark closure.')
    contracts = read(CONTRACTS)
    adoption = read(ADOPTION)
    need(contracts['root_adjudicated'] and adoption['root_adjudicated'] and len(contracts['services']) == 8, 'Eight root-adopted contracts required')
    need(adoption['roles']['root_contracts'] == pin(CONTRACTS), 'Runtime adoption contract differs')
    coordinates = [['test' + str(r['ordinal']) + '-' + r['id'], r['id'],
        {k: r[k] for k in ('actual_receiver','statement','guards','remaining_operand','next_exact_test',
                          'authority_class','automatic_promotions','full_parent_closed','native_composable')}]
        for r in rows]
    for n in (8, 11):
        coordinates[n-1][2]['historical_literal_recovery'] = pin(args.binding_admission)
    reason = ('Recover twelve exact literal Theory365 Fox-H pole-obstruction and compact-Stein predicates from preserved full proofs, '
              'with zero new proof/execution credit. The exact admission and current lifecycle determine completed contexts. '
              'The successor retains 2275 pending bindings and 155 completed inputs; original broad parents and all historical contexts remain.')
    decision = dict(schema='Theory414PublicationDecisions-v1', root_adjudicated=True, adjudicated_by='root', automatic_promotions=0,
        predecessor_capture=pin(capture_path), record_count=89, new_checked_services=8, successor_test_count=89,
        first_work_number=capture['first_work_number'], new_native_rules=0, new_native_interfaces=0,
        new_exact_local_discharges=12, new_whole_binding_closures=12, binding_completion_admission=pin(args.binding_admission),
        local_binding_independent_review=pin(args.binding_review), local_binding_completion_reason=reason,
        mathematical_adjudication=pin(MATH), continuity_authority=pin(args.continuity_authority),
        reviews=[pin(p) for p in dict.fromkeys(reviews)], lane_advisories=[pin(p) for p in lanes],
        families=families, family_count=family_audit['component_count'], family_qualification=family_audit['qualification'],
        family_quotient_evidence=pin(A + 'family-quotient-proposal-v1.json'), work_groups=groups, coordinates=coordinates,
        effort_rows=effort, source_context=source, source_growth_records=source_growth,
        source_growth_reason='Append four exact reviewed source-followup identities and receiver mechanisms; preserve existing-source applications and aliases without duplicate census or execution credit.',
        halo=halo, runtime_review=adoption['roles']['runtime'], candidate_service_contracts=pin(CONTRACTS),
        publication_evidence_adoption=pin(ADOPTION),
        checked_service_authorities={s['id']: 'Root-adjudicated separately callable checked instance on the declared receiver and guards; not native composition or whole-parent completion.' for s in contracts['services']},
        checked_service_publication_metadata=dict(inherited_services=capture['previous_checked_service_count'], new_services=8,
            previous_registry=capture['checked_service_prefix'], root_admission_pending=False, runtime_review_only=False,
            root_adjudicated=True, current_admission_status='ADMITTED-CHECKED-INSTANCES'),
        optional_search_admission=None, historical_qualification_admission=None)
    return envelope(H + 'publication-decisions-v1.json', decision)

def manual_proposal(args, item):
    continuity = read(args.continuity)
    template_path = A + 'manual-input-template-v1.md'
    fragment_path = D + 'publication-prep/ledger-reference-manual-fragment-v1.md'
    template = (R / template_path).read_text()
    contracts = read(CONTRACTS)['services']
    for service in contracts:
        check(service['positive'])
        req = read(service['positive']['path'])
        need(req.get('schema') == service['input_schema'], 'Documented request schema differs')
    recipes = '\n'.join('python3 -B apoly/checked_source_service_qualified.py execute ' + s['id']
                         + ' --input ' + s['positive']['path'] for s in contracts)
    source = item['payload']['source_context']
    replacements = {
        '@@SERVICE_RECIPES@@': recipes,
        '@@SOURCE_IDENTITIES@@': str(source['literal_source_actions'] + source['additional_source_followups']),
        '@@SOURCE_PAIRS@@': str(source['source_consumer_pairs']),
        '@@ACTIVE_CONTEXTS@@': str(continuity['successor_active_contexts']),
        '@@COMPLETED_CONTEXTS@@': str(continuity['successor_completed_contexts']),
        '@@DISCOVERIES@@': str(continuity['current_discovery_questions']),
        '@@DISCOVERY_PAIRS@@': str(continuity['current_discovery_consumer_pairs']),
        '@@LEDGER_FRAGMENT@@': (R / fragment_path).read_text().rstrip(),
    }
    for old, new in replacements.items():
        need(old in template, 'Missing manual placeholder ' + old)
        template = template.replace(old, new)
    need('@@' not in template, 'Unexpanded manual placeholder')
    need(continuity['successor_pending_bindings'] == 2275 and continuity['successor_completed_inputs'] == 155
         and continuity['successor_pending_facets'] == 558, 'Literal lifecycle differs from manual')
    need(item['payload']['family_count'] == 2, 'Derived dependency components differ from manual')
    out = A + 'manual-input-proposal-v1.md'
    freeze(out, template.encode(), raw=True)
    freeze(A + 'manual-proposal-metadata-v1.json', dict(schema='Theory414ManualProposal-v1',
        status='ADVISORY-FOR-POSTPUBLICATION-ADOPTION', root_adjudicated=False,
        automatic_promotions=0, authoritative_files_written=0,
        intended_root_path=H + 'manual-input-v1.md', proposed_manual=pin(out),
        template=pin(template_path), ledger_fragment=pin(fragment_path),
        root_contracts=pin(CONTRACTS), root_selected=pin(SELECTED), continuity=pin(args.continuity),
        publication_decisions=item['intended_root_pin'],
        expected_reviewed_records=3020, expected_scoped_records=2775, historical_question_records=245,
        expected_checked_services=263, public_recipes=[dict(service=s['id'], request=s['positive']) for s in contracts],
        validation='Request paths, schemas and source pins checked here. Actual newly activated public API, current configuration and ledger resolver must be tested by root before closure; this proposal is not that test.'))

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('--continuity', required=True)
    ap.add_argument('--continuity-authority', required=True)
    ap.add_argument('--binding-admission', default=H + 'binding-completion-admission-v1.json')
    ap.add_argument('--binding-review', default=D + 'review-publication/local-binding-review-v1.json')
    ap.add_argument('--binding-effort-evidence', default=D + 'review-publication/effort-v1.json')
    ap.add_argument('--extra-review', action='append', default=[])
    args = ap.parse_args()
    item = proposal(args)
    sys.path.insert(0, str(R / D / 'publication-engineering'))
    sys.path.insert(0, str(R / D / 'publication-prep'))
    from assemble_authorized_inputs_v4 import Plan, prepare_inputs, prepare_checked_services
    plan = Plan(selection_path=SELECTED, continuity_inputs=args.continuity)
    plan.outputs[item['intended_root_path']] = encode(item['payload'])
    prepare_inputs(plan)
    prepare_checked_services(plan)
    summary = plan.summary()
    summary.update(proposed_payloads_only=True, authoritative_files_written=0,
                   virtual_preview_not_root_admission=True, stages=['inputs','checked-services'])
    freeze(A + 'publication-decisions-v1-proposal.json', item)
    freeze(A + 'no-write-preview-v1.json', summary)
    manual_proposal(args, item)
    print(json.dumps(dict(status='ADVISORY-PROPOSAL-ONLY', intended_output=item['intended_root_pin'],
        family_count=item['payload']['family_count'], effort='188/672', authoritative_files_written=0), indent=2))

if __name__ == '__main__':
    main()
