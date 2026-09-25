"""Audit frozen new role packets, without replaying mathematical generators."""
import argparse,gzip,json,time
from collections import Counter
from datetime import datetime,timezone
from theory257_adjudication import ROOT,digest,file_sha,install,json_data
from theory257_role_kernels import SnapshotSources,require,sha
from theory258_bulk_native_memory import FACTORIES
from theory259_bulk_selection import selected,MANIFEST,RECORDS

PRIMARY="adjudication/theory259/bulk-role-review-v1.jsonl.gz"
TAIL="adjudication/theory259/bulk-tail-review-v1.jsonl.gz"
RESIDUAL="adjudication/theory259/bulk-residual-review-v1.jsonl.gz"
ADDRESS="adjudication/theory259/bulk-address-corrections-v1.json"
SUMMARIES=["adjudication/theory259/bulk-review-summary-v1.json",
           "adjudication/theory259/bulk-tail-summary-v1.json",
           "adjudication/theory259/bulk-residual-summary-v1.json"]
DOC="theory259-bulk-calibration-and-closure.md"


def data(path):return json.loads((ROOT/path).read_text())


def lines(path):
    opener=gzip.open if path.endswith(".gz") else open
    with opener(ROOT/path,"rt") as handle:return [json.loads(line) for line in handle]


def packets():
    source={r["record_id"]:r for r in selected()};result={};origin={}
    for path in (PRIMARY,TAIL,RESIDUAL):
        for row in lines(path):
            rid=row["record_id"];require(rid not in result,"duplicate reviewed record")
            p=source[rid]
            require(row["selected_payload"]==p["payload"] and row["payload_sha256"]==digest(p["payload"]),"selected payload not preserved")
            require(row["mathematical_claim_verified"] is False and row["fresh_mathematical_result"] is False and row["automatic_promotions"]==0,"authority broadened")
            require(row["review_complete"] is True and row["main_adjudication_status"]=="pending","advisory completion changed")
            result[rid]=row;origin[rid]=path
    require(len(result)==27940,"bulk plus residual denominator changed")
    require({rid for rid in source if rid not in result}=={rid for rid,r in source.items() if r["collection"]=="coordinates"},"unallocated source-role gap")
    for row in data(ADDRESS)["records"]:
        rid=row["record_id"];require(result[rid]["disposition"]==row["disposition"]=="reviewed-role-rejection","identity correction does not refine prior rejection")
        require(row["selected_payload"]==source[rid]["payload"] and row["payload_sha256"]==source[rid]["payload_sha256"],"identity correction changed payload")
        result[rid]=row;origin[rid]=ADDRESS
    return source,result,origin


def audit():
    start=time.monotonic();clock=datetime.now(timezone.utc).isoformat()
    source,rows,origin=packets();summaries=[data(p) for p in SUMMARIES]
    pins={}
    for summary in [*summaries,data(ADDRESS)]:
        for field in ("source_pins","code_pins","argument_pins"):
            for path,pin in summary.get(field,{}).items():
                require(path not in pins or pins[path]==pin,"frozen source pin disagreement")
                pins[path]=pin
    # Stream byte checks rather than retaining tens of thousands of source files.
    reader=SnapshotSources()
    for path,pin in pins.items():require(sha(reader._read(path))==pin,f"frozen source changed: {path}")
    primary=summaries[0];strict=[r for r in rows.values() if r.get("theory259_review_stage")=="StrictMemory"]
    require(len(strict)==2177,"strict source-role count changed")
    factories={};native_refs={}
    for prefix,(stem,pin) in FACTORIES.items():
        path=f"apoly/{stem}.py";require(pins[path]==pin==file_sha(ROOT/path),"factory pin changed")
        subset=[r for r in strict if r["record_id"].split("-")[0]==prefix]
        record=primary["strict_emitters"][prefix];require(record["errors"]==[],"strict factory had unresolved dependencies")
        direct=0
        for row in subset:
            claim=row["retained_claim"];require(digest(claim["native_record"])==row["payload_sha256"],"strict native payload differs")
            contexts=claim["native_loop_operands"];require(isinstance(contexts,list),"missing native contexts")
            for ctx in contexts:
                require({"source_expression","ordinal_zero_based","target","value"}<=ctx.keys(),"native operand context truncated")
                require(type(ctx["ordinal_zero_based"]) is int and ctx["ordinal_zero_based"]>=0,"invalid native operand ordinal")
            direct+=not contexts
            require(any(ref["path"]==path and ref["sha256"]==pin and type(ref.get("line")) is int for ref in row["support_sources"]),"native emitter site missing")
            for ref in row["support_sources"]:
                if ref.get("role")=="native-input-of-publication-fragment":native_refs[ref["path"]]=ref["sha256"]
        factories[prefix]={"selected":len(subset),"direct_declarations":direct,"indexed_operand_records":len(subset)-direct,
                           "native_factory_emitted":record["emitted"],"unsupported_fragment_errors":0,"source":path,"sha256":pin}
    for path,pin in native_refs.items():require(pins[path]==pin,"native input pin absent")
    indirect=["apoly/relative_composition_grammar.py","apoly/residual_relift_reflection_grammar.py"]
    require(all(path in pins for path in indirect),"indirect reader pin absent")
    artifacts={p:file_sha(ROOT/p) for p in (MANIFEST,RECORDS,PRIMARY,TAIL,RESIDUAL,ADDRESS,*SUMMARIES)}
    common={"selection_manifest_sha256":file_sha(ROOT/MANIFEST),"artifacts":artifacts,
            "started_utc":clock,"finished_utc":datetime.now(timezone.utc).isoformat(),"script_elapsed_seconds":time.monotonic()-start,
            "source_pins_checked":len(pins),"source_pin_union_sha256":digest(pins),"all_source_pins_unchanged":True,
            "automatic_promotions":0,"mathematical_claims_verified":0,"fresh_mathematical_results":0,
            "main_adjudication_status":"pending","code_sha256":file_sha(ROOT/"apoly/theory259_bulk_finalize.py"),"argument_sha256":file_sha(ROOT/DOC)}
    strict_receipt={**common,"schema":"Theory259-native-strict-projection-audit-v1","selected":2177,"factories":factories,
        "native_input_pins":native_refs,"all_selected_payloads_preserved":True,"all_native_operand_contexts_preserved":True,
        "strict_emitter_used_from_outset":True,"proof_kind":"finite archival source projection only; not the emitted witness's mathematical theorem",
        "frozen_primary_code_pins":primary["code_pins"],"indirect_executable_reader_pins":{p:pins[p] for p in indirect},
        "historical_mathematical_generators_replayed":False,"native_emitters_reexecuted_by_this_audit":False}
    partition={**common,"schema":"Theory259-bulk-final-partition-v1","selected":27987,"nonobserver_review_complete":27440,
        "residual_review_complete":500,"coordinates_separate_lane":47,"nonobserver_unresolved":0,"residual_unresolved":0,
        "source_identity_rejections":4,"role_supported_without_rejection":27936,"reviewed_records_in_this_lane":27940,
        "by_collection":dict(Counter(r["collection"] for r in rows.values())),
        "by_disposition":dict(Counter(r.get("disposition") or r.get("kernel_id") for r in rows.values())),
        "overrides_are_not_additional_records":True,"interpretation":"complete source-role adjudication includes four well-understood source-address rejections; none is a theorem refutation"}
    install("adjudication/theory259/bulk-native-strict-audit-v1.json",json_data(strict_receipt))
    install("adjudication/theory259/bulk-final-partition-v1.json",json_data(partition))
    print(json.dumps({k:v for k,v in partition.items() if k not in ("artifacts","by_disposition")},indent=2))


def calibration(coordinates=None):
    start=time.monotonic();clock=datetime.now(timezone.utc).isoformat();source,rows,origin=packets()
    if coordinates:
        for row in lines(coordinates):
            rid=row["record_id"];require(rid not in rows and source[rid]["collection"]=="coordinates","coordinate allocation overlaps")
            require(row["payload_sha256"]==source[rid]["payload_sha256"],"coordinate selected payload changed")
            rows[rid]=row;origin[rid]=coordinates
    ids=data(MANIFEST)["calibration_ids"];cards=[]
    for rid in ids:
        selected_row=source[rid]
        if rid not in rows:
            cards.append({"record_id":rid,"collection":selected_row["collection"],"stratum":selected_row["stratum"],
                "payload_sha256":selected_row["payload_sha256"],"disposition":"pending-separate-coordinate-source-interpretation",
                "review_complete":False,"mathematical_claim_verified":False,"automatic_promotions":0})
            continue
        row=rows[rid];path=origin[rid]
        cards.append({"record_id":rid,"collection":selected_row["collection"],"stratum":selected_row["stratum"],
            "payload_sha256":selected_row["payload_sha256"],"selected_payload":selected_row["payload"],
            "review_complete":row.get("review_complete",row.get("semantic_review_complete",False)),
            "packet":path,"packet_sha256":file_sha(ROOT/path),"kernel_id":row.get("kernel_id"),
            "disposition":row.get("disposition",row.get("kernel_id")),"record_role_verified":row.get("record_role_verified"),
            "source_ref":row.get("source_ref"),"retained_claim":row.get("retained_claim",row.get("reviewed_claim",row.get("retained_claim_fields"))),
            "retained_debt":row.get("retained_debt",row.get("remaining_debt")),"mathematical_claim_verified":False,
            "fresh_mathematical_result":False,"automatic_promotions":0,"main_adjudication_status":"pending"})
    complete=sum(c["review_complete"] for c in cards);require(len(cards)==208,"calibration allocation changed")
    require(complete==(208 if coordinates else 192),"unexpected calibration completion")
    out={"schema":"Theory259-source-role-calibration-v1","selection_manifest_sha256":file_sha(ROOT/MANIFEST),
        "selected":208,"source_roles_complete":complete,"pending_coordinate_roles":208-complete,
        "by_collection":dict(Counter(c["collection"] for c in cards)),"by_disposition":dict(Counter(c["disposition"] for c in cards)),
        "records":cards,"automatic_promotions":0,"mathematical_claims_verified":0,"independent_mathematical_proofs":0,
        "statistical_unit":"selected archival record; companion records may share a source family and proof",
        "calibration_scope":"prospectively selected nested role-calibration cards; no independent blind mathematical reproof or acceptance-rate estimator",
        "started_utc":clock,"finished_utc":datetime.now(timezone.utc).isoformat(),"script_elapsed_seconds":time.monotonic()-start,
        "code_sha256":file_sha(ROOT/"apoly/theory259_bulk_finalize.py"),"argument_sha256":file_sha(ROOT/DOC)}
    suffix="v1" if coordinates else "partial-v1"
    path=f"adjudication/theory259/bulk-calibration-{suffix}.json";install(path,json_data(out))
    print(json.dumps({"path":path,"sha256":file_sha(ROOT/path),"source_roles_complete":complete,"by_disposition":out["by_disposition"]},indent=2))


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--calibration",action="store_true");parser.add_argument("--coordinates")
    args=parser.parse_args();calibration(args.coordinates) if args.calibration else audit()
