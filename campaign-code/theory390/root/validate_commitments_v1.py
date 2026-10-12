"""Run official commitment predicates with unchanged-file digest memoization.

Every distinct reference still receives the original check_ref. A cache hit
requires the same complete reference and unchanged inode, size, mtime and
ctime. External qualifications are never cached. No predicate is weakened.
"""
import importlib.util
import json
import sys
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
spec=importlib.util.spec_from_file_location('official_commitments',ROOT/'apoly/research_commitments.py')
module=importlib.util.module_from_spec(spec);spec.loader.exec_module(module)
original=module.check_ref
cache={};counts={'original_checks':0,'unchanged_reference_cache_hits':0}


def cached(root,ref):
    p=(root/ref['path']).resolve()
    if not p.is_relative_to(root.resolve()) or ref.get('commit'):
        counts['original_checks']+=1
        return original(root,ref)
    stat=p.stat()
    stamp=(stat.st_ino,stat.st_size,stat.st_mtime_ns,stat.st_ctime_ns)
    key=(str(root.resolve()),json.dumps(ref,sort_keys=True,separators=(',',':')))
    if cache.get(key)==stamp:
        counts['unchanged_reference_cache_hits']+=1
        return
    original(root,ref)
    after=p.stat()
    assert stamp==(after.st_ino,after.st_size,after.st_mtime_ns,after.st_ctime_ns),'Evidence mutated during digest check'
    cache[key]=stamp;counts['original_checks']+=1


module.check_ref=cached
if __name__=='__main__':
    module.main()
    print(json.dumps(dict(schema='Theory390CommitmentCheckMemoization-v1',**counts,
                          official_predicates_unchanged=True,automatic_promotions=0)),file=sys.stderr)
