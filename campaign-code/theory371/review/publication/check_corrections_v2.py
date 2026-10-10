"""Targeted follow-up after two bounded reviewer execution issues.

Keep the original checker and failed receipt intact. Correct only the missing
empty collection assumption, exercise valid selector syntax, and inspect the
explicit new source/characteristic/work/trajectory qualifications. Previously
passing atlas reconstruction and112 address tests are not replayed.
"""
from pathlib import Path
from hashlib import sha256
from collections import Counter
import gzip
import json
import subprocess

ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent
ORIGINAL=OUT/'check_publication_v1.py'
raw=ORIGINAL.read_text()
prefix=raw.split('\nfor name, fn in [',1)[0]
prefix=prefix.replace("n['complete_theory371_new_discovery_questions']", "n.get('complete_theory371_new_discovery_questions',[])")
prefix=prefix.replace("n['accepted_actual_math_facets_from_theory371']", "n.get('accepted_actual_math_facets_from_theory371',[])")
ns={'__file__':str(ORIGINAL),'__name__':'publication_corrected_independent_checks'}
exec(compile(prefix,str(ORIGINAL),'exec'),ns)
read=ns['read'];pin=ns['pin'];verify_pin=ns['verify_pin'];CHECKS=[]


def run(ident, fn):
    try:CHECKS.append(dict(id=ident,status='PASS',facts=fn()))
    except Exception as e:CHECKS.append(dict(id=ident,status='FAIL',error=type(e).__name__+': '+str(e)))
    print(ident,CHECKS[-1]['status'],flush=True)


def selector_boundaries():
    receipts=[]
    for flag,value in [('--receiver-scope','explicit-review-fixture'),('--polarity','missing-witness')]:
        args=['./campaign-code/theory361/run-python.sh','apoly/current_atlas_search.py','query','t371-CM15-joint-exceptional-lattice-index625','--reviewed-only',flag,value]
        p=subprocess.run(args,cwd=ROOT,capture_output=True,text=True,timeout=45)
        assert p.returncode==2 and not p.stdout.strip()
        x=json.loads(p.stderr)
        assert x['status']=='rejected' and x['reason']=='Reviewed-only retrieval has no implicit receiver portfolio binding'
        assert x['automatic_promotions']==0
        receipts.append(dict(command=' '.join(args),result=x))
    return dict(valid_argument_selector_controls=receipts,Source_instances=0,
                qualification='Unlike the initial invalid-polarity literal, these controls reach the actual reviewed-only authority rejection gate.')


def qualification_and_assembly():
    records=read('atlas-deltas/theory371/reviewed-records-v1.json')['records'];byid={r['id']:r for r in records}
    jet=byid['t371-global-cubic-inverse-full-third-jet']
    assert 'chars2/3factorialguard' not in jet['guards']
    char_guard='Taylor proof is real/characteristic zero. Positive-characteristic formal coefficients need a separate recurrence; divided powers are not universally necessary.'
    assert char_guard in jet['guards']
    ast=byid['t371-budgeted-signed-M7-typed-AST-environment']
    current=next(r for r in read('campaign-code/theory371/integral-history/candidates-qualified-v2.json')['records'] if r['id']==ast['id'])
    assert current['receiver_guards'] in ast['guards']
    assert 'campaign-code/theory371/integral-history/budgeted-AST-ingress-qualification-v1.md' in {p['path'] for p in ast['evidence']}
    assert 'real rational subclass' in ' '.join(ast['guards'])
    assert 'arbitrarycomplex-inputencoding' in ' '.join(ast['guards'])
    assert 'parsing/I-O/bitcomplexity' in ' '.join(ast['guards'])
    final=read('campaign-code/theory371/integral-history/finaladvisory-v1.json')
    assert final['current_candidate_packet']['path']=='campaign-code/theory371/integral-history/candidates-qualified-v2.json'
    verify_pin(final['current_candidate_packet'])
    freeze=read('campaign-code/theory371/root/reviewed-mathematics-freeze-v1.json')
    for p in freeze['reviews']:
        verify_pin(p);a=read(p['path']);assert not a.get('blocking_issues',[])
    manifest=read('theory371-work-evidence-manifest-v1.json'); allwork=[]
    for p in manifest['works']:
        verify_pin(p); n=int(Path(p['path']).stem.split('-')[1]); ep='evidence/Theory371-work-'+str(n)+'-v1.json';e=read(ep)
        assert e['all_broad_original_parents_pending'] is True and e['automatic_promotions']==0
        allwork += e['records']
        for ref in e['evidence']:verify_pin(ref)
    assert Counter(allwork)==Counter(byid)
    trajectory=read('campaign-code/theory371/trajectory/manifest-v1.json');verify_pin(trajectory['dataset'])
    refs=json.loads(gzip.decompress((ROOT/trajectory['dataset']['path']).read_bytes()))
    assert {r['record_id'] for r in refs['rows']}==set(byid) and len(refs['rows'])==49
    for r in refs['rows']:
        assert r['evaluation_only'] is True and r['independent_training_episode'] is False and r['native_transition_inferred'] is False
        assert r['evidence']==byid[r['record_id']]['evidence']
    dev=read('campaign-code/theory371/root/continuity-development-qualification-v1.json')
    assert dev['coverage_not_written'] is dev['ledger_unchanged'] is True
    assert dev['ledger_events_before_after']==1091 and dev['mathematical_claim_change'] is False
    scripts=['campaign-code/theory371/root/build_selected_records_v1.py','campaign-code/theory371/root/publish_scoped_math_v1.py','campaign-code/theory371/root/assemble_records_v1.py','campaign-code/theory371/root/finalize_continuity_v1.py']
    return dict(AST_current_guards_and_qualification_pin_preserved=True,third_jet_characteristic_guard_preserved=True,
                work_records_exact_once=len(allwork),trajectory_reference_only_rows=49,
                prepublication_source_correction='Historical integral candidate source was changed to current qualified-v2 before selection; v1 reviewer finding remains frozen.',
                root_continuity_development_failure='Duplicate automatic_promotions keyword failed before any write; corrected one-shot finalization is qualified separately.',
                development_qualification=pin('campaign-code/theory371/root/continuity-development-qualification-v1.json'),
                current_root_script_pins=[pin(p) for p in scripts])


run('full-successor-and-ledger-conservation',ns['continuity_and_successor'])
run('valid-reviewed-only-selector-authority-controls',selector_boundaries)
run('qualified-source-characteristic-work-and-trajectory-publication',qualification_and_assembly)
receipt=dict(schema='Theory371PublicationTargetedFollowup-v2',status='PASS' if all(c['status']=='PASS' for c in CHECKS) else 'FAIL',
             checks=CHECKS,original_failed_receipt=pin(str((OUT/'checks-v1.json').relative_to(ROOT))),
             reviewer_execution_qualifications=[
                 'The initial continuity check treated absent empty attachment arrays as required keys; corrected check accepts absence only when the corresponding exact attachment set is empty.',
                 'The registered validate subprocess reached the reviewer55-second timeout. No checker rejection was observed; root concurrently runs the same official validate/closure checks, whose completed receipts will be pinned before final advisory.',
                 'The initial polarity hostile used a parser-invalid literal; this follow-up reaches the actual authority gate with the registered missing-witness polarity.',
                 'Previously passing112 address/ordering queries and atlas reconstruction are preserved instead of repeated.'],
             checker=pin(str(Path(__file__).relative_to(ROOT))),automatic_promotions=0,Source_instances=0,
             authoritative_mutations=0,mirror_mutations=0)
p=OUT/'targeted-followup-v2.json';p.write_text(json.dumps(receipt,sort_keys=True,indent=2)+'\n')
print(json.dumps(dict(status=receipt['status'],receipt=pin(str(p.relative_to(ROOT)))),sort_keys=True),flush=True)
raise SystemExit(0 if receipt['status']=='PASS' else 1)
