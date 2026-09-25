"""Read-only observer allocation and source-support inventory, not review."""
from collections import Counter
import json
from theory257_adjudication import ROOT, file_sha, install, json_data
from theory260_bulk_selection import selected, MANIFEST


def run():
    rows=[r for r in selected() if r["collection"] in ("coordinates","residual_signatures")]
    path="adjudication/theory260/bulk-observer-allocation-v1.json"
    packet={"schema":"Theory260-observer-allocation-v1","records":rows,
        "counts":dict(Counter(r["collection"] for r in rows)),
        "selection_manifest_sha256":file_sha(ROOT/MANIFEST),
        "coordinate_source_paths":sorted({r["payload"]["provenance"]["path"] for r in rows if r["collection"]=="coordinates"}),
        "authority":"allocation and exact frozen payloads only; interpretation unreviewed",
        "automatic_promotions":0}
    install(path,json_data(packet))
    print(json.dumps({"path":path,"counts":packet["counts"],"sha256":file_sha(ROOT/path)},indent=2))


if __name__=="__main__":run()

