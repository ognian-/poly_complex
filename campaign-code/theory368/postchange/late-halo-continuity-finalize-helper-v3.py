"""Read-only receipt validation and isolated root-reviewable continuity outputs.

Never imports Source, opens a search owner, appends the ledger, publishes a
scope, or writes outside the existing continuity-draft-finalize-* ownership.
An unexecuted input template is a request for evidence, never a receipt.
"""
from __future__ import annotations
from copy import deepcopy
from hashlib import sha256
from pathlib import Path
import argparse
import gzip
import json
import sys

sys.dont_write_bytecode = True
OWN = Path(__file__).resolve().parent
ROOT = OWN.parents[2]
sys.path.insert(0, str(ROOT / 'campaign-code/theory368/scope-design'))
from common_v1 import digest, pointer, zero_invariant
from successor_recipe_v1 import build_recipe, materialize, conservation_check, OVERRIDES
sys.path.insert(0, str(ROOT / 'apoly'))
from research_commitments import project

ROOT_ADJUDICATION = 'campaign-code/theory368/postchange/root-science-adjudication-v2.json'
ROOT_ADJUDICATION_SHA256 = '07b108e57864ce05eccfb643ec0f916adb27978af70f969c4e689b3c94a16dee'
ADDITIONS = 'campaign-code/theory368/postchange/continuity-draft-successor-additions-v3.json'
FACETS = 'campaign-code/theory368/postchange/continuity-draft-all-new-facets-v3.json'
LEDGER_DESIGN = 'campaign-code/theory368/postchange/continuity-draft-ledger-event-proposals-v3.json'
PORTFOLIO = 'campaign-code/theory368/scope-design/prospective-portfolio-v2.json'
PORTFOLIO_SHA256 = '2c3dac7cebbe319ddfc064aa2e3c0d9683cfd36083744b034686cb04a30cc96d'
SOURCE_READY = 'campaign-code/theory368/scope-design/source-ready-v2.json'
SOURCE_READY_SHA256 = 'cffb9768372eb198d8c525c03be0e936efb77f194ffe413fabbfd6a2ba3e9e09'
RUNTIME_CONFIGURATION = 'theory368-prepublication-search-configuration-v1.json'
RUNTIME_CONFIGURATION_SHA256 = '57ac7ce8499b4df341d846a9855d6ff9c4a67689e015223269127f0b672ea5fd'
RUNTIME_REVIEW = 'campaign-code/theory368/root/runtime-review-v1.json'
RUNTIME_REVIEW_SHA256 = 'd11a4f739be30c8f1730b8edf186c6d6c7c204766fc8da022ad9423044c4b3a5'
VIEW = 'campaign-code/theory368/scope-design/assignment-view-v1.json'
LEDGER = 'discovery-frontier/commitments-v1.jsonl'
DENSE = 'campaign-code/theory368/higher-history/independent-dense-replay-receipt-v1.json'
UNEXECUTED = {'', 'UNEXECUTED', 'TODO', 'TBD', 'MISSING', 'PLACEHOLDER'}
BRANCHES = {'returned-full-portfolio', 'returned-full-current-portfolio',
            'bounded-literal-intent-rejection'}


def require(condition, message):
    if not condition:
        raise ValueError(message)


def contained(path):
    path = Path(path)
    path = (path if path.is_absolute() else ROOT / path).resolve()
    require(path.is_relative_to(ROOT), 'Input outside repository: ' + str(path))
    return path


def read(path):
    p = contained(path)
    raw = p.read_bytes()
    return json.loads(gzip.decompress(raw) if p.suffix == '.gz' else raw)


def pin(path):
    p = contained(path)
    raw = p.read_bytes()
    return dict(path=str(p.relative_to(ROOT)), bytes=len(raw), sha256=sha256(raw).hexdigest())


def verify_pin(ref):
    require(isinstance(ref, dict) and {'path', 'bytes', 'sha256'} <= set(ref),
            'Missing actual content-addressed receipt pin')
    require(pin(ref['path']) == {k: ref[k] for k in ('path', 'bytes', 'sha256')},
            'Changed actual receipt: ' + ref['path'])
    return ref


def pinned(ref):
    verify_pin(ref)
    return read(ref['path'])


def record_ref(container, address, value):
    return dict(manifest=container, json_pointer=address,
                canonical_sha256=digest(value), full_record_preserved=True)


def verify_record(ref):
    require(isinstance(ref, dict) and 'manifest' in ref, 'Missing full manifest record reference')
    value = pointer(pinned(ref['manifest']), ref['json_pointer'])
    require(digest(value) == ref['canonical_sha256'], 'Changed full canonical record')
    return value


def unique(rows):
    seen, out = set(), []
    for row in rows:
        key = digest(row)
        if key not in seen:
            seen.add(key)
            out.append(row)
    return out


def typed_guard_union(original, additional):
    """Retain typed inherited guards, appending only new canonical guard values.

    A nonempty dictionary is one complete typed guard record, never its keys.
    Keep an unchanged dictionary when there are no additions. Otherwise retain
    it as the first atomic list member. Existing lists remain an exact prefix,
    including intentional duplicate entries; additions are deduplicated only.
    """
    require(isinstance(original, (dict, list)) and isinstance(additional, list),
            'Receiver guards must retain their original dictionary/list type')
    if not additional:
        return deepcopy(original)
    out = deepcopy(original) if isinstance(original, list) else [deepcopy(original)]
    seen = {digest(row) for row in out}
    for row in additional:
        key = digest(row)
        if key not in seen:
            seen.add(key)
            out.append(deepcopy(row))
    return out


def text(value, label):
    require(isinstance(value, str) and value.strip().upper() not in UNEXECUTED,
            'Missing actual receiver-local mathematics: ' + label)
    return value


def evidence(rows, label):
    require(isinstance(rows, list) and rows, 'Missing actual evidence: ' + label)
    for row in rows:
        verify_pin(row)


def write(tag, suffix, value, raw=False):
    require(tag and all(c.isalnum() or c in '-_' for c in tag), 'Unsafe output tag')
    name = 'continuity-draft-finalize-' + tag + '-' + suffix
    p = OWN / name
    require(p.parent == OWN and name.startswith('continuity-draft-finalize-'), 'Output scope violation')
    data = value if raw else json.dumps(value, indent=2, sort_keys=True,
                                      ensure_ascii=False, allow_nan=False).encode() + b'\n'
    with p.open('xb') as f:
        f.write(data)
    return pin(p)


def baseline():
    adjudication = read(ROOT_ADJUDICATION)
    for path, expected in [(PORTFOLIO,PORTFOLIO_SHA256),(SOURCE_READY,SOURCE_READY_SHA256),(RUNTIME_CONFIGURATION,RUNTIME_CONFIGURATION_SHA256),(RUNTIME_REVIEW,RUNTIME_REVIEW_SHA256)]:
        require(pin(path)['sha256']==expected, 'Frozen actual Source293 runtime/readiness pin changed: '+path)
    require(pin(ROOT_ADJUDICATION)['sha256'] == ROOT_ADJUDICATION_SHA256,
            'Frozen root scientific adjudication changed')
    require(adjudication.get('adjudicated_by') == 'root' and
            adjudication.get('mathematical_admission_completed') is True and
            adjudication['component_count'] == len(adjudication['components']) == 44,
            'Root44 scientific admission absent')
    zero_invariant(adjudication)
    additions, facets, design, portfolio, view = map(read, [ADDITIONS, FACETS, LEDGER_DESIGN, PORTFOLIO, VIEW])
    require(len(additions['parents']) == 63 and len(facets['facets']) == 42,
            'Original parent or proposed facet count changed')
    require(sum(x['old_operative_incidence_count'] for x in additions['parents']) == 804 and
            sum(x['new_facet_parent_binding_count'] for x in additions['parents']) == 183,
            'Original804/new183 incidence conservation failed')
    raw = (ROOT / LEDGER).read_bytes()
    require(sha256(raw).hexdigest() == design['current_prefix']['sha256'] and
            len(raw) == design['current_prefix']['bytes'] and
            len(raw.splitlines()) == design['current_prefix']['events'] == 835,
            'Ledger prefix changed; root must reconcile additional events explicitly')
    ready, runtime_config, runtime_review = map(read,[SOURCE_READY,RUNTIME_CONFIGURATION,RUNTIME_REVIEW])
    require(ready.get('authorized_by')=='/root' and ready.get('portfolio')==PORTFOLIO and
            all(ready.get(k) is True for k in ('root_ready','blind_ready','source_runner_authorized','immutable_inputs_and_code_reviewed','optimized_runtime_reviewed')),
            'Actual Source293 root readiness missing')
    require(ready.get('runtime_configuration')==pin(RUNTIME_CONFIGURATION) and
            ready.get('runtime_review')==pin(RUNTIME_REVIEW) and
            runtime_review.get('adjudicated_by')=='root' and runtime_review.get('status')=='PASS' and
            runtime_review.get('runtime_configuration')==pin(RUNTIME_CONFIGURATION) and
            runtime_review.get('default_search_changed') is False and
            runtime_review.get('native_rules')==427 and runtime_review.get('native_interfaces')==439,
            'Root-qualified optimized prepublication runtime missing')
    require(runtime_config.get('backend')=='theory368_batch_planned_live_search' and
            runtime_config.get('current_context_publication')=='theory367-publication.json' and
            runtime_config.get('default_search_changed') is False,
            'Source293 runtime must preserve actual old367 data despite its368 module name')
    required_pins=[pin(PORTFOLIO),portfolio['complete_retained_contexts'],portfolio['authoritative_scope'],
        portfolio['immutable_predecessor'],portfolio['opening_gate'],portfolio['blind_packet'],
        portfolio['baseline_configuration'],portfolio['baseline_manual'],portfolio['baseline_original_question_context'],
        *portfolio['code_pins'],pin(RUNTIME_CONFIGURATION),pin(RUNTIME_REVIEW)]
    ready_pins={r['path']:r for r in ready['pins']}
    for r in required_pins:
        require(ready_pins.get(r['path'])==r, 'Readiness omitted actual runtime/code/context pin: '+r['path'])
        verify_pin(r)
    zero_invariant(ready);zero_invariant(runtime_config);zero_invariant(runtime_review)
    return dict(adjudication=adjudication, additions=additions, facets=facets,
                design=design, portfolio=portfolio, view=view, ledger_raw=raw,
                source_ready=ready,runtime_config=runtime_config,runtime_review=runtime_review)


def scientific_bindings(b):
    #42 persistent discovery questions correspond to44 admitted proof components.
    #The signed question has two components; one heat question has two, and the
    #separate contact loop question has one. No independence count is inferred.
    mapping = [[i] for i in range(31)] + [[34, 35], [31], [32, 33],
               [36], [37], [40], [38], [39], [41], [42], [43]]
    require(len(mapping) == 42 and set(i for xs in mapping for i in xs) == set(range(44)),
            'Incomplete scientific binding map')
    root_pin = pin(ROOT_ADJUDICATION)
    out = {}
    for f, indices in zip(b['facets']['facets'], mapping):
        refs = [record_ref(root_pin, '/components/' + str(i), b['adjudication']['components'][i]) for i in indices]
        for r in refs:
            c = verify_record(r)
            require(c.get('adjudicated_by') == 'root' and c.get('authoritative') is True and
                    c.get('metadata', {}).get('authority_class') == 'proved',
                    'Unadmitted scientific component')
        out[f['facet_id']] = refs
    #Exact fixed-order checks protect the few many-to-one and differently named
    #root questions from an accidental source-order migration.
    expected = {
        't368-power-parity-sign-local-system-variance': [34, 35],
        't368-contact-nilmanifold-central-loop-connection-adapter': [31],
        't368-contact-nilmanifold-exact-Gamma-fulltensor-heat-adapter': [32, 33],
        't368-actual-topological-power-boundary-matrix': [36],
        't368-characteristic-two-Milnor-Frobenius-nonnaturality': [37],
        't368-fixed-projective-Witt-coefficient-limit': [40],
        't368-literal-refined-cover-integral-transfer': [38],
        't368-original-sign-derived-coefficient-comparison': [39],
        't368-affine-period-local-Hamiltonian-moment-graph': [41],
        't368-compatible-prefix-no-universal-negative-event-certificate': [42],
        't368-contact-Ricci-exact-spectral-trajectory': [43]}
    for fid, indices in expected.items():
        require([int(r['json_pointer'].rsplit('/', 1)[1]) for r in out[fid]] == indices,
                'Incorrect proof/question binding: ' + fid)
    for f, i in zip(b['facets']['facets'][:31], range(31)):
        slug = f['facet_id'][len('t368-'):].removeprefix('geometry-').removesuffix('-residual').casefold()
        require(slug == b['adjudication']['components'][i]['slug'].casefold(),
                'Component order changed: ' + f['facet_id'])
    return out


def receiver_scientific_inputs(b, fid, cid, scientific):
    if fid in scientific:
        return scientific[fid]
    root_pin = pin(ROOT_ADJUDICATION)
    return [record_ref(root_pin, '/components/' + str(i), c)
            for i, c in enumerate(b['adjudication']['components'])
            if fid in c.get('metadata', {}).get('affected_facet_ids', []) and
            cid in c.get('metadata', {}).get('affected_parent_ids', [])]


def template(b):
    scientific = scientific_bindings(b)
    dense = read(DENSE)
    require(dense.get('status') == 'PASS' and len(dense.get('rows', [])) == 3,
            'Frozen independent dense proof missing')
    dense_component = record_ref(pin(ROOT_ADJUDICATION), '/components/25', b['adjudication']['components'][25])
    old = [r['request_id'] for r in b['portfolio']['requests']]
    fresh = ['facet.' + f['facet_id'] for f in b['facets']['facets']]
    rows = []
    for parent in b['additions']['parents']:
        cid = parent['commitment_id']
        incidences = []
        for r in parent['append_fields']['current_facet_receiver_interpretations']:
            fid = r['facet_id']
            incidences.append(dict(facet_id=fid, original_or_new_full_reference=
                r.get('original_full_interpretation_ref') or r['full_new_facet_ref'],
                actual_receiver_pass_completed=False, receiver_local_math=None,
                expected_scientific_component_refs=receiver_scientific_inputs(b, fid, cid, scientific),
                changed_producer_application=None, guard_analysis=None,
                remaining_operand=None, evidence=[], resolved_local_debt_ids=[],
                full_original_parent_closed=False))
        rows.append(dict(commitment_id=cid, original_question=parent['full_original_question'],
            original_completion_test=parent['completion_test'], full_original_parent=parent['full_original_parent'],
            actual_receiver_pass_completed=False, receiver_local_math=None,
            old_full_Source_feedback=None, fresh_current_metadata_feedback=None,
            selected_full_Source_feedback=None, selected_or_unselected_reason=None,
            changed_producer_feedback=None, remaining_operand=None, evidence=[],
            original_question_and_all_variants_preserved=False, full_original_parent_closed=False,
            atlas_disposition=None, receiver_incidence_feedback=incidences))
    return dict(schema='Theory368ActualContinuityFinalizationInput-v1', automatic_promotions=0,
        execution_status='UNEXECUTED', adjudicated_by=None,
        plan_only=True, actual_execution_claimed=False,
        root_scientific_adjudication=pin(ROOT_ADJUDICATION), source_advisory_additions=pin(ADDITIONS),
        actual_source293_prepublication_bindings=dict(portfolio=pin(PORTFOLIO),ready=pin(SOURCE_READY),runtime_configuration=pin(RUNTIME_CONFIGURATION),runtime_review=pin(RUNTIME_REVIEW),qualified_data_publication='theory367-publication.json'),
        counts=dict(parents=63, original_incidences=804, new_facets=42, new_bindings=183,
                    historical_variants=1508, historical_occurrences=8991, old_Source_requests=293),
        actual_receipts=dict(old_full_Source293=None, publication=None,
            installed_search=None, postpublication_metadata=None, postpublication_selected_full_Source=None),
        installed_backend=None, installed_data_digest=None,
        postpublication_configuration=None, selected_current_source_request_ids=[],
        metadata_query_bindings={rid: [rid] for rid in old + fresh},
        #Aliases permit44 current science queries to service42 persistent
        #questions. Root must retain actual full-context applicability feedback.
        metadata_query_binding_authority='Planned logical slots only; aliases are not executed queries.',
        native_execution_disposition=None, native_execution_receipts=[],
        new_facet_parent_binding_reviews=[dict(facet_id=f['facet_id'],
            approved_question=f['question'], approved_completion_test=f['completion_test'],
            approved_parents=f['parents'], root_review_completed=False,
            question_and_full_remaining_scope_retained=False,
            root_scientific_component_refs=scientific[f['facet_id']]) for f in b['facets']['facets']],
        parent_feedback=rows,
        completed_dense_local_debts=[dict(debt_id='dense84-fixture' + str(r['fixture']),
            fixture=r['fixture'], exact_global_radius=r['exact_global_radius'],
            completed_on_current_input=True, broader_parent_closed=False,
            independent_exact_receipt=pin(DENSE), root_scientific_component_ref=dense_component,
            authority='Already completed literal mathematical input under frozen root admission; no current retrieval/receiver pass is inferred.')
            for r in dense['rows']],
        successor_metadata_overrides={},
        campaign_closed=False, actual_ledger_append_authorized=False,
        missing_actual_execution_is_a_fail_stop=True)


def old_source(ref, b):
    receipt = pinned(ref)
    require(receipt.get('schema') == 'Theory368CompactProspectivePortfolio-v1:ExecutionReceipt' and
            receipt.get('status') == 'PASS' and
            receipt.get('all_frozen_requests_executed_with_complete_branch_capture') is True and
            receipt.get('all_actual_owners_closed') is True and
            receipt.get('actual_backend') == b['runtime_config']['backend'] and
            receipt.get('request_count') == receipt.get('expected_request_count') == 293 and
            receipt.get('pending_request_ids') == [] and receipt.get('uncaptured_branches') == 0 and
            receipt.get('unexpected_error_branches') == [] and
            receipt.get('native_checker_calls') == receipt.get('native_constructor_calls') == 0,
            'Missing complete actual old367 Source293 receipt')
    require(receipt.get('portfolio') == pin(PORTFOLIO), 'Source293 must bind actual v2 portfolio, never silently cast as v1')
    require(receipt.get('runtime_configuration')==pin(RUNTIME_CONFIGURATION) and receipt.get('runtime_review')==pin(RUNTIME_REVIEW),
            'Actual Source293 receipt runtime qualification differs')
    freeze=pinned(receipt.get('freeze'))
    require(freeze.get('portfolio')==pin(PORTFOLIO) and freeze.get('ready')==pin(SOURCE_READY) and
            freeze.get('runtime_configuration')==pin(RUNTIME_CONFIGURATION) and freeze.get('runtime_review')==pin(RUNTIME_REVIEW) and
            freeze.get('scope')==b['portfolio']['authoritative_scope'] and
            freeze.get('complete_contexts')==b['portfolio']['complete_retained_contexts'],
            'Actual execution freeze does not bind qualified v2 portfolio/readiness/runtime')
    actual = {r['request_id']: r for r in receipt['requests']}
    expected = {r['request_id']: r for r in b['portfolio']['requests']}
    require(len(actual) == len(receipt['requests']) and set(actual) == set(expected),
            'Incomplete or duplicate Source293 requests')
    for rid, row in actual.items():
        raw, qr = pinned(row['raw']), pinned(row['query_receipt'])
        require(row['branch'] in BRANCHES and raw.get('status') == qr.get('status') == 'PASS' and
                raw.get('actual_public_source_call') is True and raw.get('source_query_branch_captured') is True and
                raw.get('frozen_proposal') == expected[rid] and
                raw.get('full_context') == expected[rid]['full_context'] and
                row.get('frozen_proposal_sha256') == qr.get('frozen_proposal_sha256') == digest(expected[rid]),
                'Uncaptured or changed actual old Source branch: ' + rid)
        require(qr.get('raw') == row['raw'] and qr.get('request_id') == rid,
                'Old Source raw/query receipt mismatch: ' + rid)
        if row['branch'] == 'bounded-literal-intent-rejection':
            require(raw.get('actual_query') is None and raw.get('error', {}).get('bounded_literal_intent_rejection') is True,
                    'Unqualified old literal-intent rejection')
        else:
            require(isinstance(raw.get('actual_query'), dict), 'Missing old full Source body')
    return actual


def current_queries(ref, role, backend, digest_value=None):
    receipt = pinned(ref)
    require(receipt.get('status') == 'PASS' and receipt.get('failure') is None and
            receipt.get('pending_request_ids', []) == [] and
            receipt.get('unexpected_error_branches', []) == [] and
            receipt.get('uncaptured_branches', 0) == 0,
            'Incomplete actual current ' + role + ' receipt')
    require(receipt.get('actual_backend') == backend,
            'Current watch receipt must bind the installed368 backend: ' + role)
    zero_invariant(receipt)
    rows = {r['request_id']: r for r in receipt.get('requests', [])}
    count = receipt.get('request_count', receipt.get('completed_requests'))
    require(rows and len(rows) == count == len(receipt['requests']),
            'Missing or duplicated actual current watch queries: ' + role)
    if role == 'metadata':
        require(receipt.get('initial_complete_index_digest') ==
                receipt.get('final_complete_index_digest') == digest_value and
                receipt.get('full_Source_calls') == receipt.get('full_Source_instances') == 0,
                'Metadata watch is not bound to the installed index or casts metadata as Source')
    else:
        require(receipt.get('all_actual_owners_closed') is True and
                receipt.get('native_checker_calls') == 0,
                'Current selected Source owner incomplete or mislabeled native execution')
    for rid, row in rows.items():
        raw = pinned(row['raw'])
        require(raw.get('status') == 'PASS', 'Actual current raw query failed: ' + rid)
        if role == 'metadata':
            require(raw.get('standalone_metadata_only') is True and raw.get('full_Source_called') is False and
                    raw.get('native_checker_calls') == raw.get('native_constructor_calls') == 0,
                    'Metadata raw is not actual bounded metadata-only evidence: ' + rid)
        else:
            require(row.get('branch') in BRANCHES and raw.get('source_query_branch_captured') is True,
                    'Uncaptured actual current full Source branch: ' + rid)
            if row['branch'] == 'bounded-literal-intent-rejection':
                require(raw.get('error', {}).get('bounded_literal_intent_rejection') is True,
                        'Unqualified current literal-intent rejection')
            else:
                require(isinstance(raw.get('actual_query'), dict), 'Missing actual current full Source body')
        if row.get('query_receipt'):
            pinned(row['query_receipt'])
    return rows


def validate(input_path):
    b = baseline()
    feedback = read(input_path)
    zero_invariant(feedback)
    require(feedback.get('schema') == 'Theory368ActualContinuityFinalizationInput-v1' and
            feedback.get('execution_status') == 'ACTUAL-ROOT-REVIEW-COMPLETE' and
            feedback.get('adjudicated_by') == 'root' and feedback.get('plan_only') is False and
            feedback.get('actual_execution_claimed') is True,
            'Unexecuted template or incomplete actual root feedback cannot finalize')
    require(feedback.get('root_scientific_adjudication') == pin(ROOT_ADJUDICATION) and
            feedback.get('source_advisory_additions') == pin(ADDITIONS),
            'Actual root adjudication/advisory bindings missing or changed')
    require(feedback.get('actual_source293_prepublication_bindings')==dict(portfolio=pin(PORTFOLIO),ready=pin(SOURCE_READY),runtime_configuration=pin(RUNTIME_CONFIGURATION),runtime_review=pin(RUNTIME_REVIEW),qualified_data_publication='theory367-publication.json'),
            'Actual v2 Source293 prepublication readiness/runtime qualification omitted')
    refs = feedback['actual_receipts']
    require(set(refs) == {'old_full_Source293', 'publication', 'installed_search',
                         'postpublication_metadata', 'postpublication_selected_full_Source'},
            'Missing actual execution receipt slots')
    require(isinstance(feedback.get('successor_metadata_overrides'), dict) and
            set(feedback['successor_metadata_overrides']) <= OVERRIDES,
            'Unsupported successor execution metadata')
    require(not {'opening_event_count', 'opening_prefix', 'clean_campaign_baseline',
                 'baseline', 'closure_evidence'} & set(feedback['successor_metadata_overrides']),
            'Actual final prefix, clean baseline and closure metadata are bound by root after the real append/commit; they cannot be invented in this prepare step')
    #Require every pin before reading old Source293. No partial/unexecuted
    #template incurs a large portfolio walk.
    for ref in refs.values():
        pinned(ref)
    publication, install = pinned(refs['publication']), pinned(refs['installed_search'])
    require(publication.get('status') == 'PASS' and publication.get('adjudicated_by') == 'root' and
            publication.get('actual_append_only_publication_completed') is True and
            publication.get('root_scientific_adjudication') == pin(ROOT_ADJUDICATION) and
            publication.get('published_component_count') == 44,
            'Actual root44 publication binding missing; a draft manifest is insufficient')
    require(install.get('status') == 'PASS' and install.get('actual_installed_search_checks_completed') is True and
            install.get('root_scientific_adjudication') == pin(ROOT_ADJUDICATION) and
            install.get('publication') == refs['publication'] and
            install.get('native_rule_count') == 427 and install.get('native_interface_count') == 439,
            'Actual installed368 search checks/unchanged native427/439 receipt missing')
    backend = text(feedback.get('installed_backend'), 'installed backend')
    require(backend != b['runtime_config']['backend'] and
            install.get('actual_backend') == backend and '368' in backend,
            'Current feedback still addresses old367 backend')
    require(feedback.get('installed_data_digest') == install.get('complete_index_digest'),
            'Current index digest missing/mismatched')
    configuration = pinned(feedback.get('postpublication_configuration'))
    require(configuration.get('backend') == backend and
            install.get('configuration') == feedback['postpublication_configuration'],
            'Actual installed configuration pin mismatch')
    for label, doc in [('publication', publication), ('installed search', install)]:
        evidence(doc.get('evidence'), label)
    old = old_source(refs['old_full_Source293'], b)
    meta = current_queries(refs['postpublication_metadata'], 'metadata', backend,
                           feedback['installed_data_digest'])
    full = current_queries(refs['postpublication_selected_full_Source'], 'Source', backend)
    selected = feedback.get('selected_current_source_request_ids')
    require(isinstance(selected, list) and len(selected) == len(set(selected)) and set(selected) == set(full),
            'Declared selected full Source requests differ from actual captured requests')
    bindings = feedback.get('metadata_query_bindings', {})
    logical = set(old) | {'facet.' + f['facet_id'] for f in b['facets']['facets']}
    require(set(bindings) == logical and all(isinstance(ids, list) and ids and
            len(ids) == len(set(ids)) and set(ids) <= set(meta) for ids in bindings.values()),
            'Incomplete actual old293/fresh42 metadata query bindings')
    require(set(full) <= set(meta), 'Selected full Source lacks corresponding actual current metadata capture')
    rf_ids = set(bindings['facet.t368-contact-Ricci-exact-spectral-trajectory'])
    require(rf_ids & set(full) and any(set(bindings[rid]) & set(full) for rid in old),
            'Selected current full watches must include actual Ricci changed input and an inherited request')
    scientific = scientific_bindings(b)
    reviews = {r['facet_id']: r for r in feedback.get('new_facet_parent_binding_reviews', [])}
    require(len(reviews) == 42 == len(feedback.get('new_facet_parent_binding_reviews', [])),
            'Missing/duplicate root review of42 new questions')
    for f in b['facets']['facets']:
        review = reviews[f['facet_id']]
        require(review.get('root_review_completed') is True and
                review.get('question_and_full_remaining_scope_retained') is True and
                review.get('approved_question') == f['question'] and
                review.get('approved_completion_test') == f['completion_test'] and
                review.get('approved_parents') == f['parents'] and
                review.get('root_scientific_component_refs') == scientific[f['facet_id']],
                'Question/183binding review incomplete or narrowed: ' + f['facet_id'])
    parents = {r['commitment_id']: r for r in feedback.get('parent_feedback', [])}
    require(len(parents) == 63 == len(feedback.get('parent_feedback', [])) and
            set(parents) == {r['commitment_id'] for r in b['additions']['parents']},
            'Missing/duplicate original63 receiver feedback')
    for expected in b['additions']['parents']:
        cid = expected['commitment_id']
        row = parents[cid]
        require(row.get('actual_receiver_pass_completed') is True and
                row.get('original_question_and_all_variants_preserved') is True and
                row.get('full_original_parent_closed') is False and
                row.get('original_question') == expected['full_original_question'] and
                row.get('original_completion_test') == expected['completion_test'] and
                row.get('full_original_parent') == expected['full_original_parent'],
                'Original parent pass missing/narrowed: ' + cid)
        for key in ('receiver_local_math', 'old_full_Source_feedback', 'fresh_current_metadata_feedback',
                    'selected_full_Source_feedback', 'selected_or_unselected_reason',
                    'changed_producer_feedback', 'remaining_operand'):
            text(row.get(key), cid + '.' + key)
        evidence(row.get('evidence'), cid)
        disposition = row.get('atlas_disposition')
        require(isinstance(disposition, dict) and disposition.get('status') in
                {'published', 'candidate', 'bounded-obstruction', 'unchanged'}, 'Missing actual atlas disposition')
        if disposition['status'] == 'unchanged':
            text(disposition.get('reason'), cid + '.unchanged reason')
        actual_rows = {r['facet_id']: r for r in row.get('receiver_incidence_feedback', [])}
        old_rows = expected['append_fields']['current_facet_receiver_interpretations']
        require(len(actual_rows) == len(old_rows) == len(row.get('receiver_incidence_feedback', [])) and
                set(actual_rows) == {r['facet_id'] for r in old_rows},
                '804+183 per-incidence feedback missing/duplicated: ' + cid)
        for old_row in old_rows:
            inc = actual_rows[old_row['facet_id']]
            original_ref = old_row.get('original_full_interpretation_ref') or old_row['full_new_facet_ref']
            require(inc.get('actual_receiver_pass_completed') is True and
                    inc.get('original_or_new_full_reference') == original_ref and
                    inc.get('expected_scientific_component_refs') ==
                        receiver_scientific_inputs(b, old_row['facet_id'], cid, scientific) and
                    inc.get('full_original_parent_closed') is False,
                    'Actual per-incidence receiver pass missing: ' + cid + '/' + old_row['facet_id'])
            for key in ('receiver_local_math', 'changed_producer_application', 'guard_analysis', 'remaining_operand'):
                text(inc.get(key), cid + '/' + old_row['facet_id'] + '.' + key)
            evidence(inc.get('evidence'), cid + '/' + old_row['facet_id'])
            allowed = ['dense84-fixture0', 'dense84-fixture1', 'dense84-fixture2'] if (
                cid == 'work2-original-nonuniform-radius' and old_row['facet_id'] == 't367-dense84-exact-upper-gap-witnesses') else []
            require(isinstance(inc.get('resolved_local_debt_ids'), list) and
                    len(inc['resolved_local_debt_ids']) == len(set(inc['resolved_local_debt_ids'])) and
                    set(inc['resolved_local_debt_ids']) <= set(allowed),
                    'An unadjudicated local debt was marked completed')
    local = feedback.get('completed_dense_local_debts')
    require(isinstance(local, list) and len(local) == 3 and
            {r['debt_id'] for r in local} == {'dense84-fixture0', 'dense84-fixture1', 'dense84-fixture2'},
            'Three actual completed dense local debts missing')
    dense = read(DENSE)
    for row in local:
        fixture = int(row['debt_id'][-1])
        expected = dense['rows'][fixture]
        require(row.get('fixture') == fixture and row.get('exact_global_radius') == expected['exact_global_radius'] and
                row.get('completed_on_current_input') is True and row.get('broader_parent_closed') is False and
                row.get('independent_exact_receipt') == pin(DENSE) and
                row.get('root_scientific_component_ref') == record_ref(pin(ROOT_ADJUDICATION), '/components/25', b['adjudication']['components'][25]),
                'Dense local completion exceeded literal current input or lost exact proof')
    dense_inc = next(r for r in parents['work2-original-nonuniform-radius']['receiver_incidence_feedback']
                     if r['facet_id'] == 't367-dense84-exact-upper-gap-witnesses')
    require(set(dense_inc['resolved_local_debt_ids']) == {r['debt_id'] for r in local},
            'Dense completion omitted from actual current receiver interpretation')
    require(feedback.get('native_execution_disposition') in
            {'no-new-native-constructor', 'selected-existing-native-ports-tested'},
            'Native versus written authority disposition missing')
    if feedback['native_execution_disposition'] == 'selected-existing-native-ports-tested':
        evidence(feedback.get('native_execution_receipts'), 'selected native ports')
    else:
        require(feedback.get('native_execution_receipts') == [],
                'No-new-native disposition cannot disguise test receipts')
    require(feedback.get('campaign_closed') is False and
            feedback.get('actual_ledger_append_authorized') is False,
            'This helper prepares reviewable data; it cannot claim actual closure/ledger append')
    return b, feedback, dict(old=old, metadata=meta, full=full, bindings=bindings, scientific=scientific)


def prepare(input_path, tag):
    b, feedback, actual = validate(input_path)
    fpin, rootpin = pin(input_path), pin(ROOT_ADJUDICATION)
    output = deepcopy(b['additions'])
    output.update(schema='Theory368RootSuccessorAdditions-v1', adjudicated_by='root',
                  root_authority_gate_satisfied=True, root_scientific_adjudication=rootpin,
                  actual_root_receiver_feedback=fpin, actual_publication_complete=True,
                  ledger_append_and_successor_publication_pending=True,
                  full_Source293_and_postpublication_receipts_complete=True,
                  native_adapter_obligations_pending=True)
    output.pop('target_authorized_schema', None)
    output['scope_metadata_overrides'] = deepcopy(feedback['successor_metadata_overrides'])
    output['root_required_finalizations'] = ['Root review and actual append of the prepared ledger events.',
        'Root publication of the complete materialized successor with actual final prefix and clean baseline.',
        'Actual campaign closure/commits and successor opening gate; this helper performs none of them.']
    current_parents = {r['commitment_id']: r for r in feedback['parent_feedback']}
    for f in output['new_discovered_facets']:
        f['root_scientific_adjudications'] = actual['scientific'][f['facet_id']]
        f['root_binding_review'] = fpin
        f['mathematical_authority'] = 'Root-adjudicated scoped written mathematics; source, independent computation, formal shadow and native execution distinct.'
        f['root_review_required'] = False
        f['evidence'] = unique(f['evidence'] + [rootpin, fpin])
        stronger = [g for r in f['root_scientific_adjudications'] for g in verify_record(r)['guards']]
        f['guards'] = unique(f['guards'] + stronger)
        f['actual_current_metadata_watches'] = {p: actual['metadata'][actual['bindings']['parent.' + p][0]]['raw'] for p in f['parents']}
        f['watch_authority'] = 'Actual post-publication metadata and selected full Source retrieval; root receiver-local mathematical feedback separate. No source proximity or automatic promotion.'
        f['full_parent_closed'] = False
    new_facets = {f['facet_id']: f for f in output['new_discovered_facets']}
    for parent in output['parents']:
        cid = parent['commitment_id']
        row, fields = current_parents[cid], parent['append_fields']
        incs = {r['facet_id']: r for r in row['receiver_incidence_feedback']}
        current_pin = actual['metadata'][actual['bindings']['parent.' + cid][0]]['raw']
        for interp in fields['current_facet_receiver_interpretations']:
            inc = incs[interp['facet_id']]
            interp['current_interpretation_notes'] = inc['receiver_local_math']
            interp['current_remaining_operand'] = inc['remaining_operand']
            interp['actual_changed_producer_application'] = inc['changed_producer_application']
            interp['actual_current_guard_analysis'] = inc['guard_analysis']
            interp['actual_current_receiver_evidence'] = inc['evidence']
            interp['actual_current_parent_watch'] = current_pin
            interp['current_root_adjudication'] = rootpin
            interp['actual_root_receiver_feedback'] = fpin
            interp['full_parent_closed'] = False
            interp['resolved_local_debt_ids'] = inc['resolved_local_debt_ids']
            interp['changed_input_scientific_adjudications'] = inc['expected_scientific_component_refs']
            stronger = [g for r in inc['expected_scientific_component_refs']
                        for g in verify_record(r)['guards']]
            interp['current_receiver_guards'] = typed_guard_union(interp['current_receiver_guards'], stronger)
            if interp['facet_id'] in new_facets:
                f = new_facets[interp['facet_id']]
                interp['current_receiver_guards'] = typed_guard_union(interp['current_receiver_guards'], f['guards'])
                interp['root_receiver_application_pending'] = False
                interp['current_authority'] = f['mathematical_authority']
                interp['full_adjudicated_new_facet'] = deepcopy(f)
            interp['source_and_watch_authority'] = 'Actual old367 Source293, installed368 metadata and selected current full Source; receiver mathematics manually adjudicated by root.'
        fields['current_parent_remaining_operand_from_theory368_advisory'].append(row['remaining_operand'])
        fields['actual_theory368_postpublication_watch_refs'] = [current_pin,
            feedback['actual_receipts']['postpublication_metadata'], feedback['actual_receipts']['postpublication_selected_full_Source']]
        fields['actual_theory368_root_receiver_feedback'] = [fpin]
        fields['theory368_final_Source_native_postpublication_pass_pending'] = False
        fields['native_adapter_obligations_remain_pending'] = True
        if cid == 'work2-original-nonuniform-radius':
            fields['completed_local_debts_from_theory368'] = deepcopy(feedback['completed_dense_local_debts'])
    #The proposed ledger is isolated append DATA, never an actual append.
    change = deepcopy(b['design']['proposed_change_event'])
    change.update(reason='Actual root44 scientific admission, append-only publication, installed368 retrieval and later complete receiver feedback; original broad questions remain pending.',
                  evidence=unique(change['evidence'] + [rootpin, fpin] + list(feedback['actual_receipts'].values())),
                  advisory_only=False, root_append_authorized=False,
                  actual_root_adjudication=rootpin, actual_receiver_feedback=fpin)
    change['changes']['inputs'] = unique(change['changes']['inputs'] + [rootpin['path'], fpin['path']] +
        [r['path'] for r in feedback['actual_receipts'].values()])
    attempts = deepcopy(b['design']['proposed_attempt_events'])
    for event in attempts:
        row = current_parents[event['commitment_id']]
        event.update(result=row['receiver_local_math'], evidence=unique(event['evidence'] + row['evidence'] +
            [rootpin, fpin] + list(feedback['actual_receipts'].values())),
            atlas_disposition=deepcopy(row['atlas_disposition']), advisory_only=False,
            actual_root_adjudication=rootpin, actual_receiver_feedback=fpin,
            pending_final_current_watched_producer_pass=False,
            full_Source_native_postpublication_pending=False,
            native_adapter_obligations_pending=True,
            actual_old_full_Source_feedback=row['old_full_Source_feedback'],
            actual_fresh_current_metadata_feedback=row['fresh_current_metadata_feedback'],
            actual_selected_full_Source_feedback=row['selected_full_Source_feedback'],
            actual_changed_producer_feedback=row['changed_producer_feedback'])
        #Preserve the prior draft verbatim as evidence, but the current action
        #uses the actual residual. Finished literal debt is not scheduled again
        #merely because the original historical action named it.
        event['prior_advisory_next_action_preserved'] = event['next_action']
        event['next_action'] = 'Address the complete original question: ' + row['original_question'] + \
            ' Current unfinished receiver scope: ' + row['remaining_operand']
        parent_facets = [f for f in output['new_discovered_facets'] if event['commitment_id'] in f['parents']]
        if parent_facets:
            event['next_action'] += ' Retain every new attached question: ' + ' '.join(f['question'] for f in parent_facets)
        supplementary = [q for f in parent_facets for q in f.get('additional_successor_questions', [])]
        if supplementary:
            event['next_action'] += ' Retain every supplementary question: ' + ' '.join(str(q) for q in supplementary)
        if event['commitment_id'] == 'work2-original-nonuniform-radius':
            event['completed_local_debts'] = deepcopy(feedback['completed_dense_local_debts'])
            event['next_action'] += ' The three literal dense fixtures are completed; reopen their certificates after a changed dependency or concrete failure, while the arbitrary nonuniform family remains pending.'
        event['outcome'] = 'partial'
        event['changes'] = dict(lines=[], inputs=[], commitment_ids=[])
        event['root_append_authorized'] = False
        event['full_parent_closed'] = False
    events = [json.loads(line) for line in b['ledger_raw'].splitlines()]
    future_events = events + [change] + attempts
    state = project(future_events)
    require(len(future_events) == 899 and len(attempts) == 63 and
            all(state[cid]['status'] == 'partial' and state[cid]['attempts'][-1]['sequence'] > state[cid]['revisit_after']
                for cid in current_parents), 'Prepared ledger does not cover complete original63 after changes')
    append_raw = b''.join(json.dumps(e, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode() + b'\n'
                          for e in [change] + attempts)
    require(b['ledger_raw'].endswith(b'\n'), 'Actual ledger prefix boundary missing')
    prospective = b['ledger_raw'] + append_raw
    events_pin = write(tag, 'append-data.jsonl', append_raw, raw=True)
    events_manifest = write(tag, 'ledger-append-plan.json', dict(schema='Theory368RootReviewableLedgerAppend-v1',
        automatic_promotions=0, actual_ledger_append_completed=False, actual_ledger_append_authorized=False,
        prior_prefix=deepcopy(b['design']['current_prefix']), append_data=events_pin,
        prospective_final_prefix=dict(path=LEDGER, bytes=len(prospective), sha256=sha256(prospective).hexdigest(), events=899),
        event_counts=dict(old=835, change=1, partial_attempts=63, final=899), original_parents_closed=0,
        actual_receiver_feedback=fpin, root_scientific_adjudication=rootpin))
    #Do not invent a clean baseline or opening. Root may supply supported
    #metadata overrides; materialization remains a reviewed publication recipe.
    additions_pin = write(tag, 'root-additions.json', output)
    recipe = build_recipe(additions_pin['path'])
    recipe_pin = write(tag, 'successor-recipe.json', recipe)
    conservation = conservation_check(recipe)
    preview = materialize(recipe)
    require(len(preview['questions']) == 63 and len(recipe['new_discovered_facets']) == 42,
            'Finalized successor lost full parent/facet conservation')
    conservation.update(actual_ledger_append_completed=False, actual_successor_publication_completed=False,
        original804_current_incidences_preserved=True, new183_explicit_current_interpretations=True,
        original1508_historical_variants_preserved=True, original8991_occurrences_preserved=True,
        ledger_plan=events_manifest, actual_root_receiver_feedback=fpin)
    conservation_pin = write(tag, 'conservation.json', conservation)
    return write(tag, 'ready-for-root-review.json', dict(schema='Theory368ContinuityPreparedForRootReview-v1',
        status='PASS', automatic_promotions=0, root_scientific_adjudication=rootpin,
        actual_receiver_feedback=fpin, root_additions=additions_pin, successor_recipe=recipe_pin,
        ledger_plan=events_manifest, conservation=conservation_pin,
        counts=dict(parents=63, original_incidences=804, new_facets=42, new_bindings=183,
            historical_variants=1508, original_events=835, prepared_events=899),
        completed_dense_local_debts=3, broad_parent_closures=0, actual_ledger_mutations=0,
        global_publication_mutations=0, Source_imports=0, Source_instances=0,
        campaign_closed=False, successor_opened=False,
        root_final_steps=['Review isolated append data and actual stronger guards.',
            'Append actual ledger only after checking its835-event prefix again.',
            'Publish full lossless scope with actual899-event prefix and actual committed baseline.',
            'Run real closure checker and clean-checkpoint/opening gate.']))


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    group = parser.add_mutually_exclusive_group(required=True)
    group.add_argument('--template', action='store_true')
    group.add_argument('--check', metavar='ACTUAL_INPUT')
    group.add_argument('--prepare', metavar='ACTUAL_INPUT')
    parser.add_argument('--tag', default='v1')
    args = parser.parse_args()
    if args.template:
        result = write(args.tag, 'UNEXECUTED-input.json', template(baseline()))
        print(json.dumps(dict(status='UNEXECUTED',actual_execution_claimed=False,template=result)))
    elif args.check:
        b, feedback, actual = validate(args.check)
        print(json.dumps(dict(status='PASS', actual_Source293_requests=len(actual['old']),
            actual_current_metadata_queries=len(actual['metadata']), actual_current_selected_Source_queries=len(actual['full']),
            original_parents=63, original_incidences=804, new_facets=42, new_bindings=183,
            root_adjudication=pin(ROOT_ADJUDICATION), actual_ledger_mutations=0)))
    else:
        print(json.dumps(dict(status='PREPARED-FOR-ROOT-REVIEW', receipt=prepare(args.prepare,args.tag))))


if __name__ == '__main__':
    try:
        main()
    except (ValueError, KeyError, FileNotFoundError) as exc:
        print('FAIL-STOP: ' + str(exc), file=sys.stderr)
        raise SystemExit(2)
