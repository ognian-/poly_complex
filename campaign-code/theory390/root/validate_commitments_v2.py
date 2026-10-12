"""Unchanged official predicates with invocation-local verified-reference caching.

The first call for every full reference executes the official check. Reuse for
an external historical address additionally watches the exact qualification
registry and its contained witness. Metadata changes invalidate the cache.
Commit references always use the official reader. This does not persist trust
between invocations or rewrite evidence qualifications.
"""
import importlib.util
import json
from os.path import abspath
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
spec = importlib.util.spec_from_file_location('official_commitments', ROOT/'apoly/research_commitments.py')
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
original = module.check_ref
cache = {}
counts = dict(original_checks=0, unchanged_reference_cache_hits=0, qualified_reference_cache_hits=0)


def stamp(path):
    p = path.resolve()
    st = p.stat()
    return (str(p), st.st_ino, st.st_size, st.st_mtime_ns, st.st_ctime_ns)


def cached(root, ref):
    root = root.resolve()
    key = (str(root), json.dumps(ref, sort_keys=True, separators=(',', ':')))
    if ref.get('commit'):
        counts['original_checks'] += 1
        return original(root, ref)
    literal = Path(abspath(root/ref['path']))
    p = literal.resolve()
    external = not (literal.is_relative_to(root) and p.is_relative_to(root))
    old = cache.get(key)
    if old is not None:
        paths, stamps, was_external = old
        if was_external == external and all(stamp(q) == s for q, s in zip(paths, stamps)):
            counts['unchanged_reference_cache_hits'] += 1
            counts['qualified_reference_cache_hits'] += int(was_external)
            return
    if external:
        registry = root/module.EVIDENCE_ADDRESS_QUALIFICATIONS
        before = stamp(registry)
        # The original validator alone decides that the qualification is valid.
        original(root, ref)
        assert before == stamp(registry), 'Qualification registry changed during validation'
        entries = json.loads(registry.read_text())['entries']
        matches = [row for row in entries if row.get('original_evidence_ref') == ref]
        assert len(matches) == 1
        witness = root/matches[0]['repository_witness']['path']
        paths = (registry, witness)
        stamps = tuple(stamp(q) for q in paths)
        # Recheck the witness under the stamp retained here, closing the gap
        # between the original qualified check and recording its metadata.
        original(root, matches[0]['repository_witness'])
        assert stamps == tuple(stamp(q) for q in paths), 'Qualified evidence changed during validation'
    else:
        paths = (literal,)
        stamps = (stamp(literal),)
        original(root, ref)
        assert stamps == (stamp(literal),), 'Evidence changed during validation'
    cache[key] = paths, stamps, external
    counts['original_checks'] += 1


module.check_ref = cached
if __name__ == '__main__':
    module.main()
    print(json.dumps(dict(schema='Theory390CommitmentCheckMemoization-v2', **counts,
                          official_predicates_unchanged=True, automatic_promotions=0)), file=sys.stderr)
