"""Exact addressed-Work overrides for two inherited null/mismatch readings."""
import gzip,json,re
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory257_role_kernels import SnapshotSources,require
from theory258_bulk_selection import selected

CASES={"T182-ROUTE-WORK-12854":(12854,"182.70",13014,"182.230"),
       "t187-work-14174":(14174,"187.110",14276,"187.212")}


def addressed_claim(text,work,evidence):
    require(re.search(rf"^# Work {work}(?:\D|$)",text),"addressed Work header differs")
    require(f"({evidence})" in text,"addressed Work lacks exact receipt link")
    hits=re.findall(r"\bClaim (\d+\.\d+)\b",text)
    require(len(hits)==1,"addressed Work claim ambiguous")
    return hits[0]


def run():
    s=SnapshotSources(); rows={r["record_id"]:r for r in selected()}; out=[]
    prior="adjudication/theory258/bulk-role-review-v1.jsonl.gz"
    previous={r["record_id"]:r for r in map(json.loads,gzip.open(ROOT/prior,"rt")) if r["record_id"] in CASES}
    for rid,(oldwork,oldclaim,newwork,newclaim) in CASES.items():
        row=rows[rid];p,ref=s.selected_occurrence(row)
        # The node itself lacks evidence; read the exact addressed Work link.
        oldpath=f"work-{oldwork}.md";text=s.text(oldpath)
        evidence=p.get("evidence")
        if evidence is None:
            links=re.findall(r"\((evidence/[^)]+\.json)\)",text)
            require(len(links)==1,"addressed Work receipt ambiguous");evidence=links[0]
        actual=s.data(evidence)
        require(addressed_claim(text,oldwork,evidence)==oldclaim,"old claim changed")
        require(actual["work"]==newwork and actual["claim"]==newclaim and oldwork!=newwork,"actual receipt mismatch absent")
        repair=f"work-{newwork}.md"
        require(addressed_claim(s.text(repair),newwork,evidence)==newclaim,"current repair Work inconsistent")
        document=actual["document"];require(f"Claim {newclaim}." in s.text(document),"current repair document claim differs")
        require(previous[rid]["disposition"]=="reviewed-role-rejection","prior rejection unavailable")
        out.append({"record_id":rid,"collection":row["collection"],"stratum":row["stratum"],"payload_sha256":row["payload_sha256"],
                    "supersedes_fields_of":prior,"prior_packet_sha256":file_sha(ROOT/prior),"source_ref":ref,
                    "support_sources":[s.ref(x) for x in (oldpath,evidence,repair,document)],
                    "disposition":"reviewed-role-rejection-address-identity-corrected","review_complete":True,
                    "record_role_verified":False,"mathematical_claim_verified":False,"fresh_mathematical_result":False,
                    "automatic_promotions":0,"main_adjudication_status":"pending",
                    "retained_claim":{"addressed_work":oldwork,"addressed_claim":oldclaim,"addressed_work_links_receipt":True,
                                      "actual_receipt_work":newwork,"actual_receipt_claim":newclaim,"receipt_identity_compatible":False,
                                      "current_repair_work":repair,"current_repair_document":document,"current_repair_receipt":evidence,
                                      "underlying_mathematical_theorem_disproved":False},
                    "retained_debt":["Reject using the current overwritten receipt as identity-compatible proof of the old addressed Work.",
                                     "Current repair addresses are valid source entry points only; this packet does not reprove either theorem.",
                                     "Reopen with exact historical pinned evidence for the old Work/claim or an append-only corrected address; never rewrite the frozen row."]})
    require(all(s.verify_unchanged().values()),"address sources changed")
    packet={"schema":"Theory258-address-identity-corrections-v1","records":out,"source_pins":s.pins,
            "automatic_promotions":0,"fresh_mathematical_results":0,"code_sha256":file_sha(ROOT/"apoly/theory258_bulk_address_corrections.py")}
    install("adjudication/theory258/bulk-address-corrections-v1.json",json_data(packet))
    print(json.dumps({"corrected_records":list(CASES),"source_pins":len(s.pins),"new_theorem_disproofs":0}))

if __name__=="__main__":run()
