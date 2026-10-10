#!/usr/bin/env python3
"""Prepare an INACTIVE Theory368 serializer package in this child only.

Standard library only. No Source/search owner, native constructor, publication,
atlas/grammar/default/Git write or mathematical promotion occurs here.
"""
from __future__ import annotations

import copy
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
CHILD = 'campaign-code/theory368/postchange/'
PREFIX = 'publication-draft-publisher-'
assert HERE.relative_to(ROOT).as_posix() == CHILD.rstrip('/')
ADJ = CHILD + 'root-science-adjudication-v2.json'
EXPECTED_ADJ_SHA = '07b108e57864ce05eccfb643ec0f916adb27978af70f969c4e689b3c94a16dee'
ASSIGNMENT = 'campaign-code/theory368/scope-design/assignment-view-v1.json'
SCOPE = 'campaign-code/theory368/execution-scope-v1.json'
ADDITIONS = CHILD + 'continuity-draft-successor-additions-v3.json'
FACETS = CHILD + 'continuity-draft-all-new-facets-v3.json'
FIRST_WORK = 41872


def canonical(value):
    return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=True)


def digest(value):
    return hashlib.sha256(canonical(value).encode()).hexdigest()


def read(path):
    return json.loads((ROOT / path).read_text())


def pin(path):
    data = (ROOT / path).read_bytes()
    return {'path': str(path), 'bytes': len(data), 'sha256': hashlib.sha256(data).hexdigest()}


def write(name, value):
    assert name.startswith(PREFIX) and '/' not in name
    target = HERE / name
    data = (json.dumps(value, indent=2, sort_keys=True, ensure_ascii=True) + '\n').encode()
    if target.exists():
        assert target.read_bytes() == data, 'Use an append-only successor version: ' + name
    else:
        target.write_bytes(data)
    return pin(CHILD + name)


def ref(path, pointer, value):
    return {'manifest': pin(path), 'json_pointer': pointer,
            'canonical_sha256': digest(value), 'full_record_preserved': True}


def unique(values):
    seen, out = set(), []
    for v in values:
        key = canonical(v)
        if key not in seen:
            seen.add(key)
            out.append(v)
    return out


def source_pin(p):
    # Keep old inventories byte-identical. New physical source identities are
    # absolute, preserving the precise read-only mirror and version chosen.
    path = str((ROOT / p['path']).resolve())
    actual = pin(path)
    assert actual['sha256'] == p['sha256'], p['path']
    if 'bytes' in p:
        assert actual['bytes'] == p['bytes'], p['path']
    return actual


def prepare():
    assert pin(ADJ)['sha256'] == EXPECTED_ADJ_SHA
    adjudication = read(ADJ)
    assert adjudication['schema'] == 'Theory368RootScientificAdjudication-v2'
    assert adjudication['adjudicated_by'] == 'root'
    assert adjudication['automatic_promotions'] == 0
    assert adjudication['mathematical_admission_completed'] is True
    science = copy.deepcopy(adjudication['components'])
    assert len(science) == 44 and len({c['slug'] for c in science}) == 44
    assert all(c['adjudicated_by'] == 'root' for c in science)
    advisory = read(CHILD + 'publication-draft-components-v2.json')['components']
    assert {c['slug'] for c in science} == {c['slug'] for c in advisory}
    old_science = {c['slug']: c for c in advisory}
    for c in science:
        before = old_science[c['slug']]
        assert c['proof'] == before['proof'] and c['debt'] == before['debt']
        assert all(g in c['guards'] for g in before['guards'])
    by_slug = {c['slug']: c for c in science}
    schemas = copy.deepcopy(read(CHILD + 'publication-draft-schemas-v2.json')['schemas'])
    for s in schemas:
        c = by_slug[s['component_slug']]
        assert s['proof'] == c['proof']
        s['guards'] = unique(s['guards'] + c['guards'])
        s['source_root_adjudication'] = pin(ADJ)
        assert s['executor'] is None and not s['semantic_executable']
    links = copy.deepcopy(read(CHILD + 'publication-draft-links-v2.json')['links'])
    coordinates = copy.deepcopy(read(CHILD + 'publication-draft-coordinates-v2.json')['coordinates'])
    for c in coordinates:
        c['guards'] = unique(c['guards'] + by_slug[c['component_slug']]['guards'])
    assert len(schemas) == 44 and len(links) == 26 and len(coordinates) == 20

    assignment, scope = read(ASSIGNMENT), read(SCOPE)
    additions, facets = read(ADDITIONS), read(FACETS)
    assert len(scope['questions']) == len(assignment['parents']) == len(additions['parents']) == 63
    assert len(facets['facets']) == len(additions['new_discovered_facets']) == 42
    assert sum(r['old_operative_incidence_count'] for r in additions['parents']) == 804
    assert sum(r['new_facet_parent_binding_count'] for r in additions['parents']) == 183
    assert sum(len(r['append_fields']['current_facet_receiver_interpretations']) for r in additions['parents']) == 987
    assert sum(len(r['append_fields']['complete_theory368_owner_application_refs']) for r in additions['parents']) == 63
    originals = {q['commitment_id']: (i, q) for i, q in enumerate(scope['questions'])}
    add_map = {q['commitment_id']: (i, q) for i, q in enumerate(additions['parents'])}
    assert set(originals) == set(add_map) == set(assignment['parents'])
    rows, questions = [], []
    for cid, (i, q) in originals.items():
        ai, added = add_map[cid]
        assert added['full_original_question'] == q['question']
        assert added['completion_test'] == q['completion_test']
        # Exact complete rows remain in the immutable context packet. The atlas
        # node contains pinned pointers, rather than truncating any variant.
        row = {
            'commitment_id': cid, 'question': q['question'],
            'completion_test': q['completion_test'],
            'original_parent': ref(SCOPE, '/questions/' + str(i), q),
            'complete_assignment_parent': ref(ASSIGNMENT, '/parents/' + cid, assignment['parents'][cid]),
            'complete_current_context': ref(ADDITIONS, '/parents/' + str(ai), added),
            'all_inherited_and_new_interpretations': ref(ADDITIONS, '/parents/' + str(ai) + '/append_fields/current_facet_receiver_interpretations', added['append_fields']['current_facet_receiver_interpretations']),
            'complete_new_discovery_questions': ref(ADDITIONS, '/parents/' + str(ai) + '/append_fields/complete_theory368_new_discovery_questions', added['append_fields']['complete_theory368_new_discovery_questions']),
            'owner_application_refs': added['append_fields']['complete_theory368_owner_application_refs'],
            'inherited_operative_incidences': added['old_operative_incidence_count'],
            'new_facet_parent_bindings': added['new_facet_parent_binding_count'],
            'total_current_contexts': len(added['append_fields']['current_facet_receiver_interpretations']),
            'remaining_full_parent_operand': added['append_fields']['current_parent_remaining_operand_from_theory368_advisory'],
            'current_metadata_watches': added['append_fields']['actual_theory368_metadata_watch_refs'],
            'original_registered_next_action': q.get('original_registered_next_action'),
            'parent_closed': False, 'automatic_promotions': 0,
            'context_authority': 'Exact immutable question/context evidence; scientific root review and final current Source/native watch remain distinct.',
        }
        rows.append(row)
    context = {
        'schema': 'Theory368ExactQuestionContext-v1', 'automatic_promotions': 0,
        'adjudicated_by': None, 'authoritative': False, 'requires_root_publication_adoption': True,
        'full_original_questions_and_all_guards_preserved': True,
        'scopes': assignment['scopes'], 'whole_historical_scope': pin(SCOPE),
        'complete_assignment': pin(ASSIGNMENT), 'complete_successor_additions': pin(ADDITIONS),
        'complete_new_facets': pin(FACETS), 'root_scientific_admission': pin(ADJ),
        'counts': {'parents': 63, 'inherited_operative_contexts': 804, 'new_facet_parent_bindings': 183, 'total_contexts': 987, 'new_facets': 42, 'full_historical_variant_count': assignment['counts']['full_canonical_variants']},
        'rows': rows, 'broad_parent_closures': 0,
        'authority': 'Inactive literal publication draft; contexts and all guards are conserved, not converted to proved or executable receivers.',
    }
    context_pin = write(PREFIX + 'question-context-v1.json', context)
    context_destination = 'theory368-question-context-v1.json'
    for i, row in enumerate(rows):
        cid = row['commitment_id']
        questions.append({
            'slug': 'question-' + cid,
            'title': 'Persistent question: ' + row['question'],
            'proof': context_destination, 'parent_slug': 'question-' + cid,
            'relation_kind': 'retained-pending-full-question-context',
            'guards': ['The exact original question, completion test, all historical variants and every current context remain operative.', '804 inherited contexts and183 new bindings are append-only; a local result never closes its broader parent.', 'Source proximity, metadata search and context conservation do not produce native operands or promote a theorem.'],
            'debt': row['remaining_full_parent_operand'],
            'adjudicated_by': None, 'automatic_promotions': 0,
            'metadata': {'authority_class': 'pending-research-question', 'authority': 'Exact full question/context conservation, pending root publication adoption.', 'status': 'pending; original broader completion test remains open', 'semantic_executable': False, 'automatic_promotions': 0, 'commitment_id': cid, 'question': row['question'], 'completion_test': row['completion_test'], 'full_original_parent_closed': False, 'context_ref': {'manifest': context_pin, 'json_pointer': '/rows/' + str(i), 'canonical_sha256': digest(row), 'full_record_preserved': True}, 'exact_original_scope_parent': row['original_parent'], 'all_current_contexts': row['all_inherited_and_new_interpretations'], 'all_new_discovery_questions': row['complete_new_discovery_questions'], 'context_counts': {'inherited': row['inherited_operative_incidences'], 'new': row['new_facet_parent_bindings'], 'total': row['total_current_contexts']}, 'root_scientific_admission': pin(ADJ)},
        })

    fresh = []

    def add_source(source_id, primary, passages, guards, packet, pointer, title=None, authority='fresh-primary'):
        physical = source_pin(primary)
        records = [source_pin(p) for p in passages]
        fresh.append({'source_id': source_id, 'title': title or source_id.replace('-', ' '), 'primary': physical, 'passages': records, 'guards': guards, 'source_packet': pin(packet), 'source_json_pointer': pointer, 'provenance_class': authority, 'automatic_promotions': 0})

    geometry_guards = {
        'genus2-rational-cycle-class': ['Actual smooth proper fine compactified universal Jacobian with zero or one marking; rational Chow/even-cohomology comparison.', 'Existence/comparison does not produce six labelled cycles, integral descent or the same-stack target intersection matrix.'],
        'oriented-pinch-attaching': ['Actual oriented collapse/pinch/cofibre data on quaternionic projective carrier of dimension4n.', 'Not a theorem realizing every chain map on Q or extending its actual three-skeleton map over degree4.'],
        'corners-relative-common-refinement': ['Finite ball complexes, relative outer-face homotopies, determinant lines and finite-dimensional unimodular Lie algebra.', 'Radial corner blowdowns do not identify algebraic CM7 blowups, logarithmic deRham or stronger cyclic retract data.'],
        'Hermitian-integral-transfer': ['Actual finite flat maps between nonsingular projective numerical-cycle receivers; prime-to-p invariant lattice hypotheses.', 'Projection/degree formulas do not determine global integral Chow kernel, bad-prime descent or cubic329 cycle transport.'],
    }
    path = 'campaign-code/theory368/geometry/source-selection-v1.json'
    for i, s in enumerate(read(path)['sources']):
        add_source(s['source_id'], s['full_source'], s['spans'], geometry_guards[s['source_id']], path, '/sources/' + str(i))
    path = 'campaign-code/theory368/geometry/source-surprise-addendum-v1.json'
    s = read(path)
    add_source('mixed-Tate-lowest-weight-cycle', s['full_source'], [s['passage']], [s['exact_hypotheses'], 'No cluster theorem or proper-cycle conclusion is transferred to the affine arrangement V.'], path, '')
    clock_guards = {
        'cbf-representation': ['Complete Bernstein/Stieltjes representation hypotheses and marked cut/domain retained.', 'Actual original Psi must satisfy its own positivity and rate-domain checks; a source transform identity is not a supplied sampler.'],
        'resolvent-form-cyclic': ['Actual declared cyclic normal state, resolvents and closed quadratic-form domain; bounded approximations/convergence are required.', 'No arbitrary entangled full-channel entropy optimum or physical state map is supplied by the source.'],
        'finite-entropy-fixed-algebra': ['Finite vonNeumann/QMS and fixed-algebra-relative entropy assumptions retained, including declared trace and ancilla domains.', 'Finite primitive/relative source theorem does not give ordinary global HC or unrestricted original-channel cb bounds.'],
        'hypercontractivity-nonprimitive': ['Nonprimitive/fixed algebra guards retained; ordinary Lp->Lq claims must be challenged on actual fixed projections.', 'Relative/amalgamated formulations remain separate from ordinary hypercontractivity.'],
        'kahler-RCD-native-guards': ['Compact normal Kahler space with klt singularities, bounded potentials, adapted Lp and Ricci assumptions.', 'Actual real angular torus, open Fermat chart and nonproper V fail the source-native hypotheses.'],
        'thorin-positive-domain': ['The source finite-first-scale-moment hypothesis is retained; positive compact/damped receiver tests need their own locally finite measure argument.', 'The actual original infinite-mass/infinite-mean law is an independent receiver extension, not the source theorem.'],
    }
    for path in ['campaign-code/theory368/clock-object/source-discovery-freeze-v1.json', 'campaign-code/theory368/clock-object/source-discovery-freeze-v2.json']:
        for i, s in enumerate(read(path)['sources']):
            add_source(s['source_id'], {'path': s['physical_path'], 'sha256': s['source_sha256']}, [{'path': s['span_path'], 'sha256': s['span_sha256']}], clock_guards[s['source_id']], path, '/sources/' + str(i))
    path = 'campaign-code/theory368/clock-object/source-discovery-freeze-v3.json'
    s = read(path)
    add_source(s['source_id'], {'path': s['physical_path'], 'sha256': s['source_sha256']}, [{'path': s['span_path'], 'sha256': s['span_sha256']}], [s['source_guard'], 'Actual weighted adjoint correction changes velocity/forcing; original initialized machine conjugacy remains absent.'], path, '')
    path = 'campaign-code/theory368/higher-history/fresh-source-before-choice-v1.json'
    for i, s in enumerate(read(path)['sources']):
        add_source(s['source_id'], s['full_source'], [p['pin'] for p in s['spans']], [s['receiver_reading'], s['source_authority'], 'Actual original initialized receiver, full native maps and prescribed operation/forcing/observer adapters must be supplied separately.'], path, '/sources/' + str(i))
    path = 'campaign-code/theory368/root/nygaard-completion-source-adjudication-v1.json'
    s = read(path)
    add_source('finite-geometric-perfection-derived-completion', s['source'], [s['excerpt']], [s['source_result'], s['reopening'], 'The new pro-zero coefficient-kernel calculation is not attributed to the source, nor an infinite Nygaard/solid tensor-limit bridge.'], path, '')
    path = 'campaign-code/theory368/root/moment-source-adjudication-v1.json'
    s = read(path)
    add_source('Hamiltonian-moment-action-correspondence', s['source'], [s['excerpt']], [s['mechanism'], s['theorem_guard'], 'Negative infinitesimal convention, shared covector composition, full signs and actual carrier retained; no open-chart Floer transport.'], path, '')
    path = 'campaign-code/theory368/review/conditioned-halo/orthogonal-exact-source-probe-v1.json'
    s = read(path)
    add_source('Heisenberg-contact-stable-rigidity', s['source_pin'], [p.get('pin', p) for p in s['spans']], s['source_guards'] + ['Source CMC/stability theorem requires n>=2 and actual bounded-region/C2-variation data; not applied to the compact n=1 nilmanifold.', 'Contact normalization is an independently reconstructed local mechanism; Ricci/gap results are not source CMC conclusions.'], path, '')

    # Two readings of the same entropy/HC primary retain separate mechanism
    # records but share one physical source card. Do not count them twice.
    grouped = {}
    for r in fresh:
        grouped.setdefault((r['primary']['path'], r['primary']['sha256']), []).append(r)
    assert len(fresh) == 18 and len(grouped) == 17
    fresh_primaries = [dict(primary=rs[0]['primary'], mechanisms=rs, guards=unique([g for r in rs for g in r['guards']])) for rs in grouped.values()]

    foundations = []
    path = 'campaign-code/theory368/root/annals2003-source-pin-v1.json'
    s = read(path)
    foundations.append({'source_id': 'Dimca-Papadima2003-Proposition14', 'title': s['paper'], 'primary': source_pin(s['pdf']), 'passages': [], 'guards': ['Exact essential arrangement and ALL projective flat/infinity transversality hypotheses.', 'The theorem gives SOME minimal CW skeleton; no identification with prescribed Q or its retained attaching maps.'] + s['hostiles'], 'source_packet': pin(path), 'source_json_pointer': '', 'provenance_class': 'imported-primary-foundation', 'automatic_promotions': 0})
    path = 'campaign-code/theory368/geometry/primary-Chow-source-pins-v1.json'
    for i, s in enumerate(read(path)['sources']):
        foundations.append({'source_id': s['source_id'], 'title': s['source_id'] + ' ordinary Chow foundation', 'primary': source_pin(s), 'passages': [], 'guards': ['Integral ordinary Chow localization/affine-bundle pullback with actual grading and receiver.', 'Higher/relative Chow, compact target cycles, integral Betti periods and nonproper MHS are separate operations.'], 'source_packet': pin(path), 'source_json_pointer': '/sources/' + str(i), 'provenance_class': 'imported-primary-foundation', 'automatic_promotions': 0})
    assert len(foundations) == 3
    source_context = {
        'schema': 'Theory368SelectedSourceContext-v1', 'adjudicated_by': None,
        'automatic_promotions': 0, 'authoritative': False,
        'parent_manifest': pin('theory367-source-context-manifest-v1.json'),
        'mirrors_read_only': True, 'fresh_primary_count': 17, 'fresh_mechanism_reading_count': 18,
        'fresh_primaries': fresh_primaries, 'additional_imported_foundations': foundations,
        'source_paper_theorems_are_not_receiver_maps': True,
        'root_receiver_review': adjudication['main_review'], 'root_scientific_admission': pin(ADJ),
    }
    old_context = read('theory367-source-context-manifest-v1.json')
    sources = copy.deepcopy(old_context['selected_sources'])
    documents = copy.deepcopy(old_context['selected_source_documents'])
    physical_keys = {(str((ROOT / p['path']).resolve()), p['sha256']) for p in sources}
    for r in fresh + foundations:
        documents = unique(documents + [r['source_packet']])
        for p in [r['primary']] + r['passages']:
            key = (str((ROOT / p['path']).resolve()), p['sha256'])
            if key not in physical_keys:
                sources.append(p)
                physical_keys.add(key)
    source_context.update(selected_source_documents=documents, selected_sources=sources,
                          current_selected_source_entries=len(sources), immutable_parent_selected_source_prefix=True)
    source_context_pin = write(PREFIX + 'source-context-v1.json', source_context)
    old_cards = read('theory367-external-sourcecards-v1.json')
    cards = copy.deepcopy(old_cards['cards'])
    assert len(cards) == 15
    for rs in list(grouped.values()) + [[r] for r in foundations]:
        r = rs[0]
        ident = re.sub('[^a-z0-9]+', '-', r['source_id'].lower()).strip('-')
        guards = unique([g for record in rs for g in record['guards']])
        source_path = r['primary']['path']
        match = re.search('/arxiv/([^/]+)/', source_path)
        paper_id = match.group(1) if match else r['source_id']
        cards.append({
            'id': 'source-t368-' + ident, 'paper_id': paper_id,
            'title': r['title'], 'name': r['title'],
            'text': r['title'] + ' ' + ' '.join(record['source_id'] for record in rs) + ' ' + ' '.join(guards),
            'collection': 'reviewed-external-source-card',
            'source': r['primary'], 'source_ref': r['primary'],
            'source_identity': {'physical_path': source_path, 'sha256': r['primary']['sha256'], 'version': paper_id},
            'selected_primary_anchors': [r['primary']],
            'selected_passages': unique([p for record in rs for p in record['passages']]),
            'provenance_records': rs, 'guards': guards,
            'input_sort': 'SourceCard', 'executable': False, 'semantic_executable': False,
            'native_input_inferred': False, 'automatic_promotions': 0,
            'authority': 'Exact pinned source-scoped primary reading; written receiver mathematics requires separate root adjudication.',
            'receiver_adapter_obligation': 'Supply the actual receiver maps, coefficients, domains, grading/variance/orientation and native construction; source cards do not cast into theorem or executor.',
            'root_publication_adoption_pending': True,
        })
    assert len(cards) == 35 and len({c['id'] for c in cards}) == 35
    assert cards[:15] == old_cards['cards']
    source_inventory = {'schema': 'Theory368ExternalSelectedSources-v1', 'adjudicated_by': None, 'automatic_promotions': 0, 'activation_review_pending': True, 'parent_inventory': pin('theory367-external-sourcecards-v1.json'), 'selected_source_manifest': 'theory368-source-context-manifest-v1.json', 'card_count': len(cards), 'cards': cards, 'new_cards': 20, 'fresh_primary_cards': 17, 'additional_foundation_cards': 3, 'old_cards_preserved_exactly': 15, 'source_card_cast': False, 'new_native_rules': 0, 'mirrored_corpus_counts_changed': False}
    source_cards_pin = write(PREFIX + 'sourcecards-v1.json', source_inventory)

    old_contracts = read('theory367-mechanism-contracts-v1.json')['contracts']
    contracts = copy.deepcopy(old_contracts)
    assert len(contracts) == 32
    schema_map = {s['component_slug']: s for s in schemas}
    for c in science:
        s = schema_map[c['slug']]
        contracts.append({'id': 'mechanism-t368-' + c['slug'], 'name': c['title'], 'text': c['title'] + ' ' + str(c.get('metadata', {}).get('statement', c.get('result', ''))) + ' ' + str(c['debt']), 'input_sort': s['inputs'][0], 'input_sorts': s['inputs'], 'output_sort': s['output'], 'guards': unique(s['guards'] + c['guards']), 'falsifier': c['debt'], 'residual_debt': c['debt'], 'root_written_proof': pin(c['proof']), 'additional_evidence': c.get('additional_evidence', []), 'authority': c.get('metadata', {}).get('authority', 'root-adjudicated scoped written mathematics'), 'root_scientific_admission': pin(ADJ), 'semantic_executable': False, 'executable': False, 'executor': None, 'native_input_inferred': False, 'automatic_promotions': 0, 'component_slug': c['slug'], 'written_contract': s, 'parent_question_ids': c['original_question_ids'], 'broader_parent_closed': False, 'training_family': c['metadata'].get('mathematical_family', c['metadata'].get('proposed_training_family', c['slug']))})
    assert len(contracts) == 76 and contracts[:32] == old_contracts
    assert len({c['id'] for c in contracts}) == 76
    mechanism_inventory = {'schema': 'Theory368WrittenMechanisms-v1', 'adjudicated_by': None, 'automatic_promotions': 0, 'requires_root_publication_adoption': True, 'parent_inventory': pin('theory367-mechanism-contracts-v1.json'), 'contracts': contracts, 'old_contracts_preserved_exactly': 32, 'new_written_contracts': 44, 'new_native_rules': 0, 'authority_boundary': 'Reviewed written result/guarded recipe retrieval only. No new executable port, native input inference, theorem promotion or broader closure.'}
    mechanism_pin = write(PREFIX + 'mechanisms-v1.json', mechanism_inventory)

    groups = [
        ('Actual Q producers, universal higher information and hostile powers', ['continuous-q-full95-singular-producer','naive-q-power-naturality-obstruction','enriched-q-universal-higher-module','q-pinch-four-extension-obstruction','free-enriched-heis-centralizer-hostile']),
        ('Actual affine periods, minimal-model guards and local moment geometry', ['affine-v-integral-residue-periods-full95','affine-v-all-projective-flats-minimal-cw-guard','affine-v-positive-chow-vanishing','affine-period-local-hamiltonian-moment-graph','actual-v-period-radius-energy-separator','compact-kahler-rcd-native-guard-boundary']),
        ('Relative CM7 comparisons and mixed coefficient cycle components', ['weighted-cm7-proper-common-open-relative-comparison','mixed-k4-cm7-sixslot-rational-cycle-components']),
        ('Original poly power matrices and Frobenius equivariance obstruction', ['original-poly-actual-power-topology-matrix','original-poly-frobenius-equivariant-embedding-obstruction']),
        ('Literal refined covers and character-indexed signed powers', ['literal-refined-cover-integral-transfer','original-signed-local-system-derived-cover','original-poly-power-sign-coefficient-variance','original-poly-signed-power-top-rank55','literal-refined-cover-vertex-conditional-average']),
        ('Original Gamma rate/jump analysis and all-order difference domains', ['sharp-original-clock-positive-rate-endpoint','even-clock-smooth-nonanalytic-mellin-cancellations','infinite-mean-original-positive-domain-jump','gamma-l2-allorder-difference-domain']),
        ('Full metric, law fibres and faithful weighted state operands', ['rank-two-original-fullmetric-lower-gap','enriched-angular-and-compressed-form-receiver','faithful-selected-original-normal-state-form','rank-six-fermat-law-tensor-with-fibres','weighted-recorder-adjoint-correction']),
        ('Actual crossed matrix states, complete order and BKM modes', ['literal-crossed-m3-entangled-complete-order','actual-entangled-noncommuting-bkm-modes','actual-fixed-projection-hc-hostile']),
        ('Marked histories, whole-box prisms and guarded operation composition', ['marked-clock-history-moments','whole-tagged-box-singular-prism','marked-clock-finite-prefix-future-event-obstruction','restricted-eml-composition-field-boundary']),
        ('Exact dense Work2 optimization and higher apex coherence', ['dense84-three-exact-global-radii','general5-apex6-choice-coherence','general7-apex8-choice-coherence']),
        ('Fixed geometric Nygaard cones and Witt coefficient completion', ['fixed-projective-witt-completion-derived-kernel']),
        ('Retained contact loops, full heat tensor and exact Ricci trajectory', ['contact-normalized-nilpotent-loop-connection','actual-contact-nilmanifold-gamma-heat-exact-gap','same-nilmanifold-volume-periods-different-gamma-gap','actual-contact-ricci-gamma-spectral-trajectory']),
    ]
    covered = [s for _, ids in groups for s in ids]
    assert len(covered) == len(set(covered)) == 44 and set(covered) == set(by_slug)
    works = [{'title': title, 'proof': by_slug[ids[0]]['proof'], 'component_slugs': ids, 'additional_evidence': unique([p for slug in ids for p in by_slug[slug]['evidence']]), 'parent_question_ids': sorted({p for slug in ids for p in by_slug[slug]['original_question_ids']}), 'recovery_group_not_independent_theorem': True} for title, ids in groups]
    works.append({'title': 'Persistent research context and exact source/mechanism inventories', 'proof': adjudication['main_review']['path'], 'component_slugs': [q['slug'] for q in questions], 'additional_evidence': [context_pin, source_context_pin, source_cards_pin, mechanism_pin, pin(ADDITIONS), pin(FACETS)], 'parent_question_ids': list(originals), 'recovery_group_not_independent_theorem': True})
    all_components = science + questions
    assert len(all_components) == len({c['slug'] for c in all_components}) == 107
    main_review = adjudication['main_review']
    spec = {
        'schema': 'Theory368InactivePublicationSpec-v1', 'campaign': 368,
        'title': 'Actual marked geometry, full tensor/clock receivers and persistent cross-line frontier',
        'adjudicated_by': None, 'requires_root_adoption': True,
        'automatic_promotions': 0, 'inactive': True,
        'baseline': pin('theory368-baseline.json'),
        'required_root_scientific_adjudication': pin(ADJ),
        'required_root_scientific_schema': adjudication['schema'],
        'main_review': main_review,
        'active_search': 'theory368-search-current-v1.json',
        'guards': ['automatic_promotions=0; root receiver-local mathematical adjudication is the admission boundary.', 'Exact coefficients, grading, variance, domain, branch, orientation, retained choices, source/native realization and missing operands remain operative.', 'Every broader parent remains pending; neither source proximity nor a local example closes a full question.', 'Written scientific results and source cards are not new native executable ports. Existing operational interfaces are unchanged.', 'The four contact/Ricci components are one primary mathematical family, not four independent training examples.'],
        'components': all_components, 'schemas': schemas, 'coordinates': coordinates,
        'links': links, 'coherences': [], 'works': works, 'first_work': FIRST_WORK,
        'recovery_groups_are_proposed': True,
        'artifact_copies': {context_destination: context_pin, 'theory368-source-context-manifest-v1.json': source_context_pin, 'theory368-external-sourcecards-v1.json': source_cards_pin, 'theory368-mechanism-contracts-v1.json': mechanism_pin},
        'preserved_inputs': [pin(ADJ), pin(ASSIGNMENT), pin(SCOPE), pin(ADDITIONS), pin(FACETS), pin(CHILD + 'publication-draft-components-v2.json'), pin(CHILD + 'publication-draft-schemas-v2.json'), pin(CHILD + 'publication-draft-coordinates-v2.json'), pin(CHILD + 'publication-draft-coordinate-correction-v2.json'), pin(CHILD + 'publication-draft-links-v2.json')],
        'source_inventory_counts': {'old_cards': 15, 'fresh_primaries': 17, 'additional_foundations': 3, 'new_cards': 20, 'total_cards': 35},
        'mechanism_inventory_counts': {'old_written': 32, 'new_written': 44, 'total_written': 76, 'new_executors': 0},
        'question_context_counts': context['counts'],
        'scientific_components': 44, 'question_components': 63,
        'operational_runtime_component': 'Root-owned separate result; this spec adds no operational constructor or new port.',
        'root_execution_requirements': ['Explicit --adjudication binding to the frozen root-v2 science packet.', 'Explicit root --apply decision after static and full data-only dry runs.', 'Full Source/native current watch, final continuity/root coverage and documentation activation remain separately required.', 'Default search, frontier pointer, benchmark halo, roadmap, commitment ledger and campaign closure are outside this serializer.'],
    }
    spec_pin = write(PREFIX + 'spec-v1.json', spec)
    validation = {'schema': 'Theory368InactivePublicationPreparationValidation-v1', 'status': 'PASS', 'automatic_promotions': 0, 'authoritative_publication': False, 'new_root_adjudications_created': 0, 'source_imports': 0, 'global_writes': 0, 'counts': {'science': 44, 'questions': 63, 'components': 107, 'schemas': 44, 'links': 26, 'coordinates': 20, 'inherited_contexts': 804, 'new_bindings': 183, 'all_contexts': 987, 'fresh_primary_physical_sources': 17, 'fresh_mechanism_readings': 18, 'source_cards': 35, 'written_contracts': 76, 'recovery_groups': len(works), 'first_work': FIRST_WORK, 'last_work': FIRST_WORK + len(works) - 1}, 'checks': ['All63 exact original questions/completion tests agree with scope and additions.', 'All804 inherited plus183 new contexts and42 full facets are pinned with complete pointers; no parent closes.', 'All15 old source cards and32 old written contracts are exact prefixes of the proposed unions.', 'Seventeen distinct fresh physical primary sources retain18 readings and exact selected passage guards;3 imported foundations are separately labeled.', 'All44 schemas/contracts preserve root-v2 strengthened guards and have no executor/native cast.', 'All44 science components are covered once by12 coherent mathematical recovery groups plus one context/inventory group.', 'Coordinate adoption uses immutable corrected-v2 only; v1 error qualification retained.'], 'spec': spec_pin, 'root_adjudication': pin(ADJ), 'draft_contexts': [context_pin, source_context_pin, source_cards_pin, mechanism_pin], 'runtime_full_atlas_and_grammar_roundtrip_pending': True}
    write(PREFIX + 'preparation-validation-v1.json', validation)
    print(canonical({'status': 'PASS-inactive', **validation['counts']}))


if __name__ == '__main__':
    prepare()
