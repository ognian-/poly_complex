#!/usr/bin/env python3
"""Independent bounded review. Writes only review-publication receipts; temp fixtures.
Re-run with --tag post424 after the final legacy append and before alias install.
No source/research novelty credit; no authority or current route mutation.
"""
from pathlib import Path
from tempfile import TemporaryDirectory
from hashlib import sha256
from copy import deepcopy
from unittest.mock import patch
import argparse, importlib, json, subprocess, sys
ROOT=Path(__file__).resolve().parents[3]
HERE=Path(__file__).resolve().parent
ENGINEERING=ROOT/'campaign-code/theory424/ledger-engineering'
sys.path.insert(0,str(ENGINEERING))
import segmented_ledger_v1 as L
import research_commitments_segmented_v1 as C

def pin(path):
    raw=(ROOT/path).read_bytes()
    return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest())
def need(ok,message):
    if not ok: raise AssertionError(message)
def fail(fn):
    try: fn()
    except (ValueError,KeyError,OSError,TypeError): return True
    return False
def raw(rows): return b''.join((json.dumps(row,sort_keys=True)+'\n').encode() for row in rows)
def children(value):
    if isinstance(value,dict):
        yield value
        for v in value.values(): yield from children(v)
    elif isinstance(value,list):
        for v in value: yield from children(v)

def fixture():
    proof=dict(path='proof.txt',bytes=8,sha256=sha256(b'evidence').hexdigest())
    reg=dict(schema='ResearchCommitmentEvent-v1',event='register',sequence=1,automatic_promotions=0,
        commitment_id='one',question='Whole parent question',completion_test='Original test',next_action='Try',
        lines=['line'],origin=[proof],status='pending',dependencies=[],watch_lines=['line'],watch_inputs=['producer'])
    attempt=dict(schema='ResearchCommitmentEvent-v1',event='attempt',sequence=2,automatic_promotions=0,
        commitment_id='one',scope_id='active',outcome='partial',question_addressed=reg['question'],result='Partial result',
        evidence=[proof],next_action='Continue',atlas_disposition=dict(status='unchanged',reason='No promotion'),
        revisit_triggers=['producer'],changes=dict(lines=[],inputs=[],commitment_ids=[]))
    return [reg,attempt],proof

def test_transport_and_parity():
    result=[]
    canonical,cache,_=C.load_canonical()
    def record(name,ok): need(ok,name);result.append(dict(control=name,status='PASS'))
    with TemporaryDirectory(prefix='theory424-independent-review-') as td:
        root=Path(td);(root/'.git').mkdir();(root/'discovery-frontier').mkdir()
        rows,proof=fixture();legacy=raw(rows[:1]);(root/L.LEGACY).write_bytes(legacy)
        (root/'proof.txt').write_bytes(b'evidence')
        rollover=L.prepare_rollover(root)
        order=[];real_write=L.atomic_write
        def watched_write(r,p,b,*,immutable):
            order.append((p,immutable))
            if p==L.ALIAS:
                snapshot=L.LedgerSnapshot(r,rollover.manifest_ref);snapshot.finish()
            return real_write(r,p,b,immutable=immutable)
        with L.root_lock(root) as lock:
            with patch.object(L,'atomic_write',side_effect=watched_write): L.install(rollover,lock)
        record('rollover-alias-last-after-installed-byte-validation',order[-1]==(L.ALIAS,False) and all(v for p,v in order[:-1]))
        snap=L.LedgerSnapshot(root)
        plan=L.prepare_append(snap,raw(rows[1:]))
        previous=(root/L.ALIAS).read_bytes()
        def stop_before_alias(r,p,b,*,immutable):
            if p==L.ALIAS: raise OSError('Independent interruption')
            return real_write(r,p,b,immutable=immutable)
        with L.root_lock(root) as lock:
            with patch.object(L,'atomic_write',side_effect=stop_before_alias):
                record('interrupted-install-rejects',fail(lambda:L.install(plan,lock)))
            record('interrupted-install-old-alias-preserved',(root/L.ALIAS).read_bytes()==previous)
            record('retry-installs-identical-orphans',L.install(plan,lock)['status']=='INSTALLED')
            record('idempotent-retry',L.install(plan,lock)['status']=='ALREADY-INSTALLED')
        record('expired-lock-rejected',fail(lambda:L.install(plan,lock)))
        snapshot=L.LedgerSnapshot(root)
        record('physical-legacy-bytes-unchanged',(root/L.LEGACY).read_bytes()==legacy)
        record('literal-stream-concatenation',b''.join(snapshot.iter_records())==raw(rows))
        record('decoded-events-and-canonical-projection',list(snapshot.iter_events())==rows and canonical.project(rows)==canonical.project(list(snapshot.iter_events())))
        for prefix_count in (1,2):
            expected=raw(rows[:prefix_count]);ref=snapshot.prefix(prefix_count)
            record('exact-prefix-'+str(prefix_count),ref['bytes']==len(expected) and ref['sha256']==sha256(expected).hexdigest())
        snapshot.verify_prefix(dict(bytes=len(legacy),sha256=sha256(legacy).hexdigest()),1)
        record('untyped-prefix-crossing-legacy-rejected',fail(lambda:snapshot.verify_prefix({k:snapshot.prefix()[k] for k in ('bytes','sha256')},2)))
        for payload in (b'{"sequence":3,"sequence":3,"automatic_promotions":0}\n',b'{"sequence":3,"automatic_promotions":0,"x":NaN}\n',b'{"sequence":true,"automatic_promotions":0}\n',b'{"sequence":3,"automatic_promotions":true}\n',b'{"sequence":3,"automatic_promotions":0}',b'\n'):
            record('malformed-append-'+sha256(payload).hexdigest()[:8],fail(lambda:L.prepare_append(snapshot,payload)))
        for p in ('../escape','/tmp/escape','x/../y','x//y'):
            record('path-rejection-'+p,fail(lambda:L.contained(root,p)))
        with patch.object(L,'CAP',len(legacy)):
            record('strict-100MB-boundary-via-scaled-fixture',fail(lambda:L.segment_row(root,L.LEGACY)))
        proposed=L.prepare_append(snapshot,raw([dict(sequence=3,automatic_promotions=0)]))
        changed=deepcopy(proposed.snapshot.manifest);changed['segments'][-1]['sha256']='0'*64
        changedraw=L.encode(changed);changedref=L.pin_bytes(proposed.manifest_ref['path'],changedraw)
        record('segment-digest-mismatch',fail(lambda:L.LedgerSnapshot(root,changedref,overlay={**proposed.outputs,changedref['path']:changedraw})))
        def scope(n,prefix):return dict(schema='ResearchCommitmentScope-v1',scope_id='active',automatic_promotions=0,opening_event_count=n,
            opening_prefix=prefix,carried_commitment_ids=['one'],must_attempt_commitment_ids=['one'],execution_batches=[dict(commitment_ids=['one'])],primary_deliverable='searchable typed atlas')
        controls=[('valid',None,None,None,()),
            ('wrong-scope',lambda s:s.update(scope_id='wrong'),None,None,()),
            ('missing-evidence-lane',lambda s:s['closure_evidence'].pop('atlas_publication'),None,None,()),
            ('missing-closure-evidence',lambda s:s.pop('closure_evidence'),None,None,()),
            ('empty-evidence-lane',lambda s:s['closure_evidence'].update(source_mechanisms=[]),None,None,()),
            ('changed-lane-digest',lambda s:s['closure_evidence']['prospective_search'][0].update(sha256='0'*64),None,None,()),
            ('two-successors',lambda s:s['closure_evidence']['successor_scope'].append(s['closure_evidence']['successor_scope'][0]),None,None,()),
            ('bad-successor-digest',lambda s:s['closure_evidence']['successor_scope'][0].update(sha256='0'*64),None,None,()),
            ('successor-older-count',None,lambda s:s.update(opening_event_count=1,opening_prefix=snapshot.prefix(1)),None,()),
            ('successor-prefix-tamper',None,lambda s:s['opening_prefix'].update(sha256='0'*64),None,()),
            ('successor-missing-parent',None,lambda s:s.update(carried_commitment_ids=[]),None,()),
            ('missing-required',lambda s:s.update(must_attempt_commitment_ids=[]),None,None,()),
            ('missing-batch',lambda s:s.update(execution_batches=[]),None,None,()),
            ('changed-line',None,None,None,('unrecorded',)),
            ('bad-registration-proof',None,None,lambda e:e[0]['origin'][0].update(sha256='0'*64),()),
            ('bad-attempt-proof',None,None,lambda e:e[1]['evidence'][0].update(sha256='0'*64),()),
            ('narrower-question',None,None,lambda e:e[1].update(question_addressed='Local child'),()),
            ('nonroot-closure',None,None,lambda e:e[1].update(outcome='closed',adjudicated_by='agent',completion_test_addressed='Original test',residual_commitment_ids=[]),()),
            ('changed-completion',None,None,lambda e:e[1].update(outcome='closed',adjudicated_by='root',completion_test_addressed='Weaker',residual_commitment_ids=[]),()),
            ('missing-residual-handoff',None,None,lambda e:e[1].update(outcome='closed',adjudicated_by='root',completion_test_addressed='Original test'),())]
        for name,change,successor_change,event_change,changed_lines in controls:
            s=scope(1,dict(bytes=len(legacy),sha256=sha256(legacy).hexdigest()))
            successor=scope(2,snapshot.prefix());events=deepcopy(rows)
            if successor_change:successor_change(successor)
            if event_change:event_change(events)
            successor_raw=L.encode(successor);(root/'successor.json').write_bytes(successor_raw)
            s['closure_evidence']={lane:[deepcopy(proof)] for lane in ('prospective_search','source_mechanisms','atlas_publication')}
            s['closure_evidence']['successor_scope']=[L.pin_bytes('successor.json',successor_raw)]
            if change:change(s)
            with TemporaryDirectory(prefix='theory424-canonical-') as oldtd:
                old=Path(oldtd);(old/'discovery-frontier').mkdir();(old/L.LEGACY).write_bytes(raw(events))
                (old/'proof.txt').write_bytes(b'evidence');(old/'successor.json').write_bytes(successor_raw)
                def outcome(fn):
                    try:return dict(status='PASS',result=fn())
                    except (ValueError,KeyError,OSError,TypeError) as e:return dict(status='REJECT',type=type(e).__name__)
                a=outcome(lambda:canonical.closure_check(events,s,old,changed_lines));b=outcome(lambda:C.closure(canonical,snapshot,events,s,changed_lines))
                record('canonical-root-parity-'+name,a==b and a['status']==('PASS' if name=='valid' else 'REJECT'))
        record('cache-and-source-explicit-pins',sha256((ROOT/C.CACHE_PATH).read_bytes()).hexdigest()==C.CACHE_SHA256 and sha256(cache.CHECKER.read_bytes()).hexdigest()==cache.EXPECTED_CHECKER_SHA256)
        (root/L.ALIAS).write_bytes((root/L.ALIAS).read_bytes())
        record('alias-rewrite-before-finish-rejected',fail(snapshot.finish))
    return result

def actual_audit():
    sealed=json.loads((ENGINEERING/'seal-v1.json').read_text())
    need(all(pin(ref['path'])==ref for ref in sealed['files']),'Engineering seal mismatch')
    plan=L.prepare_rollover(ROOT);snapshot=plan.snapshot
    canonical,_,_=C.load_canonical()
    old=canonical.read_events(ROOT/L.LEGACY);new=list(snapshot.iter_events())
    need(old==new,'Actual event parser mismatch')
    before=canonical.project(old);after=canonical.project(new);need(before==after,'Actual projection mismatch')
    names=subprocess.check_output(['rg','-l','--glob','*.json','--glob','!campaign-code/theory424/review-publication/**','commitments-v1\\.jsonl|"opening_prefix"','.'],cwd=ROOT,text=True).splitlines()
    refs={};scopes=[]
    for name in names:
        p=ROOT/name
        value=json.loads(p.read_bytes())
        for d in children(value):
            if d.get('path')==L.LEGACY and type(d.get('bytes')) is int and isinstance(d.get('sha256'),str):refs.setdefault((d['bytes'],d['sha256']),set()).add(name)
            if d.get('schema')=='ResearchCommitmentScope-v1' and set(d.get('opening_prefix',{}))=={'bytes','sha256'}:
                r=d['opening_prefix'];refs.setdefault((r['bytes'],r['sha256']),set()).add(name);scopes.append((name,d['opening_event_count'],r))
    sizes=sorted(set(n for n,h in refs));need(all(0<n<=snapshot.manifest['logical']['bytes'] for n in sizes),'Declared prefix beyond actual legacy')
    digest=sha256();position=0;lookup={};i=0
    for count,line in enumerate(snapshot.iter_records(),1):
        start=0
        while i<len(sizes) and sizes[i]<=position+len(line):
            end=sizes[i]-position;digest.update(line[start:end]);start=end
            lookup[sizes[i]]=(digest.hexdigest(),count if end==len(line) else count-1,end==len(line));i+=1
        digest.update(line[start:]);position+=len(line)
    mismatches=[]
    for (n,h),sources in sorted(refs.items()):
        if lookup[n][0]!=h:mismatches.append(dict(bytes=n,sha256=h,documents=sorted(sources)))
    for name,n,ref in scopes:need(lookup[ref['bytes']]==(ref['sha256'],n,True),'Scope prefix mismatch '+name)
    previous=json.loads((ENGINEERING/'actual-migration-validation-v1.json').read_text())
    accepted={(r['bytes'],r['sha256']) for r in previous['preexisting_nonresolving_physical_declarations']}
    need({(r['bytes'],r['sha256']) for r in mismatches}<=accepted,'New historical nonresolving declaration')
    snapshot.finish()
    return dict(legacy=snapshot.manifest['segments'][0],staged_manifest=plan.manifest_ref,
        exact_literal_concatenation=True,exact_events=True,exact_projection=True,pending=sorted(k for k,v in before.items() if v['status']!='closed'),closed=sorted(k for k,v in before.items() if v['status']=='closed'),
        ordinary_json_documents=len(names),unique_prefixes=len(refs),scope_occurrences=len(scopes),preexisting_nonresolving_declarations=mismatches,
        engineering_seal_unchanged=True,canonical_paths_unchanged=True,full_actual_evidence_replay=False,alias_installed=False,
        baseline_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip())

def main():
    parser=argparse.ArgumentParser();parser.add_argument('--tag',default='initial');args=parser.parse_args()
    need(args.tag.replace('-','').isalnum(),'Unsafe tag')
    out=HERE/f'independent-ledger-review-{args.tag}-v1.json';need(not out.exists(),'Immutable review receipt already exists')
    report=dict(schema='Theory424IndependentLedgerReview-v1',status='PASS',transport_and_canonical_parity=test_transport_and_parity(),actual=actual_audit(),
        source_research_novelty_credit=0,automatic_promotions=0,
        limitations=['No full actual evidence replay; root normal closure required','Post424 final physical append requires fresh independent audit and actual rollover prepare','425 adapters and current route migration remain separate work'],
        operational_finding='Author validate_migration_v1.py unconditionally rewrites two sealed files; do not use its documented rerun. This independent audit writes only new review receipts.',
        reviewed_implementation_pins=[pin(str(p.relative_to(ROOT))) for p in sorted(ENGINEERING.glob('*.py'))])
    out.write_text(json.dumps(report,indent=2,sort_keys=True)+'\n')
    print(json.dumps(dict(status=report['status'],controls=len(report['transport_and_canonical_parity']),actual={k:report['actual'][k] for k in ('legacy','unique_prefixes','scope_occurrences')},receipt=str(out.relative_to(ROOT)))))
if __name__=='__main__':main()
