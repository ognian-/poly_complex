"""Advisory invocation wrapper: exact checker, practical cache, final full sweep.

No PASS stdout is released until every unique successful evidence predicate is
rechecked uncached and every control file still has its initial bytes/stat.
Metadata reuse assumes the local filesystem reports content changes through
dev/inode/mode/size/mtime_ns/ctime_ns. This is not an atomic filesystem snapshot
or an ABA-proof execution under hostile metadata-preserving replacement.
"""
from pathlib import Path
from hashlib import sha256
from contextlib import redirect_stdout
from os.path import abspath
import argparse,copy,importlib.util,io,json,sys,time

ROOT=Path(__file__).resolve().parents[4]
CACHE='campaign-code/theory410/publication-engineering/memoized_commitment_check_v1.py'
CACHE_BYTES=7909
CACHE_SHA256='73a0584a8e2461bd7b48a0f38db7bbe73e80ee21aca97b5228442582c6b4c09c'

def fields(st):
 return(st.st_dev,st.st_ino,st.st_mode,st.st_size,st.st_mtime_ns,st.st_ctime_ns)

def load_cache():
 path=ROOT/CACHE;raw=path.read_bytes()
 if len(raw)!=CACHE_BYTES or sha256(raw).hexdigest()!=CACHE_SHA256:
  raise ValueError('Pinned original predicate cache changed')
 # The reviewed local cache helper is itself a frozen input for this invocation.
 spec=importlib.util.spec_from_file_location('_theory410_original_ref_cache',path)
 module=importlib.util.module_from_spec(spec);exec(compile(raw,str(path),'exec'),module.__dict__)
 return module,dict(path=CACHE,bytes=len(raw),sha256=sha256(raw).hexdigest())

def cache_type(base):
 class SealedCache(base.VerifiedRefCache):
  def __init__(self,module):
   super().__init__(module);self.initial_metadata={};self.final_refs={};self.sealing=False
  def snapshot(self,root,ref):
   snapshot=super().snapshot(root,ref)
   # Git-qualified references address a commit blob, not the live file. The
   # original cache deliberately bypasses every ref carrying a commit key.
   # Its None snapshot cannot mean that an ordinary live-file pin changed.
   if type(ref)is dict and 'commit'in ref:return snapshot
   try:key=(str(root.resolve()),str(Path(abspath(root.resolve()/ref['path']))))
   except (KeyError,TypeError,AttributeError):return snapshot
   if key in self.initial_metadata and (snapshot is None or snapshot[2:]!=self.initial_metadata[key]):
    raise ValueError('Frozen evidence metadata changed during invocation: '+str(ref['path']))
   if snapshot is not None:self.initial_metadata.setdefault(key,snapshot[2:])
   return snapshot
  def __call__(self,root,ref):
   if self.sealing:return self.delegate(root,ref,True)
   result=super().__call__(root,ref)
   identity=base.exact_json_identity(ref)
   if identity is None:
    raise ValueError('Successful non-JSON reference cannot enter frozen invocation seal')
   snapshot=self.last_metadata.get((str(root.resolve()),identity))
   key=('ordinary',snapshot[0],*snapshot[2:4],ref['sha256'])if snapshot is not None else('uncached',str(root.resolve()),identity)
   self.final_refs.setdefault(key,(Path(root),copy.deepcopy(ref)))
   return result
  def final_sweep(self):
   self.sealing=True;count=0;ordinary=0;receipts=[]
   try:
    for key,(root,ref)in list(self.final_refs.items()):
     before=self.snapshot(root,ref)
     self.delegate(root,ref,True)
     after=self.snapshot(root,ref)
     if before!=after:raise ValueError('Evidence changed during final uncached sweep: '+str(ref['path']))
     count+=1;ordinary+=key[0]=='ordinary'
     receipt=dict(reference_identity_sha256=sha256(base.exact_json_identity(ref).encode()).hexdigest(),
                  expected_content_sha256=ref['sha256'],first_use_original_check_passed=True,
                  final_original_check_passed=True,cache_class=key[0])
     if key[0]=='ordinary':
      receipt['actual_unchanged_local_file']=dict(path=str(Path(before[3]).relative_to(root.resolve())),
          bytes=before[7],sha256=ref['sha256'])
     receipts.append(receipt)
   finally:self.sealing=False
   return dict(unique_predicates_rechecked=count,ordinary_unique_predicates_rechecked=ordinary,
               uncached_final_sweep=True,original_check_ref_used=True,predicates=receipts)
 return SealedCache

def seal_file(root,path):
 literal=Path(abspath(root/path));resolved=literal.resolve()
 if not(literal.is_relative_to(root.resolve())and resolved.is_relative_to(root.resolve())):
  raise ValueError('Control file escapes repository: '+path)
 if not literal.exists():return dict(path=path,absent=True)
 before=fields(literal.stat());link_before=fields(literal.lstat());raw=literal.read_bytes();after=fields(literal.stat())
 if before!=after or link_before!=fields(literal.lstat())or literal.resolve()!=resolved:
  raise ValueError('Control file changed while being sealed: '+path)
 return dict(path=path,bytes=len(raw),sha256=sha256(raw).hexdigest(),metadata=list(before),literal_metadata=list(link_before),resolved=str(resolved))

def controls(checker,argv):
 parser=argparse.ArgumentParser(add_help=False)
 parser.add_argument('command',choices=['validate','closure']);parser.add_argument('--scope')
 args,_=parser.parse_known_args(argv);root=checker.ROOT
 pointerpath='research-frontier-current.json'
 seeds=[checker.EVENTS,pointerpath,checker.EVIDENCE_ADDRESS_QUALIFICATIONS,
        'search-current.json','search-manual.md','discovery-frontier/manifest-v2.json']
 initial={path:seal_file(root,path)for path in seeds}
 pointer=json.loads((root/pointerpath).read_bytes())if(root/pointerpath).exists()else{}
 scope=args.scope or pointer.get('commitment_scope',{}).get('path',checker.SCOPE)
 initial[scope]=seal_file(root,scope);names=[*seeds,scope]
 manifest=root/'discovery-frontier/manifest-v2.json'
 if manifest.exists():names.append(json.loads(manifest.read_bytes())['parent_manifest']['path'])
 if args.command=='closure':
  document=json.loads((root/scope).read_bytes())
  for ref in document.get('closure_evidence',{}).get('successor_scope',[]):names.append(ref['path'])
 result={path:seal_file(root,path)for path in dict.fromkeys(names)}
 if any(result[path]!=value for path,value in initial.items()):
  raise ValueError('Control files changed during input discovery')
 return result

def run_sealed(checker,base,argv,*,after_checker=None):
 """The callback exists only for bounded mutation tests; CLI never provides one."""
 initial=controls(checker,argv);cache=cache_type(base)(checker);checker.check_ref=cache
 oldargv=sys.argv;sys.argv=[str(checker.ROOT/'apoly/research_commitments.py'),*argv]
 output=io.StringIO();started=time.monotonic()
 try:
  with redirect_stdout(output):checker.main()
  if after_checker is not None:after_checker()
  sweep=cache.final_sweep()
  final={path:seal_file(checker.ROOT,path)for path in initial}
  if final!=initial:raise ValueError('Frozen control input changed during invocation')
  summary=cache.summary();summary.update(schema='Theory410SealedOfficialCheckerInvocation-v1',
      status='PASS-FROZEN-INPUT-CONDITION',control_input_seals=list(initial.values()),
      final_unique_evidence_sweep=sweep,official_stdout_sha256=sha256(output.getvalue().encode()).hexdigest(),
      stdout_withheld_until_all_seals_pass=True,elapsed_seconds=time.monotonic()-started,
      concurrency_limit='Stat-based reuse is conditional on honest filesystem change metadata; final full rehash is not an atomic whole-tree snapshot and cannot rule out adversarial ABA between observations.',
      stronger_precondition='All observed evidence metadata and all explicit control inputs remain fixed during this invocation. No ordinary bytes/json_pointer metadata is newly treated as a validated claim.')
  return output.getvalue(),summary
 finally:sys.argv=oldargv

def main():
 base,cachepin=load_cache();checker=base.load_checker()
 implementations=[ROOT/base.CHECKER,ROOT/CACHE,Path(__file__).resolve()]
 initial={str(path):path.read_bytes()for path in implementations}
 if(len(initial[str(ROOT/base.CHECKER)])!=base.CHECKER_BYTES
    or sha256(initial[str(ROOT/base.CHECKER)]).hexdigest()!=base.CHECKER_SHA256
    or sha256(initial[str(ROOT/CACHE)]).hexdigest()!=cachepin['sha256']):
  raise ValueError('Pinned checker or cache changed after verified compilation')
 output,summary=run_sealed(checker,base,sys.argv[1:])
 if any(path.read_bytes()!=initial[str(path)]for path in implementations):
  raise ValueError('Checker, cache or sealed wrapper implementation changed')
 summary['cache_implementation']=cachepin
 print(output,end='');print(json.dumps(summary,sort_keys=True),file=sys.stderr)

if __name__=='__main__':main()
