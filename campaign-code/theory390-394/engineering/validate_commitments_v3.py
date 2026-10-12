"""Invocation-local caching of the exact official document-pin predicate.

Contained noncommit references share a successful check by root, normalized
literal path, and expected SHA-256 while their current resolved file remains
unchanged. This is document-pin checking, not JSON-pointer validation: the
reviewed official predicate does not interpret json_pointer or local bytes.
Qualified external references retain full-reference identity and watch both
the contained registry and witness. Commit references always use the official
reader. No successful check survives the process, and no evidence is rewritten.
"""
from hashlib import sha256
import importlib.util
import inspect
import json
from os.path import abspath
from pathlib import Path
import sys


ROOT = Path(__file__).resolve().parents[3]
OFFICIAL_CHECK_REF_SHA256 = "cab1945cd145d8aed292fcf99ae6a4e23dd0a5ab1139332e1395cb2bce282525"
spec = importlib.util.spec_from_file_location(
    "official_commitments_v3", ROOT / "apoly/research_commitments.py"
)
module = importlib.util.module_from_spec(spec)
spec.loader.exec_module(module)
original = module.check_ref
if sha256(inspect.getsource(original).encode()).hexdigest() != OFFICIAL_CHECK_REF_SHA256:
    raise RuntimeError("Official document-pin predicate changed; review v3 cache equivalence before use")

cache = {}
counts = dict(
    original_checks=0,
    document_pin_cache_hits=0,
    qualified_reference_cache_hits=0,
)


def _paths(root, path):
    raw = root / path
    literal = Path(abspath(raw))
    # Resolve the raw path, matching the official reader even for symlink/.. .
    resolved = raw.resolve()
    external = not (literal.is_relative_to(root) and resolved.is_relative_to(root))
    return raw, literal, resolved, external


def stamp(root, path):
    """Containment and file identity, including the current symlink target."""
    _, _, resolved, external = _paths(root, path)
    module.require(not external, "cache dependency outside repository")
    module.require(resolved.is_file(), "missing cache dependency: " + str(path))
    st = resolved.stat()
    return (
        str(resolved), st.st_dev, st.st_ino, st.st_mode, st.st_size,
        st.st_mtime_ns, st.st_ctime_ns,
    )


def _official(root, ref):
    counts["original_checks"] += 1
    return original(root, ref)


def cached(root, ref):
    root = root.resolve()
    if ref.get("commit"):
        return _official(root, ref)

    raw, literal, _, external = _paths(root, ref["path"])
    if not external:
        key = ("document-pin", str(root), str(literal), ref["sha256"])
        before = stamp(root, raw)
        # Compare the incoming raw path, not just the path stored on first use.
        # Two symlink/.. paths can share a literal key but resolve differently.
        if cache.get(key) == before:
            counts["document_pin_cache_hits"] += 1
            return
        _official(root, ref)
        module.require(before == stamp(root, raw), "Evidence changed during validation")
        cache[key] = before
        return

    key = ("qualified", str(root), json.dumps(ref, sort_keys=True, separators=(",", ":")))
    old = cache.get(key)
    if old is not None:
        paths, stamps = old
        # A changed registry may legitimately replace and remove its old
        # witness. Stop at that change before consulting the stale witness.
        if all(stamp(root, path) == before for path, before in zip(paths, stamps)):
            counts["qualified_reference_cache_hits"] += 1
            return

    registry = root / module.EVIDENCE_ADDRESS_QUALIFICATIONS
    registry_before = stamp(root, registry)
    _official(root, ref)
    module.require(registry_before == stamp(root, registry), "Qualification registry changed during validation")
    entries = json.loads(registry.read_text())["entries"]
    matches = [row for row in entries if row.get("original_evidence_ref") == ref]
    module.require(len(matches) == 1, "Qualification changed during validation")
    witness_ref = matches[0]["repository_witness"]
    witness = root / witness_ref["path"]
    witness_before = stamp(root, witness)
    # Recheck under the captured witness stamp, without trusting a gap between
    # the original qualified check and collection of the dependency metadata.
    _official(root, witness_ref)
    paths = (registry, witness)
    stamps = (registry_before, witness_before)
    module.require(
        stamps == tuple(stamp(root, path) for path in paths),
        "Qualified evidence changed during validation",
    )
    cache[key] = paths, stamps


module.check_ref = cached
if __name__ == "__main__":
    module.main()
    print(json.dumps(dict(
        schema="Theory390394CommitmentDocumentPinCache-v3",
        **counts,
        official_predicates_unchanged=True,
        official_check_ref_sha256=OFFICIAL_CHECK_REF_SHA256,
        validates_json_pointer=False,
        automatic_promotions=0,
    )), file=sys.stderr)
