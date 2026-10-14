"""Prepare explicit, nonauthoritative Theory413 publication proposals.

Only review-assembly files are written. Intended root payloads remain nested in
advisory envelopes until root inspects and adopts them. No version discovery,
publication, registry mutation or authority decision is performed here.
"""
from __future__ import annotations
import argparse
from collections import defaultdict
from fractions import Fraction
from hashlib import sha256
import json
from pathlib import Path
import sys

R = Path(__file__).resolve().parents[3]
D = 'campaign-code/theory413/'
H = D + 'root/'
A = D + 'review-assembly/'

def need(ok, message):
    if not ok:
        raise ValueError(message)

def encode(value):
    return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=False, allow_nan=False) + '\n').encode()

def read(path):
    return json.loads((R / path).read_bytes())

def pin(path):
    raw = (R / path).read_bytes()
    return dict(path=path, bytes=len(raw), sha256=sha256(raw).hexdigest())

def check(ref):
    need(pin(ref['path']) == {k: ref[k] for k in ('path', 'bytes', 'sha256')}, 'Changed pin: ' + ref['path'])

def freeze(path, value):
    need(path.startswith(A) and Path(path).parent == Path(A), 'Write outside advisory directory')
    raw = encode(value)
    target = R / path
    target.parent.mkdir(parents=True, exist_ok=True)
    need(not target.exists() or target.read_bytes() == raw, 'Frozen advisory differs: ' + path)
    target.write_bytes(raw)

def envelope(target, payload):
    raw = encode(payload)
    return dict(schema='Theory413ProposedRootPayload-v1', status='ADVISORY-NOT-ADOPTED',
                root_adjudicated=False, automatic_promotions=0,
                intended_root_path=target,
                intended_root_pin=dict(path=target, bytes=len(raw), sha256=sha256(raw).hexdigest()),
                authority='Nested payload is proposed root wording only. This file grants no admission.',
                payload=payload)

def runtime_proposals():
    mapping_path = D + 'review-runtime/publication-role-map-v1.json'
    mapping = read(mapping_path)
    need(mapping['status'] == 'PASS' and mapping['automatic_promotions'] == 0, 'Runtime role review failed')
    roles = mapping['roles']
    for ref in roles.values():
        check(ref)
    proposal = read(roles['reviewed_contracts']['path'])
    need(proposal['root_adjudicated'] is False and proposal['root_admission_pending'] is True
         and proposal['mathematics_changed'] is False and len(proposal['services']) == 4,
         'Reviewed contract scope differs')
    contracts = dict(proposal, schema='Theory413CandidateServiceContracts-v1',
                     root_adjudicated=True, adjudicated_by='root', root_admission_pending=True,
                     selection_input=roles['reviewed_contracts'],
                     decision='Adopt these four exact independently reviewed bounded detached contracts. Registry admission and actual public invocation remain separate steps; no native or automatic promotion.')
    contract_envelope = envelope(H + 'candidate-service-contracts-v1.json', contracts)
    adoption = dict(schema='Theory413PublicationEvidenceAdoption-v1', root_adjudicated=True,
                    adjudicated_by='root', automatic_promotions=0,
                    arithmetic_or_execution_changed=False, new_mathematical_authority=False,
                    roles=dict(roles, root_contracts=contract_envelope['intended_root_pin']),
                    implementation=pin(D + 'publication-prep/publication_evidence_v1.py'),
                    independent_review=pin(D + 'review-runtime/advisory-review-v1.json'),
                    qualification=mapping['qualification'],
                    reason='Adopt exact independently reviewed operative roles and four bounded contracts, including the reviewed coupling parser repair. Preserve earlier execution evidence and mathematical authority boundaries.')
    return contract_envelope, envelope(H + 'publication-evidence-adoption-v2.json', adoption)

def family_quotient(rows, precedence_path):
    reviewed_path = D + 'review-math/per-record-adjudications-v1.json'
    reviewed = read(reviewed_path)['records']
    reviewed = list(reviewed.values()) if isinstance(reviewed, dict) else reviewed
    by = {r['ordinal']: r for r in rows}
    parent = {n: n for n in by}
    joins = []
    def find(n):
        while n != parent[n]:
            parent[n] = parent[parent[n]]
            n = parent[n]
        return n
    def join(kind, label, ordinals):
        ns = sorted(set(ordinals))
        need(ns and all(n in by for n in ns), 'Unselected family consumer')
        joins.append(dict(kind=kind, label=label, ordinals=ns))
        for n in ns[1:]:
            x, y = find(ns[0]), find(n)
            parent[max(x, y)] = min(x, y)
    tags = defaultdict(list)
    for r in reviewed:
        for tag in r['family_review_ids']:
            tags[tag].append(r['ordinal'])
    for tag, ns in sorted(tags.items()):
        join('reviewed-construction-tag', tag, ns)
    tag_components = len({find(n) for n in by})
    for i, item in enumerate(read(precedence_path)['qualifications']):
        join('completed-producer-consumers', str(i), item['consumer_test_ordinals'])
    services = defaultdict(list)
    for r in rows:
        for service in r['callable_services']:
            services[service].append(r['ordinal'])
    for service, ns in sorted(services.items()):
        join('shared-callable-service', service, ns)
    groups = defaultdict(list)
    for n in by:
        groups[find(n)].append(n)
    families = {by[n]['id']: by[min(ns)]['id'] for ns in groups.values() for n in ns}
    qualification = ('Conservative transitive dependency accounting joins reviewed construction tags, '
                     'completed-producer consumer sets and shared-service consumers. Aggregate records '
                     'can merge mathematically distinct constructions. Components are not independent '
                     'experiments, a mechanism count or a frozen ontology. Four executed trajectory '
                     'families and training ESS zero are separately reviewed quantities.')
    audit = dict(schema='Theory413ProposedDependencyFamilyQuotient-v1', root_adjudicated=False,
                 automatic_promotions=0, mathematical_admission=False,
                 review=pin(reviewed_path), precedence=pin(precedence_path),
                 selected_records=pin(H + 'selected-records-input-v1.json'),
                 tag_only_components=tag_components, joins=joins,
                 components=[dict(representative=by[min(ns)]['id'], ordinals=sorted(ns))
                             for ns in sorted(groups.values(), key=min)],
                 component_count=len(groups), qualification=qualification,
                 executed_trajectory_families=4, training_effective_sample_size=0)
    return families, audit

def publication_proposal(args, contracts, adoption):
    required = ['continuity', 'continuity_authority', 'binding_admission', 'binding_review', 'binding_effort']
    need(all(getattr(args, k) is not None for k in required), 'Full proposal requires exact continuity, authority, binding admission/review and reviewer effort arguments')
    selected_path = H + 'selected-records-input-v1.json'
    rows = read(selected_path)['records']
    by = {r['ordinal']: r for r in rows}
    need(set(by) == set(range(1, 90)) and all(r['root_adjudicated'] is True for r in rows), 'Exact root selected89 required')
    capture_path = D + 'publication-engineering/opening-capture-advisory-v1.json'
    capture = read(capture_path)
    math_path = H + 'mathematical-adjudication-v3.md'
    precedence_path = H + 'current-producer-precedence-v3.json'
    continuity = read(args.continuity)
    need(continuity['status'] == 'PASS-ADVISORY' and continuity['root_selected'] == pin(selected_path), 'Final continuity must consume exact selected revision')
    admission = read(args.binding_admission)
    need(admission['selected_records'] == pin(selected_path) and len(admission['completed_bindings']) == 12,
         'Expected exact independently reviewed twelve historical recoveries')
    need(admission['independent_review'] == pin(args.binding_review), 'Binding review/admission mismatch')
    families, family_audit = family_quotient(rows, precedence_path)
    freeze(A + 'family-quotient-proposal-v1.json', family_audit)
    outline = read(H + 'publication-outline-v1.json')
    groups = [dict(number=g['number'], title=g['title'], record_ids=[by[n]['id'] for n in g['ordinals']])
              for g in outline['work_groups']]
    lanes = [D + x for x in ('integral-history/advisory-packet-v1.json', 'analytic/advisory-packet-v1.json',
             'geometry/advisory-packet-v1.json', 'root/marking/advisory-packet-v1.json', 'runtime/advisory-packet-v2.json')]
    reviews = [D + 'review-math/advisory-packet-v1.json', D + 'review-runtime/advisory-review-v1.json',
               D + 'review-runtime/independent-runtime-reconstruction-v1.json', args.binding_review,
               args.continuity, H + 'recovered-input-consumer-associations-v1.json', *args.extra_review]
    specs = [
        ('Integral/group/recorder source constructions', 120, 46, D + 'integral-history/effort-v1.json'),
        ('Analytic source constructions', 100, 42, D + 'analytic/effort-v1.json'),
        ('Geometric source constructions', 100, 47, D + 'geometry/effort-ledger-v1.json'),
        ('Root marking, monodromy and divisor constructions', 74, 35, H + 'marking/effort-v1.json'),
        ('Runtime and trajectory implementation', 30, 0, D + 'runtime/effort-v1.json'),
        ('Fresh independent mathematical reconstruction', 60, 0, D + 'review-math/effort-v1.json'),
        ('Fresh independent runtime reconstruction', 24, 0, D + 'review-runtime/effort-v1.json'),
        ('Receiver-local continuity adjudication', 8, 0, args.continuity),
        ('Root mathematical adjudication and integration', 20, 0, math_path),
        ('Fresh blind benchmark mathematics', 6, 0, H + 'blind-adjudication-v1.json'),
        ('Fresh literal binding/publication mathematical review', args.binding_effort, 0, args.binding_effort_evidence),
    ]
    effort = [dict(lane=label, total=total, protected=protected, evidence=pin(path),
                   estimate='Retrospective normalized substantive effort, not elapsed time or independent samples. Administrative serialization, reading alone, unchanged replay and duplicate propagation excluded.')
              for label, total, protected, path in specs]
    total = sum(Fraction(str(e['total'])) for e in effort)
    protected = sum(Fraction(str(e['protected'])) for e in effort)
    need(protected == 170 and protected / total >= Fraction(1, 4), 'Protected effort floor failed')
    conditioned_path = D + 'review-math/conditioned-halo-v1.json'
    conditioned = read(conditioned_path)
    halo = dict(authority='Fresh blind pass preceded conditioning. Receiver-local changed inputs and hostile checks retain all broad gates.',
                blind_before_literature=True, clients=[c['client_id'] for c in conditioned['clients']],
                client_receipts={c['client_id']: c['exact_new_trigger'] + ' ' + c['changed_typed_inputs'] + ' Guard: ' + c['hostile_check'] for c in conditioned['clients']},
                conditioned=[pin(conditioned_path), pin(D + 'runtime/advisory-packet-v2.json')],
                hard_gates=15, hard_gates_closed=0, native_admissions=0)
    scope = read(H + 'execution-scope-v1.json')
    prior_ref = scope['complete_current_inputs']['source_followups']
    check(prior_ref)
    prior = read(prior_ref['path'])
    check(continuity['source_followups'])
    sources = read(continuity['source_followups']['path'])
    prefix = len(prior['additional_source_followups'])
    need(sources['source_actions'] == prior['source_actions'] and sources['additional_source_followups'][:prefix] == prior['additional_source_followups'], 'Source history prefix differs')
    source_ids = {r['id'] for r in sources['additional_source_followups'][prefix:]}
    source_growth = {
        'entropy-tail-holder-2609.19217v1': 11,
        '2609.17802v1-conditional-coupling': 56,
        '2609.17703v1-prym-polarization': 43,
        'chen-lee-2609.37268v1-A-root-monodromy': 89,
        'maxim-vanishing-2020-Thom-Sebastiani': 89,
    }
    need(set(source_growth) == source_ids, 'Five reviewed new-source identities differ')
    source_probes = continuity['source_consumer_probes']
    check(source_probes)
    source_pairs = len(read(source_probes['path'])['rows'])
    need(len(sources['source_actions']) + len(sources['additional_source_followups']) == 140 and source_pairs == 647,
         'Final source identity/consumer counts differ from explicit scope')
    source = dict(literal_source_actions=len(sources['source_actions']), additional_source_followups=len(sources['additional_source_followups']),
                  inherited_supplemental_prefix=prefix, new_supplemental_sources=sorted(source_ids), source_consumer_pairs=source_pairs,
                  mirrors_read_only=True, phase_evidence=[pin(p) for p in lanes],
                  authority='Conserve exact inherited source identities and consumer pairs. New applications of existing papers remain addenda. Root receiver-local adjudication, never source proximity, admits mathematics.',
                  orthogonal_surprise='Original GEM entropy convergence and digital atomicity have different receivers. Corrected AS3 coordinates, CM15 sixfold supports and End(E) coefficients sharpen prior scope. A local order-three NS inertia constrains any global marking cover. These do not close broad benchmark gates.')
    new_services = contracts['payload']['services']
    authority = 'Root-adjudicated separately callable checked instance on the declared receiver and guards; not native composition or whole-parent completion.'
    coordinates = [['test' + str(r['ordinal']) + '-' + r['id'], r['id'],
                    {k:r[k] for k in ('actual_receiver', 'statement', 'guards', 'remaining_operand', 'next_exact_test',
                                     'authority_class', 'automatic_promotions', 'full_parent_closed', 'native_composable')}]
                   for r in rows]
    coordinates[10][2]['recovered_literal_consumer_associations'] = pin(H + 'recovered-input-consumer-associations-v1.json')
    need(rows[10]['ordinal'] == 11, 'Coordinate recovery qualification requires ordinal11')
    decision = dict(schema='Theory413PublicationDecisions-v1', root_adjudicated=True, adjudicated_by='root', automatic_promotions=0,
                    predecessor_capture=pin(capture_path), record_count=89, new_checked_services=4, successor_test_count=89,
                    first_work_number=capture['first_work_number'], new_native_rules=0, new_native_interfaces=0,
                    new_exact_local_discharges=12, new_whole_binding_closures=12, binding_completion_admission=pin(args.binding_admission),
                    local_binding_independent_review=pin(args.binding_review),
                    local_binding_completion_reason='Recover twelve exact literal Theory365 predicates from preserved proofs, with no new proof or execution credit. Forty-nine contexts become completed inputs. The successor retains2287 pending bindings,143 completed inputs,560 pending facets,63 broad parents and all5353 historical contexts; active5119/completed234. All broad original parents remain pending.',
                    mathematical_adjudication=pin(math_path), continuity_authority=pin(args.continuity_authority),
                    reviews=[pin(p) for p in dict.fromkeys(reviews)], lane_advisories=[pin(p) for p in lanes],
                    families=families, family_count=family_audit['component_count'], family_qualification=family_audit['qualification'],
                    family_quotient_evidence=pin(A + 'family-quotient-proposal-v1.json'), work_groups=groups,
                    coordinates=coordinates,
                    effort_rows=effort, source_context=source, source_growth_records=source_growth,
                    source_growth_reason='Append five exact new identities and implemented receiver mechanisms; retain all old-source applications without duplicate census or execution credit.',
                    halo=halo, runtime_review=adoption['payload']['roles']['runtime'],
                    candidate_service_contracts=contracts['intended_root_pin'], publication_evidence_adoption=adoption['intended_root_pin'],
                    checked_service_authorities={s['id']:authority for s in new_services},
                    checked_service_publication_metadata=dict(inherited_services=capture['previous_checked_service_count'],new_services=4,previous_registry=capture['checked_service_prefix'],root_admission_pending=False,runtime_review_only=False,root_adjudicated=True,current_admission_status='ADMITTED-CHECKED-INSTANCES'),
                    optional_search_admission=None, historical_qualification_admission=pin(H + 'historical-qualification-admission-v1.json'))
    return envelope(H + 'publication-decisions-v1.json', decision)

def main():
    ap = argparse.ArgumentParser(description=__doc__)
    ap.add_argument('stage', choices=['runtime', 'all'])
    ap.add_argument('--continuity')
    ap.add_argument('--continuity-authority')
    ap.add_argument('--binding-admission')
    ap.add_argument('--binding-review')
    ap.add_argument('--binding-effort', type=int)
    ap.add_argument('--binding-effort-evidence', default=D + 'review-publication/effort-v1.json')
    ap.add_argument('--extra-review', action='append', default=[])
    args = ap.parse_args()
    contracts, adoption = runtime_proposals()
    envelopes = [contracts, adoption]
    if args.stage == 'all':
        need(args.binding_effort is None or args.binding_effort > 0, 'Substantive reviewer effort must be positive')
        envelopes.append(publication_proposal(args, contracts, adoption))
    for item in envelopes:
        name = Path(item['intended_root_path']).name.replace('.json', '-proposal.json')
        freeze(A + name, item)
    sys.path.insert(0, str(R / D / 'publication-engineering'))
    from assemble_authorized_inputs_v4 import Plan, prepare_inputs, prepare_checked_services
    from publication_evidence_v1 import load_adoption, service_contract_bridge, native_bridge, trajectory_publication_view
    plan = Plan(selection_path=H + 'selected-records-input-v1.json', continuity_inputs=args.continuity)
    for item in envelopes:
        plan.outputs[item['intended_root_path']] = encode(item['payload'])
    adopted = load_adoption(plan.read, plan.pin)
    runtime = plan.read(adopted['roles']['runtime']['path'])
    bridge = service_contract_bridge(plan.read, plan.pin, adopted, runtime, adopted['roles']['root_contracts'])
    native = native_bridge(plan.read, plan.pin, adopted, runtime,
                           plan.read(adopted['roles']['native']['path']), plan.capture)
    trajectory = trajectory_publication_view(plan.read, plan.pin, adopted)[2]
    freeze(A + 'runtime-bridge-preview-v1.json', dict(
        schema='Theory413AdvisoryRuntimeBridgePreview-v1', status='PASS-VIRTUAL-NO-WRITE',
        root_adjudicated=False, automatic_promotions=0, authoritative_files_written=0,
        service_bridge=bridge, native_counts=native, trajectory=trajectory,
        operative_roles=pin(D + 'review-runtime/publication-role-map-v1.json')))
    if args.stage == 'all':
        prepare_inputs(plan)
        prepare_checked_services(plan)
        summary = plan.summary()
        summary.update(proposed_payloads_only=True, authoritative_files_written=0,
                       virtual_preview_not_root_admission=True, stages=['inputs', 'checked-services'])
        freeze(A + 'no-write-preview-v1.json', summary)
    print(json.dumps(dict(status='ADVISORY-PROPOSALS-ONLY', intended_outputs=[i['intended_root_pin'] for i in envelopes],
                          authoritative_files_written=0), indent=2))

if __name__ == '__main__':
    main()
