"""Independent tiny CM-type reconstruction; no campaign producer imports.

The mathematical extension to all Q-linear maps uses the crossed-product
decomposition End_Q(Q(zeta19)) = direct_sum_a Q(zeta19) sigma_a.
Distinct automorphisms occupy different embedding-matrix entries. A nonzero
field coefficient has no zero embedding, so any forbidden entry kills that
whole coefficient. This finite check records every obstruction and controls.
"""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
OWN = Path(__file__).resolve().parent


def pin(name):
    p = ROOT / name
    b = p.read_bytes()
    return {"path": name, "bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()}


p = 19
units = set(range(1, p))
hyperelliptic = set(range(1, 10))
exceptional = {1, 2, 4, 5, 7, 8, 9, 13, 16}
assert hyperelliptic | {-x % p for x in hyperelliptic} == units
assert exceptional | {-x % p for x in exceptional} == units
assert not hyperelliptic & {-x % p for x in hyperelliptic}
assert not exceptional & {-x % p for x in exceptional}
receiver_text = (ROOT / "campaign-code/theory377/geometry/cm19-fourbranch-proof-v1.md").read_text()
assert "Phi={1,2,4,5,7,8,9,13,16}" in receiver_text


def compare(source, target):
    rows = []
    for a in sorted(units):
        image = {a * x % p for x in source}
        wrong = sorted(image - target)
        rows.append({"a": a, "image_type": sorted(image),
                     "forbidden_target_embeddings": wrong,
                     "compatible": not wrong})
    accepted = [row["a"] for row in rows if row["compatible"]]
    return {"rows": rows, "compatible_scalars": accepted,
            "rational_Hodge_Hom_dimension": (p - 1) * len(accepted)}


forward = compare(hyperelliptic, exceptional)
reverse = compare(exceptional, hyperelliptic)
own_control = compare(hyperelliptic, hyperelliptic)
exceptional_control = compare(exceptional, exceptional)
shift_control = compare(hyperelliptic, {2 * x % p for x in hyperelliptic})
assert forward["compatible_scalars"] == reverse["compatible_scalars"] == []
assert own_control["compatible_scalars"] == exceptional_control["compatible_scalars"] == [1]
assert shift_control["compatible_scalars"] == [2]

output = {
    "schema": "Theory428433AggregateCM19ChangedReceiverCheck-v1",
    "status": "PASS", "grouped_check_count": 1,
    "forward": forward, "reverse": reverse,
    "controls": {"self": own_control, "exceptional_self": exceptional_control,
                 "Galois_shift": shift_control},
    "proof_scope": "Full rational Hodge Hom for the two polarizable E-rank-one receivers; the crossed-product no-cancellation proof is independently reviewed in the aggregate advisory.",
    "projector_consequence": "For E_g=g^*g_*/144 on the new J(Z19), hE_g=0 and E_gk=0 for maps to/from the exceptional target. The same restrictions hold on its Prym. The complement and higher tensor channels remain open.",
    "inputs": [pin("campaign-code/theory377/geometry/cm19-fourbranch-proof-v1.md"),
               pin("campaign-code/theory433/root/cm19-prym-adapter-derivation-v1.md"),
               pin("campaign-code/theory433/source-followup/advisory-v1.json"),
               pin("campaign-code/theory433/source-followup/Milne-fresh-source-windows-v1.txt")],
    "source": "Milne I.2.9, PDF20/printed14; clearing lattice denominators gives rational Hodge full faithfulness. Standard source mechanism, actual changed-receiver adaptation.",
    "historical_376_census_replayed": False,
    "independent_discovery_family_credit": 0,
    "automatic_promotions": 0,
    "campaign_effort_allocation": 0,
    "protected_effort_credit": 0,
}
out = OWN / "cm19-adapter-selective-check-output-v1.json"
assert not out.exists(), "append-only result"
out.write_text(json.dumps(output, indent=2) + "\n")
print(json.dumps({"status": "PASS", "forward_dimension": 0, "reverse_dimension": 0,
                  "control_dimensions": [18, 18, 18], "grouped_checks": 1}))
