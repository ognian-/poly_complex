"""Append the distinction between exception rejection and guarded abstention."""
from copy import deepcopy
from hashlib import sha256
import json
from pathlib import Path

OUT = Path(__file__).resolve().parent
ROOT = OUT.parents[2]


def encode(value):
    return (json.dumps(value, sort_keys=True, indent=2) + "\n").encode()


def pin(path):
    return {"path":str(path.relative_to(ROOT)),"sha256":sha256(path.read_bytes()).hexdigest()}


def write(name,value):
    path=OUT/name
    assert not path.exists(), "append-only finalization: " + name
    path.write_bytes(encode(value))
    return pin(path)


raw=json.loads((OUT/"hostile-guard-results.json").read_text())
semantic=[]
for row in raw:
    result=row.get("result",{})
    rejected=row["rejected"]
    abstained=(isinstance(result,dict) and result.get("status") in {"unresolved-input","unsupported-question"}
               and result.get("checker_calls")==0)
    assert rejected or abstained, row["id"]
    semantic.append({"id":row["id"],"exception_rejection":rejected,"guarded_abstention":abstained,
                     "construction_or_promotion_obtained":False,
                     "result_status":result.get("status") if isinstance(result,dict) else None,
                     "exact_guard_or_reason":row.get("message") or result.get("reason"),
                     "raw_evidence":pin(OUT/"hostile-guard-results.json")})
adjudication_ref=write("hostile-adjudication.json",{
    "schema":"Theory359BlindHostileGuardAdvisory-v1","automatic_promotions":0,
    "cases":semantic,"exception_rejections":sum(r["exception_rejection"] for r in semantic),
    "guarded_abstentions":sum(r["guarded_abstention"] for r in semantic),
    "construction_or_promotion_obtained":0,
    "scope":"exact schema/source-cast guard receipts; no mathematical promotion"})

sentinels=json.loads((OUT/"sentinel-results.json").read_text())
specs=json.loads((OUT/"client-slice.json").read_text())
for sentinel,spec in zip(sentinels,specs):
    sentinel["actual_initial_client_inputs_missing"]=[{"sort":sort,"actual_object_supplied":False,
        "guard_status":"client requirement only; native applicability untested"} for sort in spec["initial_interfaces"]]
    sentinel["native_effectivity_guard"]="a matching actual output must satisfy the exact discharge test; no observer or source-scoped witness is substituted"
    sentinel["native_functoriality_guard"]="retain the same-carrier variance/naturality specified in type_guards"
sentinel_ref=write("sentinel-results-v2.json",sentinels)
packet=deepcopy(json.loads((OUT/"blind-packet.json").read_text()))
packet["schema"]="Theory359BlindHaloAdvisoryPacket-v2"
packet["previous_raw_packet"]=pin(OUT/"blind-packet.json")
packet["evidence"] += [sentinel_ref,adjudication_ref]
packet["exception_rejections"]=17
packet["guarded_abstentions"]=2
packet["source_cast_or_schema_cases_preventing_construction"]=19
packet["hostile_rejections_note"]="The v1 hostile_rejections value17 counts raised exceptions. The other2 tests returned guarded unresolved/unsupported statuses and0checker calls. All19 prevented construction. Original raw receipts retained unchanged."
packet_ref=write("blind-packet-v2.json",packet)
text="""# Theory359 blind benchmark advisory packet

Pinned baseline: `09db66e9bae4a5b85c273765ee0b6c413738e806`. The pre-probe
`freeze.json` binds current backend358, exactly396native rules and408interfaces,
client registry v31, current atlas/grammar/source bytes, and the stated budget.

All four standing clients received a cheap blind pass: all15hard gates and
their four global output sorts were checked by exhaustive exact equality against
the frozen native interface and rule signatures. None matched. Each stable
client's type guards, forbidden relaxations, hostile controls, and normalized
residuals are retained byte-derived in `sentinel-results-v2.json`; the sixteen
initial client interface requirements have no supplied actual objects.

The19source-cast/schema hostiles prevented construction:17raised exact guard
errors, and2returned guarded unresolved/unsupported statuses with0checker calls.
The10current explicit native receiver ports each rejected the same source-only
payload schema. No historical positive constructor was replayed, no catalogue
object was supplied, and no literature query or source-card intake ran. All
original receipts are retained; the semantic interpretation is an append-only
supplement in `hostile-adjudication.json`.

These are computational interface and schema receipts, with automatic promotions
equal to0. They establish no broad impossibility, no absence from every atlas
lineage, and no mathematical discharge. Actual receiver-local inputs, an exact
target-matching producer, and the named full discharge certificates can reopen
any receipt. Shared missing-output syntax is not evidence for a common adapter.

The stable config/client files unavoidably contain inherited status metadata.
Those fields were frozen as bytes and were not used to choose probes or judge
their outcomes. No Theory359 scope/frontier, corpus, expected conclusion,
separate previous campaign conclusion packet, or prior positive input was read.
"""
(OUT/"README.md").write_text(text)
manifest_ref=write("blind-freeze-manifest-v2.json",{
    "schema":"Theory359BlindFreezeManifest-v2","packet":packet_ref,
    "previous_manifest":pin(OUT/"blind-freeze-manifest.json"),
    "artifacts":[pin(p) for p in sorted(OUT.iterdir()) if p.is_file()],
    "automatic_promotions":0,"append_only":True})
print(json.dumps({"packet":packet_ref,"manifest":manifest_ref},sort_keys=True))
