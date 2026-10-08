from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[2]
def pin(p):return dict(path=p,sha256=sha256((R/p).read_bytes()).hexdigest())
q=json.loads((R/'theory357-conditioned-halo.json').read_text());m=dict(schema='Theory357HaloManifest-v1',parent='halo-deltas/theory356/manifest.json',campaign=357,automatic_promotions=0,all_four_clients_received_sentinel=True,blind_packet=pin('campaign-code/theory357/blind/sentinel-packet.json'),conditioned_packet=pin('theory357-conditioned-halo.json'),clients=q['clients'],native_standing_gates=15,native_standing_gate_discharges=0,all_guard_and_residual_digests_unchanged=True,main_agent_manual_adjudication_required=True,root_manual_review='theory357-main-integration.md',trajectory=pin('theory357-policy-lane.json'),source_mirrors_read_only=True,limits='bounded native/local partials, all four standing clients remain open; no source-global theorem promotion')
p=R/'halo-deltas/theory357/manifest.json';p.parent.mkdir(parents=True,exist_ok=True);p.write_text(json.dumps(m,sort_keys=True,indent=2)+'\n');print('four-client root halo manifest')
