from pathlib import Path
import json,hashlib,datetime
D=Path(__file__).parent
p=Path('../poly-assist/sources/arxiv/2610.01948/source/2026-10-01_Invertible_sums_arXiv.tex');b=p.read_bytes()
z=dict(schema='Theory424ProspectiveProjectorSourceChoice-v1',frozen_at=datetime.datetime.now(datetime.timezone.utc).isoformat(),source=dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest()),anchors='Lemma existenceGXY, lines228-284',changed_receiver='Actual integral Q8 rank8 now has an explicit equivariant retraction, unlike the inherited merely independently saturated two blocks. Test the source complementary-projector identities and augmented inverse on this actual module, with changed retained summand and hostile nonprimitive image.',previous_discovery_disclosed='Q8 retraction and central effective formula already discovered before this source-adapter choice; source is not their claimed origin.',automatic_promotions=0)
(D/'source-choice-q8-projectors-v1.json').write_text(json.dumps(z,indent=2)+'\n')
