"""Independent bounded metadata audit. Counts are not mathematical promotion.

Run with --root-packet after root has written its six-parent/search packet.
The default incomplete result is explicit and must not be used as closure.
"""
from pathlib import Path
import argparse
import json
import sys
sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'recurrent'))
from common_v1 import ROOT, Resolver, digest, pin, read, write_new, pointer, walk

ASSIGNMENT = 'campaign-code/theory367/scope-design/assignment-view-v1.json'
PACKETS = {
    'geometry': ('campaign-code/theory367/geometry/full-coverage-applications-v2.json', 'parents', 'receiver_facet_applications', 'auxiliary_tests_routes_actions', 'candidates'),
    'clock': ('campaign-code/theory367/clock-object/full-coverage-v1.json', 'parents', 'parent_facet_incidence_results', 'auxiliary_requests', None),
    'higher_history': ('campaign-code/theory367/higher-history/full-receiver-incidence-attempts-v1.json', None, 'records', None, None),
}

def qualify_errors(errors, overlay_path, resolver):
    overlay=read(overlay_path)
    if (overlay.get('schema')!='Theory367ReferenceRefinementOverlay-v1' or
        overlay.get('adjudicated_by')!='root' or type(overlay.get('automatic_promotions')) is not int or
        overlay['automatic_promotions']!=0):
        raise ValueError('explicit root-reviewed reference overlay required')
    keys=set(); qualified=[]; remaining=[]
    for entry in overlay['entries']:
        key=(entry['packet']['path'],entry['json_pointer'],digest(entry['original_reference']))
        if key in keys: raise ValueError('duplicate overlay selector')
        keys.add(key)
        resolver.verify_pin(entry['packet'])
        if pointer(read(entry['packet']['path']),entry['json_pointer']) != entry['original_reference']:
            raise ValueError('overlay original selector no longer matches')
    for error in errors:
        matches=[e for e in overlay['entries'] if e['packet']['path']==error['packet'] and
                 e['json_pointer']==error['address'] and e['original_reference']==error['original_ref']]
        if not matches:
            remaining.append(error);continue
        entry=matches[0]; current=entry['correct_current_reference']
        if 'json_pointer' in current: resolver.resolve(current)
        else: resolver.verify_pin(current)
        if entry['qualification_kind']=='canonical-serialization-correction':
            if entry['root_current_application_required'] is not False or any(entry['original_reference'].get(k)!=current.get(k) for k in ['json_pointer','scope_key','manifest']):
                raise ValueError('serialization correction changed bound operand')
        elif entry['qualification_kind']=='unavailable-earlier-draft-citation':
            if entry['root_current_application_required'] is not True:
                raise ValueError('unverified old draft requires current root pass')
            application=resolver.resolve(entry['root_current_application_ref'])
            if (application.get('parent')!=entry['bound_parent'] or application.get('facet_id')!=entry['bound_facet_id'] or
                not any(application.get(k) for k in ['receiver_specific_application','new_receiver_local_application','receiver_local_application'])):
                raise ValueError('current root pass does not reconstruct exact receiver')
            if not any({'path','sha256'}<=row.keys() and row['path']==current['path'] and row['sha256']==current['sha256'] for _,row in walk(application)):
                raise ValueError('current root receiver pass omits final proof')
            watch=entry['root_current_watch_ref'];resolver.verify_pin(watch);event=read(watch['path'])
            branches=[row for _,row in walk(event) if row.get('current_root_adjudication')=='theory367-commitment-adjudication-v1.json']
            proposal=event.get('frozen_proposal',{})
            if (not branches or type(event.get('native_checker_calls')) is not int or event['native_checker_calls']!=0 or
                event.get('status')!='PASS' or event.get('automatic_promotions')!=0 or
                entry['bound_parent'] not in proposal.get('target_parent_ids',[]) or
                not any(branch.get('question')==proposal.get('query') for branch in branches)):
                raise ValueError('fresh actual CURRENT367 native-zero PASS watch for this bound parent required')
        else: raise ValueError('unrecognized reference qualification kind')
        qualified.append(dict(error=error, root_qualification=entry['entry_id'],
                              old_citation_verified=False, current_reference=current))
    return qualified,remaining

def audit_discovered_facets(discoveries_path, successor_path, resolver):
    """Each root accepted new facet must survive on every named old parent."""
    discoveries=read(discoveries_path)
    if discoveries.get('adjudicated_by')!='root' or discoveries.get('automatic_promotions')!=0:
        raise ValueError('root-adjudicated discovery manifest required')
    facets=discoveries['facets']
    successor=read(successor_path)
    if successor.get('schema')=='Theory367LosslessSuccessorRecipe-v1':
        from successor_recipe_v1 import materialize
        successor=materialize(successor)
    parents={q['commitment_id']:q for q in successor['questions']}
    errors=[];attachments=0
    for facet in facets:
        fid=facet['facet_id']
        if not facet.get('parents') or not facet.get('question'):
            errors.append('new facet has no question/parent binding: '+fid)
        resolver.verify_document(facet)
        for cid in facet.get('parents',[]):
            if cid not in parents:
                errors.append('new facet invents parent: '+cid);continue
            matches=[row for _,row in walk(parents[cid]) if row.get('facet_id')==fid]
            if not matches:
                errors.append('new discovered facet omitted from successor parent: '+cid+'/'+fid);continue
            # Keep the full accepted discovery, not only an ID or local result.
            if not any(row==facet for row in matches):
                errors.append('new discovered facet has no complete accepted successor variant: '+cid+'/'+fid)
            attachments+=1
    return dict(manifest=pin(discoveries_path),successor=pin(successor_path),
                new_discovered_facets=len(facets),parent_attachments=attachments,errors=errors,
                authority='Conservation of accepted root questions only; not proof or promotion')

def audit(root_packet=None, verify_evidence=False, qualification=None, new_discoveries=None, successor=None):
    a = read(ASSIGNMENT)
    resolver = Resolver(a['scopes'])
    expected = {(row['parent'], fid) for fid, facet in a['operative_facets'].items() for row in facet['interpretations']}
    expected_refs = {(row['parent'], fid): row['full_interpretation'] for fid, facet in a['operative_facets'].items() for row in facet['interpretations']}
    packets = dict(PACKETS)
    if root_packet:
        packets['root'] = (root_packet, 'parents', 'receiver_facet_applications', 'auxiliary_requests', 'candidates')
    parents, incidences, auxiliary, candidates = {}, {}, {}, {}
    problems, records, reference_errors, pending_current = [], [], [], []
    for owner, (path, pk, ik, ak, ck) in packets.items():
        d = read(path)
        if d.get('current_watch_pending') is True:
            pending_current.append(owner+': complete current producer watch')
        if type(d.get('automatic_promotions')) is not int or d['automatic_promotions'] != 0:
            problems.append(owner + ': automatic_promotions invariant')
        if verify_evidence:
            errors=[]
            resolver.verify_document(d, errors)
            reference_errors.extend(dict(packet=path, **err) for err in errors)
        for row in d.get(pk, []) if pk else []:
            cid = row.get('parent') or row.get('commitment_id')
            if cid not in a['parents']:
                problems.append(owner + ': invented parent ' + str(cid))
            else:
                parents.setdefault(cid, []).append(owner)
                stated = row.get('original_question', row.get('question'))
                if stated is not None and stated != a['parents'][cid]['question']:
                    problems.append(owner + ': question narrowed ' + cid)
        for row in d[ik]:
            key = (row['parent'], row['facet_id'])
            if key not in expected:
                problems.append(owner + ': invented incidence ' + str(key))
                continue
            incidences.setdefault(key, []).append(owner)
            keys = ['entire_interpretation_ref', 'literal_full_interpretation_reference', 'full_original_interpretation_reference']
            actual = next((row[k] for k in keys if k in row), None)
            if actual != expected_refs[key]:
                problems.append(owner + ': missing/exchanged receiver reference ' + str(key))
            if row.get('parent_closed') is True or row.get('completion_of_broader_parent_claimed') is True:
                problems.append(owner + ': unadjudicated broad parent closure ' + str(key))
            substantive = any(row.get(k) for k in ['receiver_specific_application', 'new_receiver_local_application', 'receiver_local_application'])
            residual = any(row.get(k) for k in ['guard_rejection_or_residual', 'new_remaining_operand_delta', 'exact_missing_producers'])
            if not substantive or not residual:
                problems.append(owner + ': missing substantive application/residual ' + str(key))
        for row in d.get(ak, []) if ak else []:
            ident = row.get('request') or row.get('request_id') or row.get('id')
            auxiliary.setdefault(ident, []).append(owner)
            if row.get('current_measurement_pending') is True:
                pending_current.append(owner+': '+str(ident))
        for row in d.get(ck, []) if ck else []:
            ident = row.get('facet_id') or row.get('id') or row.get('candidate')
            candidates.setdefault(ident, []).append(owner)
        records.append(dict(owner=owner, packet=pin(path), parent_rows=len(d.get(pk, [])) if pk else 0, incidence_rows=len(d[ik])))
    h = read('campaign-code/theory367/higher-history/parent-attempts-v1.json')
    for row in h['records']:
        cid = row['parent']; parents.setdefault(cid, []).append('higher_history')
        if row['question'] != a['parents'][cid]['question']:
            problems.append('higher_history: question narrowed ' + cid)
    extra = read('campaign-code/theory367/higher-history/pending-candidate-auxiliary-attempts-v1.json')
    for row in extra['rows']:
        if row['kind'] == 'candidate': candidates.setdefault(row['id'], []).append('higher_history')
        else: auxiliary.setdefault(row['id'], []).append('higher_history')
    missing = dict(parents=sorted(set(a['parents']) - set(parents)),
                   operative_incidences=[list(k) for k in sorted(expected - set(incidences))],
                   candidate_packets=sorted(set(a['pending_candidates']) - set(candidates)),
                   auxiliary_requests=sorted(set(a['auxiliary_requests']) - set(auxiliary)))
    for values in missing.values():
        if values and root_packet: problems.append('incomplete required coverage: ' + str(values))
    if verify_evidence:
        errors=[]
        resolver.verify_document(a,errors)
        reference_errors.extend(dict(packet=ASSIGNMENT, **err) for err in errors)
    qualified=[]
    if qualification:
        qualified,reference_errors=qualify_errors(reference_errors,qualification,resolver)
    if reference_errors: problems.append('unqualified reference errors: ' + str(len(reference_errors)))
    discovered=None
    if new_discoveries:
        if not successor:raise ValueError('new discovery audit requires complete successor/recipe')
        discovered=audit_discovered_facets(new_discoveries,successor,resolver)
        problems+=discovered['errors']
    return dict(schema='Theory367IndependentContinuityCoverage-v1', automatic_promotions=0,
        authority='advisory record consistency only; receiver-local mathematics/root adjudication remain mandatory',
        assignment=pin(ASSIGNMENT), expected_counts=a['counts'], packets=records,
        observed=dict(parents=len(parents), operative_incidences=len(incidences), candidate_packets=len(set(candidates)&set(a['pending_candidates'])), auxiliary_requests=len(set(auxiliary)&set(a['auxiliary_requests']))),
        missing=missing, errors=problems, root_packet_present=bool(root_packet),
        reference_errors=reference_errors,
        qualified_reference_errors=qualified, root_reviewed_qualification=pin(qualification) if qualification else None,
        new_discovery_conservation=discovered,
        pending_current_records=pending_current,
        qualified_reference_verification_requested=verify_evidence,
        unique_verified_pins=len(resolver.checked_pins), unique_verified_canonical_references=len(resolver.checked_refs),
        status='FAIL' if problems else 'PASS-PENDING-CURRENT' if pending_current else 'PASS' if root_packet and not any(missing.values()) else 'PASS-PENDING-ROOT',
        full_scope_closed=False)

if __name__ == '__main__':
    parser=argparse.ArgumentParser()
    parser.add_argument('--root-packet')
    parser.add_argument('--verify-evidence', action='store_true')
    parser.add_argument('--qualification')
    parser.add_argument('--new-discoveries')
    parser.add_argument('--successor')
    parser.add_argument('--output')
    args=parser.parse_args()
    result=audit(args.root_packet,args.verify_evidence,args.qualification,args.new_discoveries,args.successor)
    if args.output: write_new(ROOT/args.output,result)
    print(json.dumps({k:result[k] for k in ['status','observed','missing','errors','unique_verified_pins','unique_verified_canonical_references']}, sort_keys=True))
    raise SystemExit(1 if result['status']=='FAIL' else 0)
