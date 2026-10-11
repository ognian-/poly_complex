"""Independent source, schema, dependency and finite-resource advisory audit."""
import hashlib
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[3]
HERE = Path(__file__).resolve().parent
def pin(path):
    path = Path(path)
    path = path if path.is_absolute() else ROOT / path
    raw = path.read_bytes()
    return dict(path=str(path.relative_to(ROOT)), bytes=len(raw), sha256=hashlib.sha256(raw).hexdigest())

rows = json.loads((HERE / "case-freeze-v1.json").read_text())["families"]
limits = {
 "CM11-Tate-weight": "Actual primes23,67; copies1..8; ten integer multiplicities0..copies; even degree; fixed cyclotomic degree10. Public byte/time cap required.",
 "toric-response-Floer": "1..6 factors, exact rational input components at most512bits and strings at most200characters; interior levels; retained ordered sign holonomies; fixed24disc maximum. Public byte/time cap required.",
 "integral-cubical-power-homotopy": "Original81/324/486/324 cubical cells; power1..4; product degree<=3; character0..15; sparse unique addresses; coefficients at most10^9; internal200000byte cap.",
 "EML-real-Henon-recorder": "2 ordered exact rationals, each512inputbits; coefficient magnitude1..32; steps0..12; orbit budget64..20000bits; separately1million derivedbits and16million outputbytes; internal10000inputbytes.",
 "integral-exterior-power-resolution": "Variables1..3; requested degrees1..5, next differential included; power-4..4; largest degree6 rank224 integer system; internal10000inputbytes.",
 "fixed-bit-rational-Gamma": "1..1024 components; 2048total factors; bits64..2048; max256attempts; bounded labels;512bit rational literals; adaptive directed arithmetic has external timeout guard. Public byte cap must exceed121088byte advertised512component fixture.",
 "retained-integer-Gamma-bridge": "2..64 shapes; positive integer shape sum<=4096; bits8..256; bounded512bit rational total; bounded labels. Public byte/time cap required.",
 "retained-filtered-homotopy-lift": "Prime<=65521; lower exponent1..11; at most5degrees/rank6; at most64homotopy unknowns,256base equations plus at most64filtration rows;256bit integer entries; internal1million inputbytes.",
 "integer-presented-padic-lift": "Prime<=65521; at most128rows/64columns;256bit entries; valuation and retained exponent0..12; finite Smith normal form; internal1million inputbytes."
}
audit = []
for row in rows:
    deps = []
    if row["id"] == "CM11-Tate-weight":
        deps.append("campaign-code/theory379/geometry/cm11-frobenius-fatness-v1.json")
    if row["environment"] == "sage":
        deps.extend(["campaign-code/theory361/run-python.sh", "campaign-code/theory358/run-python.sh"])
    assert pin(row["implementation"]["path"]) == row["implementation"]
    audit.append(dict(service=row["id"], implementation=row["implementation"], input_schema=row["input_schema"],
        environment=row["environment"], required_repository_dependencies=[pin(p) for p in deps], resource_review=limits[row["id"]],
        source_read_only_inspection="Reads supplied input and, for CM11, the pinned predecessor arithmetic JSON; no atlas, registry or authoritative write operation",
        authority="Separately callable bounded checked instance; no native source or automatic promotion"))
out = dict(schema="Theory380IndependentWrapperReview-v1", status="PASS-SOURCE-INSPECTION-PUBLIC-EXECUTION-PENDING",
    case_freeze=pin(HERE / "case-freeze-v1.json"), services=audit,
    dispatcher=pin("apoly/checked_source_service.py"),
    dispatcher_boundary="Checks root admission and all repository pins, freezes actual child input bytes, enforces external byte/time limits, verifies successful output schema and promotion field, rereads policy after execution",
    rejected_output_schema="Dispatcher permits guard-rejected exit2 payload without output schema; retained lift/padic guard branches use this public contract",
    extra_input_fields="CM11/toric require the exact advertised schema value but tolerate additional object keys; no downstream interpretation of those keys is claimed",
    output_resource_scope="Programs are reviewed finite instances, not a security sandbox; public dispatcher captures output without a separate global output-byte cap",
    arithmetic_environment="Python standard libraries or Sage, with launcher pins; root environment receipts identify installed arithmetic libraries",
    native_files=[pin(p) for p in ["apoly/checked_source_service.py", "apoly/policy_bound_search.py", "apoly/theory368_search.py"]],
    automatic_promotions=0, authoritative_edits=0)
path=HERE / "wrapper-review-v1.json"
assert not path.exists()
path.write_text(json.dumps(out,indent=2,sort_keys=True)+"\n")
print(json.dumps(dict(status=out["status"],services=len(audit))))
