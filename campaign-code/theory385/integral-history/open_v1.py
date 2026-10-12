from pathlib import Path
import json,hashlib,datetime
D=Path(__file__).resolve().parent
pin=lambda p:dict(path=str(p),bytes=Path(p).stat().st_size,sha256=hashlib.sha256(Path(p).read_bytes()).hexdigest())
portfolio=json.load(open('campaign-code/theory384/root/successor-test-portfolio-v1.json'))
qs=[dict(id=t['id'],experiment=t['experiment'],guard=t['exact_current_guard'],hostile=t['cheapest_falsifier'],search_terms=t['id'].replace('-',' '))for t in portfolio['tests']if t['primary_lane']=='integral-history']
out=dict(schema='Theory385IntegralProspectiveFreeze-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),baseline='c8165ff56db26598f423b0965f8768276d168f59',questions=qs,planned_units=11,protected_implementation_units=5,automatic_promotions=0,inputs=[pin(p)for p in ['theory385-baseline.json','campaign-code/theory385/continuity-prep/generated/assignment-integral-history-v1.json','campaign-code/theory384/root/input-versions-v1.json','campaign-code/theory384/root/successor-test-portfolio-v1.json','campaign-code/theory384/integral-history/primary-seal-v1.json']])
p=D/'before-construction-question-freeze-v1.json'
if p.exists():raise SystemExit('immutable freeze already exists')
p.write_text(json.dumps(out,indent=2))
