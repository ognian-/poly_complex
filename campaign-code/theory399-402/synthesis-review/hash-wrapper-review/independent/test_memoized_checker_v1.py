"""Small independent cache fixtures. Never executes the campaign ledger."""
import copy
from contextlib import redirect_stdout,redirect_stderr
from hashlib import sha256
import importlib.util
import io
import json
import os
from pathlib import Path
import tempfile
from unittest.mock import patch

HERE=Path(__file__).resolve().parent
ROOT=HERE.parents[4]
WRAPPER=ROOT/'campaign-code/theory402/review-publication/memoized_commitment_check_v1.py'
spec=importlib.util.spec_from_file_location('independent_wrapper',WRAPPER)
w=importlib.util.module_from_spec(spec);spec.loader.exec_module(w)
results=[]

def pin(path,relative=None):
    raw=path.read_bytes();return dict(path=relative or path.name,bytes=len(raw),sha256=sha256(raw).hexdigest())

def setup():
    m=w.load_checker();original=m.check_ref;calls=[]
    def counted(root,ref):
        calls.append((str(root),dict(ref)))
        return original(root,ref)
    m.check_ref=counted;c=w.VerifiedRefCache(m);m.check_ref=c
    return m,c,calls,original

def rejects(f):
    try:f()
    except Exception:return
    raise AssertionError('Expected rejection')

def check(name,f):
    try:
        with tempfile.TemporaryDirectory(prefix='fixture-',dir=HERE) as tmp:f(Path(tmp))
        results.append(dict(name=name,passed=True))
    except Exception as e:results.append(dict(name=name,passed=False,error=type(e).__name__+': '+str(e)))

def file(root,name='evidence.bin',data=b'abcd'):
    p=root/name;p.parent.mkdir(parents=True,exist_ok=True);p.write_bytes(data);return p

def repeat(root):
    m,c,calls,o=setup();p=file(root);r=pin(p)
    assert c(root,r) is None and c(root,r) is None
    assert len(calls)==1 and c.stats['cache_hits']==1
check('unchanged ordinary reference verified once',repeat)

def equivalent(root):
    m,c,calls,o=setup();p=file(root);r=pin(p)
    c(root,r)
    for changed in [dict(r,bytes=987),dict(r,json_pointer='/different'),dict(r,extra={'guard':'metadata'}),dict(r,bytes=False)]:
        assert o(root,changed) is None
        c(root,changed)
    assert len(calls)==1 and len(c.full_refs)==5
check('second-level original predicate reuse across ignored metadata',equivalent)

def badsha(root):
    m,c,calls,o=setup();p=file(root);r=pin(p);c(root,r);bad=dict(r,sha256='0'*64)
    rejects(lambda:c(root,bad));rejects(lambda:c(root,bad));assert len(calls)==3
check('changed expected digest rejects repeatedly, no failure cache',badsha)

def bytesignored(root):
    m,c,calls,o=setup();p=file(root);r=pin(p);r['bytes']=-1
    assert c(root,r) is None and o(root,r) is None
check('ordinary bytes mismatch preserves official semantics',bytesignored)

def missing(root):
    m,c,calls,o=setup();r=dict(path='missing',sha256=sha256(b'abcd').hexdigest())
    rejects(lambda:c(root,r));rejects(lambda:c(root,r));file(root,'missing');c(root,r);c(root,r)
    assert len(calls)==3
check('missing file failures not cached; later creation rechecked',missing)

def content(root):
    m,c,calls,o=setup();p=file(root);r=pin(p);c(root,r);st=p.stat();p.write_bytes(b'efgh');os.utime(p,ns=(st.st_atime_ns,st.st_mtime_ns))
    rejects(lambda:c(root,r));assert len(calls)==2
check('same-size rewrite with restored mtime invalidated by ctime',content)

def replacement(root):
    m,c,calls,o=setup();p=file(root);r=pin(p);c(root,r);st=p.stat();q=file(root,'replacement',b'efgh');os.utime(q,ns=(st.st_atime_ns,st.st_mtime_ns));q.replace(p)
    rejects(lambda:c(root,r));assert len(calls)==2
check('atomic replacement invalidated by inode metadata',replacement)

def changedpath(root):
    m,c,calls,o=setup();p=file(root);r=pin(p);c(root,r);q=file(root,'other');c(root,pin(q));assert len(calls)==2
check('different resolved path requires original verification',changedpath)

def changedroot(root):
    m,c,calls,o=setup();a=root/'a';b=root/'b';p=file(a);file(b);r=pin(p);c(a,r);c(b,r);assert len(calls)==2
check('different repository root requires original verification',changedroot)

def modes(root):
    m,c,calls,o=setup();p=file(root);r=pin(p);c(root,r);p.chmod(0o600);c(root,r);assert len(calls)==2
check('mode change invalidates cache',modes)

def symlink(root):
    m,c,calls,o=setup();p=file(root);q=root/'link';q.symlink_to(p);r=pin(p,'link');c(root,r);c(root,r);assert len(calls)==2 and c.stats['cache_hits']==0
check('contained final symlink remains valid but uncached',symlink)

def symlinkparent(root):
    m,c,calls,o=setup();p=file(root,'dir/evidence');(root/'link').symlink_to(root/'dir',target_is_directory=True);r=pin(p,'link/evidence');c(root,r);c(root,r);assert len(calls)==2
check('contained symlink parent remains uncached',symlinkparent)

def unqualified(root):
    m,c,calls,o=setup();inner=root/'repo';inner.mkdir();p=file(root,'outside');r=pin(p,'../outside')
    rejects(lambda:c(inner,r));rejects(lambda:c(inner,r));assert len(calls)==2
check('unqualified external path always delegates and rejects',unqualified)

def qualified(root):
    m,c,calls,o=setup();inner=root/'repo';inner.mkdir();p=file(inner,'witness');r=pin(p,'../outside');witness=pin(p)
    reg=inner/m.EVIDENCE_ADDRESS_QUALIFICATIONS;reg.parent.mkdir(parents=True)
    value=dict(schema='ResearchEvidenceAddressQualifications-v1',adjudicated_by='root',automatic_promotions=0,entries=[dict(original_evidence_ref=r,repository_witness=witness)])
    reg.write_text(json.dumps(value));c(inner,witness);c(inner,r);c(inner,r)
    assert len(calls)==5 and c.stats['cache_hits']==0
    value['entries']=[];reg.write_text(json.dumps(value));rejects(lambda:c(inner,r));assert len(calls)==6
check('qualified external recursion suppresses cached witness and rechecks registry',qualified)

def badwitness(root):
    m,c,calls,o=setup();inner=root/'repo';inner.mkdir();p=file(inner,'witness');r=pin(p,'../outside');witness=pin(p)
    reg=inner/m.EVIDENCE_ADDRESS_QUALIFICATIONS;reg.parent.mkdir(parents=True);reg.write_text(json.dumps(dict(schema='ResearchEvidenceAddressQualifications-v1',adjudicated_by='root',automatic_promotions=0,entries=[dict(original_evidence_ref=r,repository_witness=witness)])))
    c(inner,witness);c(inner,r);p.write_bytes(b'efgh');rejects(lambda:c(inner,r))
    assert len(calls)==5
check('qualified witness changed after prior ordinary cache is rejected',badwitness)

def commit(root):
    m,c,calls,o=setup();p=file(root);r=dict(pin(p),commit='arbitrary-original-ref');invocations=[]
    def show(argv,**kwargs):invocations.append(argv);return b'abcd'
    with patch.object(m.subprocess,'check_output',side_effect=show):c(root,r);c(root,r)
    assert len(calls)==2 and len(invocations)==2 and c.stats['cache_hits']==0
check('commit refs repeat original git show unchanged and uncached',commit)

def failingcommit(root):
    m,c,calls,o=setup();p=file(root);r=dict(pin(p),commit='bad')
    with patch.object(m.subprocess,'check_output',side_effect=OSError('unavailable commit')):
        rejects(lambda:c(root,r));rejects(lambda:c(root,r))
    assert len(calls)==2
check('commit errors never cached',failingcommit)

def unstable(root):
    m,c,calls,o=setup();p=file(root);r=pin(p);first=True
    def original_then_change(rr,ref):
        nonlocal first
        result=o(rr,ref)
        if first:p.write_bytes(b'efgh');first=False
        return result
    c.original=original_then_change;c(root,r)
    assert c.stats['unstable_successes']==1 and not c.successes
    rejects(lambda:c(root,r))
check('mutation during successful verification is never cached',unstable)

def nonjson(root):
    m,c,calls,o=setup();p=file(root);r=dict(pin(p),ignored=object());assert c(root,r) is None;assert c(root,r) is None;assert len(calls)==2
check('non-JSON ignored metadata preserves official behavior without caching',nonjson)

def nan(root):
    m,c,calls,o=setup();p=file(root);r=dict(pin(p),ignored=float('nan'));c(root,r);c(root,r);assert len(calls)==2
check('non-finite ignored metadata bypasses canonical cache',nan)

def malformed(root):
    m,c,calls,o=setup();r={'path':'x'};rejects(lambda:c(root,r));rejects(lambda:c(root,r));assert len(calls)==2
check('malformed refs use original error path repeatedly',malformed)

def changedchecker(root):
    file(root,'apoly/research_commitments.py',b'print("wrong")')
    rejects(lambda:w.load_checker(root))
check('changed official checker rejected before execution',changedchecker)

def surrogate(root):
    m,c,calls,o=setup();p=file(root);r=dict(pin(p),note='\ud800');c(root,r);c(root,r)
    summary=c.summary();json.dumps(summary).encode('utf-8');assert len(calls)==1
check('ignored surrogate metadata does not break summary serialization',surrogate)

def malformedsha(root):
    m,c,calls,o=setup();p=file(root)
    for sha in [[],{},None,False]:
        r=dict(pin(p),sha256=sha)
        failures=[]
        for f in [o,c]:
            try:f(root,r)
            except Exception as e:failures.append((type(e).__name__,str(e)))
        assert len(failures)==2 and failures[0]==failures[1],failures
check('malformed expected SHA preserves original error class and text',malformedsha)

def mutatehit(root):
    m,c,calls,o=setup();p=file(root);r=pin(p);c(root,r);snapshot=c.snapshot;n=0
    def changing(rr,ref):
        nonlocal n
        n+=1
        if n==2:p.write_bytes(b'efgh')
        return snapshot(rr,ref)
    c.snapshot=changing;rejects(lambda:c(root,r));assert len(calls)==2 and c.stats['cache_hits']==0
check('mutation between hit pre/post snapshots re-enters original checker',mutatehit)

def stdout(root):
    m=w.load_checker();p=file(root);r=dict(pin(p),note='\ud800')
    expected=json.dumps({'status':'PASS','only':'fixture'},indent=2,sort_keys=True)+'\n'
    def main():
        m.check_ref(root,r);m.check_ref(root,r);print(expected,end='')
    m.main=main;out=io.StringIO();err=io.StringIO()
    with patch.object(w,'load_checker',return_value=m),redirect_stdout(out),redirect_stderr(err):w.main()
    assert out.getvalue()==expected
    lines=err.getvalue().splitlines();assert len(lines)==1
    report=json.loads(lines[0]);assert report['official_json_stdout_unchanged'] is True
check('wrapper main preserves official stdout; diagnostics are separate JSON stderr',stdout)

report=dict(schema='Theory402MemoizedCheckerIndependentHostileReview-v1',results=results,
            passed=all(r['passed']for r in results),checks=len(results),
            wrapper_pin=pin(WRAPPER,str(WRAPPER.relative_to(ROOT))),
            original_checker_pin=dict(path=w.CHECKER,bytes=w.CHECKER_BYTES,sha256=w.CHECKER_SHA256),
            full_campaign_replay=False,official_checker_modified=False,automatic_promotions=0)
print(json.dumps(report,indent=2,sort_keys=True))
