#!/usr/bin/env python3
"""Run the exact pinned official checker with process-local verified-ref reuse.

Original main, predicates, JSON stdout and exceptions remain authoritative.
Only successful ordinary local check_ref predicates can be reused. Every full
reference identity is still recorded; bytes/json_pointer are ignored by the
original ordinary-file predicate and are not represented as validated here. External address
qualifications and git-commit references, including recursive witness checks,
are always delegated uncached. Diagnostics are a separate stderr JSON line.
"""
from pathlib import Path
from hashlib import sha256
from os.path import abspath
import importlib.util,json,os,stat,sys,time
ROOT=Path(__file__).resolve().parents[3]
CHECKER='apoly/research_commitments.py'
CHECKER_BYTES=16529
CHECKER_SHA256='fe05137e6f61d31505265acea0aba96967fb264745ff674d6bf63a1a6cb41fbb'


def load_checker(root=ROOT):
    """Execute exactly the bytes just verified, avoiding an import reread race."""
    path=Path(root)/CHECKER;raw=path.read_bytes()
    if len(raw)!=CHECKER_BYTES or sha256(raw).hexdigest()!=CHECKER_SHA256:
        raise ValueError('Pinned official commitment checker changed')
    spec=importlib.util.spec_from_file_location('_pinned_official_research_commitments',path)
    module=importlib.util.module_from_spec(spec)
    exec(compile(raw,str(path),'exec'),module.__dict__)
    return module


def exact_json_identity(value):
    """All reference fields are part of identity; unsupported data bypass reuse."""
    def ordinary(x):
        if type(x)is dict:return all(type(k)is str and ordinary(v)for k,v in x.items())
        if type(x)is list:return all(ordinary(v)for v in x)
        return x is None or type(x)in(str,int,float,bool)
    try:
        if type(value)is not dict or not ordinary(value):return None
        return json.dumps(value,sort_keys=True,separators=(',',':'),ensure_ascii=True,allow_nan=False)
    except (ValueError,TypeError,OverflowError,RecursionError):return None


class VerifiedRefCache:
    """One invocation, no disk cache. Metadata change never licenses reuse."""
    def __init__(self,module):
        self.module=module;self.original=module.check_ref;self.successes={};self.predicates={};self.suppress=0
        self.stats=dict(calls=0,cache_hits=0,full_identity_hits=0,predicate_hits=0,original_calls=0,bypassed_calls=0,unstable_successes=0,cached_successes=0,metadata_misses=0,uncanonicalizable_ref_calls=0)
        self.full_refs=set();self.all_canonical_refs=set();self.last_metadata={}

    def snapshot(self,root,ref):
        # Any inspection failure delegates to the original function, preserving
        # its own malformed-input, qualification and filesystem error behavior.
        try:
            if type(ref)is not dict or 'commit'in ref or type(ref.get('path'))is not str or type(ref.get('sha256'))is not str:return None
            identity=exact_json_identity(ref)
            if identity is None:return None
            base=root.resolve();literal=Path(abspath(base/ref['path']));resolved=(base/ref['path']).resolve()
            if not(literal.is_relative_to(base)and resolved.is_relative_to(base)):return None
            # Symlink components are deliberately uncached, including in-root
            # links. The original checker still decides whether they are valid.
            current=literal
            while current!=base:
                st=current.lstat()
                if stat.S_ISLNK(st.st_mode):return None
                current=current.parent
            st=literal.stat();resolved_again=literal.resolve();after=literal.lstat()
            fields=lambda s:(s.st_dev,s.st_ino,s.st_mode,s.st_size,s.st_mtime_ns,s.st_ctime_ns)
            if not stat.S_ISREG(st.st_mode)or resolved_again!=resolved or fields(st)!=fields(after):return None
            return (str(base),identity,str(literal),str(resolved),*fields(st))
        except (OSError,ValueError,TypeError,KeyError,AttributeError,RuntimeError,RecursionError):
            return None

    def delegate(self,root,ref,suppress=False):
        self.stats['original_calls']+=1
        if suppress:self.suppress+=1
        try:return self.original(root,ref)
        finally:
            if suppress:self.suppress-=1

    def __call__(self,root,ref):
        self.stats['calls']+=1
        try:
            identity=exact_json_identity(ref)
            if identity is None:self.stats['uncanonicalizable_ref_calls']+=1
            else:self.all_canonical_refs.add((str(root),identity))
        except (ValueError,TypeError,OverflowError,RecursionError):
            self.stats['uncanonicalizable_ref_calls']+=1
        if self.suppress:
            self.stats['bypassed_calls']+=1
            return self.delegate(root,ref,True)
        before=self.snapshot(root,ref)
        if before is None:
            self.stats['bypassed_calls']+=1
            return self.delegate(root,ref,True)
        full_key=before[:2];self.full_refs.add(full_key)
        if full_key in self.last_metadata and self.last_metadata[full_key]!=before:
            self.stats['metadata_misses']+=1
        self.last_metadata[full_key]=before
        # The ordinary original predicate reads path/expected SHA; bytes,
        # json_pointer and other documentary metadata are not inspected there.
        # Full identities remain distinct; only its exact successful predicate
        # may be shared under newly checked containment and unchanged metadata.
        predicate=(before[0],*before[2:4],ref['sha256'],*before[4:])
        full_hit=before in self.successes
        if full_hit or predicate in self.predicates:
            after=self.snapshot(root,ref)
            if after==before:
                self.stats['cache_hits']+=1
                self.stats['full_identity_hits'if full_hit else'predicate_hits']+=1
                result=self.successes[before]if full_hit else self.predicates[predicate]
                self.successes[before]=result
                return result
            self.stats['metadata_misses']+=1
        result=self.delegate(root,ref)
        after=self.snapshot(root,ref)
        if after==before:
            self.successes[before]=result;self.predicates[predicate]=result;self.stats['cached_successes']+=1
        else:self.stats['unstable_successes']+=1
        return result

    def summary(self):
        return dict(schema='Theory402OfficialCommitmentCheckerMemoization-v1',automatic_promotions=0,official_checker=dict(path=CHECKER,bytes=CHECKER_BYTES,sha256=CHECKER_SHA256),cache_scope='This process only; full identities retained plus original ordinary-file predicate reuse on root/literal/resolved path, expected SHA and stable dev/inode/mode/size/mtime_ns/ctime_ns. No external, commit or symlink-path cache.',**self.stats,unique_eligible_full_refs=len(self.full_refs),unique_all_canonical_refs=len(self.all_canonical_refs),all_canonical_ref_identity_sha256=sha256(json.dumps(sorted(self.all_canonical_refs),separators=(',',':'),ensure_ascii=True).encode()).hexdigest(),stored_successes=len(self.successes),stored_predicates=len(self.predicates),full_ref_identity_sha256=sha256(json.dumps(sorted(self.full_refs),separators=(',',':'),ensure_ascii=True).encode()).hexdigest(),ignored_ordinary_metadata=['bytes','json_pointer','other fields except path, sha256 and truthy commit routing'],ignored_metadata_validated=False,official_json_stdout_unchanged=True,official_predicates_unchanged=True,repository_writes=0)


def main():
    checker=load_checker();cache=VerifiedRefCache(checker);checker.check_ref=cache
    original_argv0=sys.argv[0];sys.argv[0]=str(ROOT/CHECKER);started=time.monotonic()
    try:checker.main()
    finally:
        sys.argv[0]=original_argv0
        report=cache.summary();report['elapsed_seconds']=time.monotonic()-started
        print(json.dumps(report,sort_keys=True),file=sys.stderr)

if __name__=='__main__':main()
