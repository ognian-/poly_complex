"""Four explicit source-identity rejections; no theorem refutation inferred."""
import gzip,json,re
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory257_role_kernels import SnapshotSources,require
from theory259_bulk_selection import selected

CASES={"P13492":(10619,"172.171",10607,"172.159"),
       "t182-work-12797":(12797,"182.13",12959,"182.175"),
       "t187-e-work-14110":(14110,"187.46",14274,"187.210"),
       "T187-ROUTE-WORK-14174":(14174,"187.110",14276,"187.212")}


def addressed(s,work,claim):
    path=f"work-{work}.md";text=s.text(path)
    require(re.search(rf"^# Work {work}\b",text),"wrong Work header")
    require(re.findall(r"\bClaim (\d+\.\d+)\b",text)==[claim],"ambiguous/wrong Work claim")
    links=re.findall(r"\((evidence/[^)]+\.json)\)",text)
    require(len(links)==1,"ambiguous addressed receipt link")
    return path,links[0]


def run():
    s=SnapshotSources();byid={r["record_id"]:r for r in selected()};out=[]
    prior="adjudication/theory259/bulk-role-review-v1.jsonl.gz"
    previous={r["record_id"]:r for r in map(json.loads,gzip.open(ROOT/prior,"rt")) if r["record_id"] in CASES}
    for rid,(oldwork,oldclaim,newwork,newclaim) in CASES.items():
        row=byid[rid];p,ref=s.selected_occurrence(row)
        oldpath,oldlink=addressed(s,oldwork,oldclaim);newpath,newlink=addressed(s,newwork,newclaim)
        evidence=p.get("evidence") or oldlink;receipt=s.data(evidence)
        require(receipt["work"]==newwork and receipt["claim"]==newclaim and evidence==newlink,"receipt mismatch absent")
        require(oldwork!=newwork,"not a contradictory identity")
        if p.get("work") is not None:require(p["work"]==oldwork,"selected declared Work differs")
        if "works" in p:require(oldwork in p["works"],"selected route Work absent")
        doc=receipt["document"];require(f"Claim {newclaim}." in s.text(doc),"receipt document claim absent")
        require(previous[rid]["disposition"]=="reviewed-role-rejection","prior rejection unavailable")
        refs=[s.ref(path) for path in dict.fromkeys((oldpath,oldlink,evidence,newpath,doc))]
        out.append({"record_id":rid,"collection":row["collection"],"stratum":row["stratum"],
            "payload_sha256":row["payload_sha256"],"selected_payload":p,"source_ref":ref,"support_sources":refs,
            "supersedes_fields_of":prior,"prior_packet_sha256":file_sha(ROOT/prior),
            "disposition":"reviewed-role-rejection","detailed_disposition":"source-identity-rejection-with-exact-addressed-Work",
            "record_role_verified":False,"review_complete":True,"mathematical_claim_verified":False,
            "fresh_mathematical_result":False,"automatic_promotions":0,"main_adjudication_status":"pending",
            "retained_claim":{"addressed_work":oldwork,"addressed_claim":oldclaim,"addressed_receipt_link":oldlink,
                "addressed_work_links_selected_receipt":oldlink==evidence,"actual_receipt_work":newwork,
                "actual_receipt_claim":newclaim,"receipt_identity_compatible":False,
                "correct_address_for_current_receipt":newpath,"current_receipt_document":doc,
                "underlying_mathematical_theorem_disproved":False},
            "retained_debt":["The selected record cannot bind its stated Work to this different current receipt identity.",
                "Repair with exact historical source bytes or append-only corrected addresses; preserve both old claims and proof alternatives.",
                "This source-address rejection neither disproves nor reproves either mathematical theorem."]})
    require(all(s.verify_unchanged().values()),"address sources changed")
    path="adjudication/theory259/bulk-address-corrections-v1.json"
    install(path,json_data({"schema":"Theory259-explicit-address-rejections-v1","records":out,"source_pins":s.pins,
        "automatic_promotions":0,"mathematical_claims_verified":0,"code_sha256":file_sha(ROOT/"apoly/theory259_bulk_addresses.py")}))
    print(json.dumps({"corrected_source_identity_rejections":len(out),"path":path,"sha256":file_sha(ROOT/path)}))


if __name__=="__main__":run()
