from pathlib import Path
import json,hashlib
D=Path(__file__).parent
rows=[]
for ns,p,statement in[
([7,37,55,56,61,75],'campaign-code/theory419/analytic/trace-augmented-cable-output-v2.json','Final cablev2 supersedes the early v1 energy example: actual unequal-length energy check and explicit faithful auxiliary state on the changed648trace completion. Original L2 receiver still lacks this trace data.'),
([40,44,56,63,72,75],'campaign-code/theory419/analytic/recorder-gem-join-output-v1.json','Actual completed quota-recorder12+12 prefixes now feed the Gamma and selection ports successfully. Vi/Xi prefixes retain the independently supplied source-disjointness/iid premise; no physical law or general countable recorder compilation follows.'),
([4,73,83],'campaign-code/theory419/root/proposed-records-v2.json','Final rootv2 records retain full120 induced rank120 module, original Q8 cocycles and Shapiro; same-rank8 action remains open. Root octic and NS/Prym scoped inputs take precedence over earlier missing clauses.')]:
 b=Path(p).read_bytes();rows.append(dict(consumer_test_ordinals=ns,actual_current_donor=dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest()),qualification=statement,duplicate_mathematical_credit=0,duplicate_source_credit=0,automatic_promotions=0))
(D/'current-donor-adoption-v1.json').write_text(json.dumps(dict(schema='Theory419IntegralFinalDonorAdoption-v1',rows=rows,older_evidence_is_preserved=True,current_clauses_take_precedence=True,automatic_promotions=0),indent=2)+'\n')
