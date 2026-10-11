"""Pin selected primary spans after the final query batch; do not claim proofs."""
from pathlib import Path
import gzip,hashlib,json,datetime
R=Path.cwd();O=R/'campaign-code/theory375/analytic'
Q=json.load(gzip.open(O/'afterfeedback-search-v2.json.gz','rt'));cards={}
for q in Q['queries']:
 for lib in q['source_libraries']:
  for h in lib['matches']:
   c=h['card']
   if c['mechanism_id'].startswith('openai-math:'):cards[c['mechanism_id']]=c
rows=[]
for key,c in sorted(cards.items()):
 a=c['anchors'][0];p=R/a['path'];raw=p.read_bytes();assert hashlib.sha256(raw).hexdigest()==a['sha256'];ls=raw.decode().splitlines();lo=a['start_line'];hi=min(a['end_line'],lo+23)
 rows.append(dict(mechanism_id=key,card=c,primary_file=dict(path=a['path'],bytes=len(raw),sha256=a['sha256']),actual_read_start_line=lo,actual_read_end_line=hi,primary_lines=[dict(line=k,text=ls[k-1]) for k in range(lo,hi+1)],full_designated_source_proof_read=False,source_theorem_imported=False,receiver_guard='Inspect exact complex/projective, rational degree/coefficient and actual correspondence premises; no analytic state or original native map follows from a card.'))
 # Actual compact primary exposure is printed for the reader to inspect.
 print('\nPRIMARY '+key+' '+str(lo)+'-'+str(hi))
 print('\n'.join(str(k)+':'+ls[k-1] for k in range(lo,hi+1)))
extra=[]
for p,lo,hi,purpose in [(R/'../poly-assist/sources/arxiv/2609.28380/source/main.tex',303,323,'Full contact coefficient leading derivative convention; integrated residual remains conditional.'),(R/'../poly-assist/sources/arxiv/2610.01132/source/NC_Torus_Truncations.tex',855,880,'Actual Dirac/common-Lip theorem; no heat intertwiner.'),(R/'../poly-assist/sources/arxiv/2609.15902v1/source/main.tex',1481,1518,'Original centered corner endpoint access; no native access manufactured.')]:
 raw=p.read_bytes();ls=raw.decode().splitlines();extra.append(dict(primary_file=dict(path=str(p.relative_to(R)),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest()),actual_read_start_line=lo,actual_read_end_line=hi,purpose=purpose,primary_lines=[dict(line=k,text=ls[k-1]) for k in range(lo,hi+1)]));print('\nPRIMARY '+str(p)+' '+str(lo)+'-'+str(hi));print('\n'.join(str(k)+':'+ls[k-1] for k in range(lo,hi+1)))
obj=dict(schema='Theory375AnalyticPostFeedbackPrimaryExposure-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),after_query_packet=dict(path=str((O/'afterfeedback-search-v2.json.gz').relative_to(R)),sha256=hashlib.sha256((O/'afterfeedback-search-v2.json.gz').read_bytes()).hexdigest()),OAI_selected_primary_statement_prefixes=rows,literal_primary_selected_spans=extra,all_other_primary_occurrences_remain_unread_debt=True,automatic_promotions=0,native_ports=0)
(O/'postfeedback-primary-exposure-v1.json').write_text(json.dumps(obj,sort_keys=True,ensure_ascii=False,indent=2)+'\n')
