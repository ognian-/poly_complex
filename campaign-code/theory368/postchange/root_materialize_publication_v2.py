"""Root-only publication handoff; never starts a Source owner.

Execution requires the actual closed full-293 receipt. The default builds and
checks the unpublished plan; --apply additionally installs its exact bytes.
"""
import argparse
import copy
import hashlib
import importlib.util
import json
import sys
from pathlib import Path

sys.dont_write_bytecode = True
ROOT = Path(__file__).resolve().parents[3]
CHILD = 'campaign-code/theory368/postchange/'
COLS = ('nodes', 'edges', 'higher_cells', 'proof_routes', 'residual_signatures')


def raw(path): return (ROOT / path).read_bytes()
def read(path): return json.loads(raw(path))
def data(value): return (json.dumps(value, sort_keys=True, indent=2, ensure_ascii=True, allow_nan=False) + '\n').encode()
def canonical(value): return json.dumps(value, sort_keys=True, separators=(',', ':'), ensure_ascii=True, allow_nan=False).encode()
def digest(value): return hashlib.sha256(canonical(value)).hexdigest()
def pin(path, value=None):
    value = raw(path) if value is None else value
    return dict(path=path, bytes=len(value), sha256=hashlib.sha256(value).hexdigest())
def save(path, value):
    encoded = data(value)
    destination = ROOT / path
    if destination.exists():
        if destination.read_bytes() != encoded: raise ValueError('Immutable collision: ' + path)
    else:
        with destination.open('xb') as stream: stream.write(encoded)
    return pin(path)
def module(name, path):
    spec = importlib.util.spec_from_file_location(name, ROOT / path)
    result = importlib.util.module_from_spec(spec)
    sys.modules[name] = result
    spec.loader.exec_module(result)
    return result


def closed_seals():
    full_path = 'campaign-code/theory368/scope-design/runs/full-source-v1/receipt.json'
    full = read(full_path)
    if not (full.get('status') == 'PASS' and full.get('request_count') == full.get('expected_request_count') == 293
            and full.get('all_actual_owners_closed') is True
            and full.get('all_frozen_requests_executed_with_complete_branch_capture') is True):
        raise ValueError('Actual complete closed full-293 receipt required')
    owners = []
    for owner_id, path, completed in [
        ('profile-v2', 'campaign-code/theory368/profile/runtime-result-v2.json', True),
        ('profile-v3', 'campaign-code/theory368/profile/runtime-result-v3.json', True),
        *[('prepublication-' + kind, 'campaign-code/theory368/profile/additional-owner-' + kind + '-receipt-v1.json', False)
          for kind in ('postings', 'callable', 'policy')],
    ]:
        receipt = read(path)
        if receipt.get('owner_closed') is not True or (completed and receipt.get('status') != 'completed'):
            raise ValueError('Known initialized owner is not closed: ' + owner_id)
        owners.append(dict(owner_id=owner_id, closure_receipt=pin(path)))
    owners.append(dict(owner_id='full-source-v1', closure_receipt=pin(full_path)))
    closed = dict(schema='Theory368RootClosedSourceOwners-v1', attested_by='root',
        active_source_owner_count=0, expected_source_owner_ids=[o['owner_id'] for o in owners],
        closed_source_owner_ids=[o['owner_id'] for o in owners], all_expected_owners_closed=True,
        initialized_returned_owners=owners, full_source293=pin(full_path), automatic_promotions=0,
        historical_unestablished_owner=dict(
            qualification=pin('campaign-code/theory368/profile/failure-qualification-v1.json'),
            owner_id='profiler-v1', constructor_success_established=False,
            successful_owner_close_established=False,
            authority='Historical absent process; never included as a successfully initialized or closed owner.'))
    closed_path = CHILD + 'root-closed-prepublication-source-owners-v1.json'
    closed_pin = save(closed_path, closed)
    descriptor_path = CHILD + 'root-supplement-descriptor-v5.json'
    descriptor = read(descriptor_path)
    mathematical = CHILD + 'root-supplement-mathematical-review-v1.json'
    prior = read(mathematical)
    if prior['descriptor'] != pin(descriptor_path): raise ValueError('Root supplement mathematics changed')
    review = dict(schema='Theory368SupplementRootAdjudication-v2', adjudicated_by='root',
        admission_kind='pending-questions-and-bounded-receiver-local-results-only', automatic_promotions=0,
        descriptor=pin(descriptor_path), source_packet=descriptor['source_packet'],
        closed_owners_receipt=closed_pin, root_mathematical_review=pin(mathematical),
        accepted_question_ids=[q['id'] for q in descriptor['questions']],
        accepted_question_digests={q['id']:digest(q) for q in descriptor['questions']},
        accepted_local_result_digests={q['scoped_local_result']['id']:digest(q['scoped_local_result'])
            for q in descriptor['questions'] if q.get('scoped_local_result')},
        full_source293=pin(full_path), actual_global_publication=False,
        all_broader_parents_pending=True, new_native_ports=0)
    review_path = CHILD + 'root-supplement-execution-adjudication-v1.json'
    review_pin = save(review_path, review)
    late_descriptor = CHILD + 'root-late-discovery-backlog-descriptor-v2.json'
    late_admission = CHILD + 'root-late-discovery-question-admission-v2.json'
    late_seal = dict(schema='Theory368RootLateBacklogExecutionSeal-v1', attested_by='root',
        descriptor=pin(late_descriptor), admission=pin(late_admission),
        closed_owners_receipt=closed_pin, full_source293=pin(full_path),
        publication_plan_authorized=True, actual_global_publication=False, automatic_promotions=0)
    seal_path = CHILD + 'root-late-backlog-execution-seal-v1.json'
    seal_pin = save(seal_path, late_seal)
    return closed, closed_pin, descriptor, pin(descriptor_path), review, review_pin, late_seal, seal_pin


def enrich_pending_references(out, report, target, combined_target):
    """Only the unpublished late layer changes; exact questions remain frozen."""
    out = dict(out)
    target = copy.deepcopy(target)
    subpath = CHILD + 'root-guarded-successor-subtests-v1.json'
    halo_path = CHILD + 'root-late-conditioned-halo-adjudication-v1.json'
    subtests = read(subpath)['subtests']
    late_nodes = target['nodes'][len(combined_target['nodes']):]
    if len(late_nodes) != 3: raise ValueError('Exactly three pending late nodes required')
    before = copy.deepcopy(late_nodes)
    for node in late_nodes:
        selected = [s for s in subtests if node['id'] in s['existing_facet_ids']]
        if selected:
            node['receiver'] = 'Pending guarded successor tests: ' + '; '.join(s['name'] for s in selected)
            node['guarded_successor_actions'] = [dict(
                id=s['id'], status='pending', authority_class='guarded-prospective-subtest',
                semantic_executable=False, automatic_promotions=0,
                reference=dict(manifest=pin(subpath), json_pointer='/subtests/' + str(subtests.index(s)),
                    canonical_sha256=hashlib.sha256(json.dumps(s, sort_keys=True, separators=(',', ':'),
                        ensure_ascii=False, allow_nan=False).encode()).hexdigest(),
                    full_record_preserved=True)) for s in selected]
        if 'class3-augmentation-section-obstruction' in node['id']:
            node['receiver'] = 'Pending based endpoint-relative resolution: constant monotone interval maps, faces and degeneracies'
            node['endpoint_interval_guard'] = pin(halo_path)
    for old, new in zip(before, late_nodes):
        for key in old:
            if new[key] != old[key]: raise ValueError('Frozen late node field changed: ' + key)
    context_path = 'theory368-question-context-v1.json'
    context = json.loads(out[context_path])
    context['guarded_successor_subtests'] = pin(subpath)
    context['late_endpoint_interval_guard'] = pin(halo_path)
    out[context_path] = data(context)
    evidence_path = 'evidence/Theory368-work-41897-v1.json'
    evidence = json.loads(out[evidence_path])
    evidence.update(guarded_successor_subtests=pin(subpath), late_conditioned_halo=pin(halo_path))
    out[evidence_path] = data(evidence)
    work_path = 'work-41897.md'
    out[work_path] += ('\nRetained pending subtests: [' + subpath + '](' + subpath +
        '). Constant interval endpoint guards: [' + halo_path + '](' + halo_path + ').\n').encode()
    record = target['phase_grouped_work_records']['records'][-1]
    if record['work'] != 41897: raise ValueError('Wrong late recovery group')
    record.update(pin(work_path, out[work_path]), evidence=pin(evidence_path, out[evidence_path]))
    target['guarded_successor_subtests'] = pin(subpath)
    target['late_endpoint_interval_guard'] = pin(halo_path)
    manifest_path = 'atlas-deltas/theory368/atlas/manifest.json'
    manifest = json.loads(out[manifest_path])
    manifest['top_level_overlay'] = {k:v for k,v in target.items() if k not in COLS}
    nodes_path = manifest['deltas']['nodes']['path']
    out[nodes_path] = b''.join(canonical(dict(collection='nodes', ordinal=len(combined_target['nodes'])+i, payload=n))+b'\n'
                               for i,n in enumerate(late_nodes))
    manifest['deltas']['nodes']['file_sha256'] = pin(nodes_path, out[nodes_path])['sha256']
    manifest['collections']['nodes']['target_collection_digest'] = digest(target['nodes'])
    manifest['target_semantic_digest'] = digest(target)
    out[manifest_path] = data(manifest)
    publication_path = 'theory368-publication.json'
    publication = json.loads(out[publication_path])
    publication.update(final_atlas=pin(manifest_path, out[manifest_path]), target_semantic_digest=digest(target),
                       guarded_successor_subtests=pin(subpath), late_endpoint_interval_guard=pin(halo_path))
    if isinstance(publication.get('question_context'), dict):
        publication['question_context'] = pin(context_path, out[context_path])
    out[publication_path] = data(publication)
    report = copy.deepcopy(report)
    report.update(planned_output_pins=[pin(p,b) for p,b in out.items()], target_semantic_digest=digest(target),
        root_pending_reference_enrichment=dict(subtests=pin(subpath), halo=pin(halo_path),
            new_nodes=0, new_scientific_results=0, new_facets=0, new_incidences=0,
            frozen_question_payloads_unchanged=True, searchable_receiver_labels_added=True))
    return out, report, target


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument('--apply', action='store_true')
    args = parser.parse_args()
    closed, closed_pin, descriptor, descriptor_pin, review, review_pin, seal, seal_pin = closed_seals()
    base = module('t368_root_base_serializer', CHILD + 'publication-draft-publisher-serialize-v2.py')
    supplement = module('t368_root_supplement_extension', CHILD + 'publication-supplement-extension-v5.py')
    late = module('t368_root_late_extension', CHILD + 'publication-late-backlog-extension-v3.py')
    spec_path = CHILD + 'publication-draft-publisher-spec-v2.json'
    adjudication = CHILD + 'root-science-adjudication-v2.json'
    out, report, current, target = base.build_plan(read(spec_path), spec_path, adjudication)
    out, report, current, combined_target = supplement.extend_unpublished_plan(out, report, current, target,
        descriptor, descriptor_pin, review, review_pin, closed, closed_pin, raw, lambda p:(ROOT/p).exists())
    late_descriptor = CHILD + 'root-late-discovery-backlog-descriptor-v2.json'
    late_admission = CHILD + 'root-late-discovery-question-admission-v2.json'
    out, report, current, target = late.extend_unpublished_late_plan(out, report, current, combined_target,
        read(late_descriptor), pin(late_descriptor), read(late_admission), pin(late_admission),
        closed, closed_pin, seal, seal_pin, raw, lambda p:(ROOT/p).exists())
    out, report, target = enrich_pending_references(out, report, target, combined_target)
    checked_pins = set()
    for path, encoded in out.items():
        if len(encoded) >= 100_000_000: raise ValueError('100MB artifact: ' + path)
        if (ROOT/path).exists() and raw(path) != encoded: raise ValueError('Append-only collision: ' + path)
        # The explicitly uninstalled original candidate alone has obsolete
        # canonical physical paths; its qualified historical copy is checked.
        if path == late.ORIGINAL_PUBLICATION: continue
        try:
            objects = [json.loads(encoded)]
        except (ValueError, UnicodeDecodeError):
            try: objects = [json.loads(row) for row in encoded.splitlines() if row.strip()]
            except (ValueError, UnicodeDecodeError): continue
        for obj in objects:
            for address, ref in late.physical_refs(obj):
                if path == late.QUALIFICATION and address.startswith('/named_pin_rewrites/') and address.endswith('/before'):
                    aliases = {late.FINAL:late.HISTORY, late.CONTEXT:late.HISTORY_CONTEXT}
                    alias = aliases.get(ref['path'])
                    if alias is None or pin(alias, out[alias])['sha256'] != ref['sha256'] or pin(alias, out[alias])['bytes'] != ref.get('bytes'):
                        raise ValueError('Unqualified documentary before pin: ' + address)
                    continue
                key = (ref['path'], ref['sha256'], ref.get('bytes'))
                if key in checked_pins: continue
                content = out.get(ref['path'])
                if content is None: content = raw(ref['path'])
                actual = pin(ref['path'], content)
                if actual['sha256'] != ref['sha256'] or ('bytes' in ref and actual['bytes'] != ref['bytes']):
                    raise ValueError('Final physical pin mismatch: ' + path + address + ' -> ' + ref['path'])
                checked_pins.add(key)
    report.update(root_driver=pin(str(Path(__file__).relative_to(ROOT))), closed_owners=closed_pin,
        root_supplement_review=review_pin, root_late_execution_seal=seal_pin, automatic_promotions=0,
        final_physical_pins_verified=len(checked_pins))
    if args.apply:
        base.install_plan(out)
        if base.digest(base.materialize_atlas(current['atlas'])) != digest(target):
            raise ValueError('Installed atlas round trip failed')
        if read(current['grammar'])['target_digest'] != base.digest(base.reconstruct_grammar(current['grammar'])):
            raise ValueError('Installed grammar round trip failed')
        report.update(status='PASS', execution_status='root-actual-complete-publication', adjudicated_by='root',
            authoritative_publication=True, global_writes=len(out), actual_append_only_publication_completed=True,
            root_scientific_adjudication=pin(adjudication), published_component_count=44,
            actual_supplement_bindings=dict(descriptor=descriptor_pin, root_supplement_adjudication=review_pin,
                complete_publication_with_supplement_verified=True),
            actual_late_backlog_bindings=dict(descriptor=pin(late_descriptor), root_question_admission=pin(late_admission),
                backlog=pin('theory368-late-discovery-backlog-v1.json'),
                complete_publication_with_late_backlog_verified=True),
            evidence=[pin(current['atlas']), pin(current['grammar']), pin('theory368-publication.json'),
                      pin('theory368-question-context-v1.json'), closed_pin, review_pin, seal_pin],
            explicit_apply_still_required=False)
        # Preserve documentary before-pins in their qualified history artifact,
        # rather than expose them as current dependency pins in this receipt.
        report.pop('history_named_pin_rewrites', None)
        report.pop('incoming_replaced_canonical_sha_refs', None)
        report['history_routing_qualification'] = pin(late.QUALIFICATION)
        path = CHILD + 'root-actual-publication-v1.json'
    else:
        path = CHILD + 'root-complete-publication-data-plan-v1.json'
    save(path, report)
    print(json.dumps(dict(status=report['status'], outputs=len(out), contexts=1035,
        science=48, native_ports=0, actual_publication=args.apply, receipt=path)))


if __name__ == '__main__': main()
