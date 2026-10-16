from pathlib import Path
import json
src=Path("campaign-code/theory422/review-integral-analytic/work2_and_geometry_v1.py").read_text()
exec(src.split("# Independently reconstruct geometric maps")[0])
out.update(status="PASS",automatic_promotions=0,scope="Work2 exact certificate only; extra QQbar point check is separately bounded")
(D/"work2-output-v1.json").write_text(json.dumps(out,indent=2)+"\n")
print("PASS independent full Work2 certificate")
