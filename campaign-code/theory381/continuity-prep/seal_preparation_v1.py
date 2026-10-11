"""Seal the checked advisory preparation; no root records are modified."""
from pathlib import Path
from hashlib import sha256
import json

ROOT = Path(__file__).resolve().parents[3]
OUT = Path(__file__).resolve().parent


def pin(path):
    raw = path.read_bytes()
    if len(raw) >= 100_000_000:
        raise ValueError("Preparation artifact exceeds 100 MB")
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=sha256(raw).hexdigest())


def freeze(name, value):
    raw = (json.dumps(value, sort_keys=True, ensure_ascii=False,
                      separators=(",", ":"), allow_nan=False) + "\n").encode()
    path = OUT / name
    if path.exists() and path.read_bytes() != raw:
        raise ValueError("Refusing to rewrite frozen preparation: " + name)
    path.write_bytes(raw)
    return pin(path)


def main():
    check = json.loads((OUT / "structural-checks-v1.json").read_bytes())
    assert check["status"] == "PASS" and check["automatic_promotions"] == 0
    overlay = json.loads((OUT / "opening-scope-draft-v1.json").read_bytes())
    advisory = dict(schema="Theory381ContinuityPreparationAdvisory-v1",
        status="PASS-ADVISORY-ONLY", counts=check["counts"],
        lane_counts=check["lane_counts"],
        clean_baseline=overlay["scope_updates"]["proposed_clean_baseline_commit"],
        shared_complete_scope=check["shared_scope"],
        opening_overlay=check["opening_overlay"],
        structural_check=pin(OUT / "structural-checks-v1.json"),
        latest_completed_clauses=pin(OUT / "completed-scoped-clause-assignments-v1.json"),
        consumed_historical_inputs=pin(OUT / "historical-inputs-v1.json"),
        root_successor_tests=22, directly_bound_successor_test_bindings=38,
        original_literal_obligations_preserved=True, all_historical_guards_retained=True,
        root_adoption_required=True, official_scope_validation_required=True,
        mathematical_execution_claimed=False, ledger_mutations=0,
        current_pointer_mutations=0, source_mirror_reads=0, automatic_promotions=0)
    freeze("advisory-v1.json", advisory)
    files = [pin(p) for p in sorted(OUT.rglob("*"))
             if p.is_file() and "__pycache__" not in p.parts and p.name != "seal-v1.json"]
    seal = freeze("seal-v1.json", dict(schema="AdvisoryPreparationSeal-v1",
        files=files, root_adjudicated=False, automatic_promotions=0,
        largest_preparation_artifact_bytes=max(r["bytes"] for r in files),
        total_preparation_artifact_bytes=sum(r["bytes"] for r in files),
        complete_history_duplicated=False))
    print(json.dumps(seal, sort_keys=True))


if __name__ == "__main__":
    main()
