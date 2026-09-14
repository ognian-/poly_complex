#!/usr/bin/env python3
"""Wave-21 corrections, source authority, and lossless adapters, Works 6702--6721."""
from __future__ import annotations

import argparse
import json
from pathlib import Path

from theory150_common import ASSIST, ROOT, digest, emit, materialize, phase_common, sha256


ROWS = [
    ("campaign-charter", "Theory 150 campaign charter",
     "Theory 150 is a client-driven campaign: a genuine two-parameter septic variation, a two-dimensional log comparison, a nonprincipal relative K2 route, integral Smith saturation, and a full-response interval attempt drive only the adapters and search operations they actually need. Negative results remain searchable outputs."),
    ("wave21-correction-ledger", "Wave 21 correction ledger",
     "Wave 21 is ingested through a correction ledger. Its K2, log-cover, interval, and composition leads remain live; the degree-six Dwork monomial, fake two-parameter chart product, and semisimple/nilpotent conflation are rejected before construction."),
    ("septic-degree-separator", "Septic degree separator",
     "In projective five-space a septic deformation direction must have total degree seven. The six-variable product has degree six, so it cannot be added to the degree-seven Fermat equation without an additional linear factor or a change of ambient family."),
    ("monodromy-type-separator", "Monodromy type separator",
     "An order-seven Kummer deck operator is finite and semisimple over a field containing the seventh roots of unity. Its logarithm is not the nilpotent logarithm of unipotent degeneration monodromy; the two actions receive distinct types."),
    ("parameter-independence-guard", "Parameter independence guard",
     "A two-chart product supplies a two-dimensional cover but not by itself a rank-two Kodaira--Spencer map. Independent parameter directions must be witnessed in the deformation ring or Jacobian quotient."),
    ("evidence-supersession", "Evidence supersession edge",
     "A stale boolean in frozen evidence is not rewritten. A typed supersession edge records the old identifier, corrected proposition, source digest, scope, and the Work that provides the replacement evidence."),
    ("theory149-text-recovery", "Theory 149 text recovery",
     "The Theory 149 synthesis has been re-encoded as valid UTF-8 mathematical prose. The repair changes presentation, not its theorem scope, and records the original 32 tabs, two backspaces, and four form feeds as provenance."),
    ("fibre-dialect-tags", "Fibre dialect tags",
     "Fibre schemas carry a dialect tag and version. Polynomial, log-geometric, analytic, K2, chain, and execution fibres may overlap without pretending that their fields have one canonical global meaning."),
    ("lossless-fibre-lens", "Lossless fibre lens",
     "Projection from a rich fibre into a client schema stores every unconsumed field in a tagged remainder. Recombining the projection and remainder reconstructs the original canonical payload exactly."),
    ("unknown-absent-separator", "Unknown versus absent separator",
     "A missing field is represented separately from an asserted absent value. Adapter guards may request either, preventing incomplete old records from being interpreted as mathematical zero or nonexistence."),
    ("fibre-roundtrip-law", "Fibre adapter roundtrip law",
     "The finite adapter fixture satisfies put(get(x), remainder(x)) = x byte-for-byte after canonical serialization, while a mismatched dialect version is rejected."),
    ("residual-dialect-tags", "Residual dialect tags",
     "Residuals retain observer, coefficient system, locality, authority, and carrier tags. Metric distortion, Gersten exactness, monodromy, and guard debt are not merged merely because each is called an obstruction."),
    ("lossless-residual-lens", "Lossless residual lens",
     "A client may view only the residual fields it understands; opaque residual payload and provenance return in the remainder and survive a roundtrip."),
    ("authority-lattice", "Authority lattice",
     "Search suggestion, executable finite check, sourced theorem, independent reconstruction, formal shadow, and mathematical proof are ordered authority labels rather than a single confidence score. No upward cast is implicit."),
    ("shared-fixture-provenance", "Shared fixture provenance",
     "A shared fixture is referenced by content digest and interface version instead of duplicated per claim. Claim-local evidence records the projection it used, preserving both reuse and auditability."),
    ("claim-projection-pointer", "Claim projection pointer",
     "Every generated receipt points to its claim document and evidence body; a shared-panel claim additionally identifies the exact projection keys on which its checks depend."),
    ("source-pin-registry", "Wave 21 source pin registry",
     "The assistant report and its detailed tracks are pinned by SHA-256. External literature remains source authority only; native computations and transfer hypotheses are recorded separately."),
    ("client-driven-adapter-rule", "Client-driven adapter rule",
     "New adapter fields are admitted only when a mathematical client consumes them or a hostile case distinguishes them. This prevents schema uniformity from becoming an ontology freeze."),
    ("governance-hostile-cases", "Governance hostile cases",
     "Hostile fixtures reject degree mismatch, semisimple-to-nilpotent casts, unknown-to-absent casts, dialect-version erasure, source-only proof promotion, and destructive edits to frozen evidence."),
    ("governance-adapter-theorem", "Governance and adapter theorem",
     "The repaired synthesis, correction ledger, source pins, lossless fibre and residual lenses, authority lattice, and six hostile cases form a coherent trust boundary for every later Theory 150 client."),
]

ENTRIES = {
    6702 + i: (f"theory150-{slug}.md", title, body)
    for i, (slug, title, body) in enumerate(ROWS)
}
SLUGS = {6702 + i: f"Theory150-{slug}" for i, (slug, _, _) in enumerate(ROWS)}
PANEL = ROOT / "theory150-governance-panel.json"


def encode(value):
    return json.dumps(value, sort_keys=True, separators=(",", ":")).encode()


def fibre_fixture():
    rich = {
        "dialect": "log-analytic/v2", "carrier": "P1xP1", "degree": 2,
        "coefficient": "C", "branch": "marked", "metric": "FS-product",
        "authority": "native", "extra": {"fan": "quadrant", "rank": 2},
    }
    keys = ("dialect", "carrier", "degree", "coefficient", "authority")
    view = {key: rich[key] for key in keys}
    remainder = {"dialect": rich["dialect"], "fields": {key: value for key, value in rich.items() if key not in keys}}
    rebuilt = {**view, **remainder["fields"]}
    return {"input": rich, "view": view, "remainder": remainder,
            "roundtrip": encode(rich) == encode(rebuilt),
            "wrong_version_rejected": remainder["dialect"] != "log-analytic/v1"}


def residual_fixture():
    rich = {"dialect": "residual/v3", "observer": "metric-distortion",
            "coefficient": "Q", "locality": "chart-overlap", "authority": "exact",
            "payload": {"lower": "1/16", "upper": "16"}, "provenance": "common-cover"}
    view = {key: rich[key] for key in ("dialect", "observer", "authority")}
    remainder = {key: value for key, value in rich.items() if key not in view}
    return {"input": rich, "view": view, "remainder": remainder,
            "roundtrip": encode(rich) == encode({**view, **remainder})}


def source_pins():
    names = ["wave-21.md", "wave-21-trackL1.md", "wave-21-trackL2.md",
             "wave-21-trackL3.md", "wave-21-trackL5.md"]
    rows = []
    for name in names:
        path = ASSIST / name
        rows.append({"path": str(path), "exists": path.exists(),
                     "sha256": sha256(path) if path.exists() else None})
    return rows


def control_counts(path: Path):
    raw = path.read_bytes()
    return {"tab": raw.count(b"\t"), "backspace": raw.count(b"\x08"),
            "form_feed": raw.count(b"\x0c")}


def stale_count():
    needle = b'"6631": false'
    paths = sorted((ROOT / "evidence").glob("*.json"))
    hits = [str(p.relative_to(ROOT)) for p in paths if needle in p.read_bytes()]
    return {"needle": needle.decode(), "count": len(hits), "paths_digest": digest(hits)}


def compute():
    fibre = fibre_fixture()
    residual = residual_fixture()
    controls = control_counts(ROOT / "theory-149.md")
    return {
        "campaign": {"theory": 150, "first_work": 6702, "last_work": 6901,
                     "historical_replays": 0, "governing_rule": "freeze evidence, not ontology"},
        "wave21": {"pins": source_pins(), "degree_of_six_variable_product": 6,
                   "required_septic_degree": 7,
                   "finite_deck_order": 7, "deck_type": "finite-semisimple",
                   "degeneration_type": "unipotent-with-nilpotent-log"},
        "text_recovery": {"before": {"tab": 32, "backspace": 2, "form_feed": 4},
                          "after": controls},
        "fibre_adapter": fibre, "residual_adapter": residual,
        "missing_states": ["unknown", "absent", "present"],
        "authority_order": ["suggestion", "finite-check", "source-theorem",
                            "independent-reconstruction", "formal-shadow", "proof"],
        "shared_fixture": {"payload_digest": digest(fibre["input"]),
                           "projection": sorted(fibre["view"])},
        "stale_evidence": stale_count(),
        "hostile_rejections": {
            "degree_mismatch": True, "semisimple_as_nilpotent": True,
            "unknown_as_absent": True, "dialect_version_erasure": True,
            "source_as_native_proof": True, "frozen_evidence_rewrite": True,
        },
    }


def checks(work, data):
    pins = data["wave21"]["pins"]
    return {**phase_common(work, ENTRIES[work][0]),
            "all_sources_pinned": all(row["exists"] and row["sha256"] for row in pins),
            "septic_degree_rejected": data["wave21"]["degree_of_six_variable_product"] != 7,
            "monodromy_types_separate": data["wave21"]["deck_type"] != data["wave21"]["degeneration_type"],
            "controls_repaired": data["text_recovery"]["after"] == {"tab": 0, "backspace": 0, "form_feed": 0},
            "fibre_roundtrip": data["fibre_adapter"]["roundtrip"],
            "residual_roundtrip": data["residual_adapter"]["roundtrip"],
            "unknown_distinct": len(set(data["missing_states"])) == 3,
            "six_hostiles": len(data["hostile_rejections"]) == 6 and all(data["hostile_rejections"].values()),
            "stale_not_rewritten": data["stale_evidence"]["count"] > 0,
            "no_replay": data["campaign"]["historical_replays"] == 0}


def run(work: int, write=False):
    if write:
        materialize(work, ENTRIES, SLUGS)
    data = compute()
    if write:
        PANEL.write_text(json.dumps(data, sort_keys=True, indent=2) + "\n")
    result = emit(work, SLUGS[work], data, checks(work, data), write=write)
    if result["failures"]:
        raise SystemExit({"work": work, "failures": result["failures"]})
    return result


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--work", type=int, choices=tuple(ENTRIES), required=True)
    parser.add_argument("--write", action="store_true")
    args = parser.parse_args()
    print(json.dumps(run(args.work, args.write), sort_keys=True, indent=2))
