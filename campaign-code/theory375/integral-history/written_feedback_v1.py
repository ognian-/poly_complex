"""Late, read-only written383 feedback arm. Never a native Source constructor."""
from pathlib import Path
import datetime,hashlib,json,sys,runpy
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT))
ReviewedFrontier=runpy.run_path(str(ROOT/'apoly/reviewed_frontier_search.py'))['ReviewedFrontier']

def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),sha256=hashlib.sha256(b).hexdigest(),bytes=len(b))
def now():return datetime.datetime.now(datetime.timezone.utc).isoformat()
queries=[('prior-native-power','t374-native-signed-Laurent-four-extension'),('prior-selector-law','t374-integral-period-selector-and-retained-orbit'),('power-selector-loss','scalar n3 cochain pullback 27 integral selector orbit one image compact period 27 retained choice fibre'),('positive-face-rigidity','positive uniform-tracial324face Markov operator all81puncture periods signed incidence identity')]
freeze=dict(schema='Theory375IntegralWrittenAfterFeedbackQuestionFreeze-v1',utc=now(),queries=queries,chronology='After native power, period rigidity, entropy, literal role tests and changed cochain producer. This is late feedback, not initial exposure.',input_feedback=[pin(OUT/n)for n in ('native-power-selector-feedback-v1.json','after-feedback-search-receipt-v1.json')],config=pin(ROOT/'search-current.json'),implementation=pin(ROOT/'apoly/reviewed_frontier_search.py'),Source_instances=0,native_checker_calls=0,automatic_promotions=0)
p=OUT/'written-after-feedback-question-freeze-v1.json';assert not p.exists();p.write_text(json.dumps(freeze,sort_keys=True,indent=2)+'\n')
owner=ReviewedFrontier(json.loads((ROOT/'search-current.json').read_text()))
try:
 info=owner.info(); results=[dict(id=i,query_utc=now(),result=owner.query(q,4))for i,q in queries];owner.verify()
finally:owner.close()
result=dict(schema='Theory375IntegralWrittenAfterFeedbackQueries-v1',utc=now(),freeze=pin(p),info=info,queries=results,guard_feedback='Literal reviewed records are bounded written evidence. No selected row supplies a native receiver constructor; exact native proofs remain local. Exact-address matches retain prior374 as input only.',Source_instances=0,native_checker_calls=0,atlas_mutations=0,automatic_promotions=0)
p=OUT/'written-after-feedback-complete-v1.json';assert not p.exists();p.write_text(json.dumps(result,sort_keys=True,indent=2)+'\n')
print(json.dumps(dict(records=info['records'],queries=[dict(id=r['id'],eligible=r['result']['eligible_records'],display=[m['id']for m in r['result']['matches']])for r in results],Source_instances=0)))
