#!/usr/bin/env python3
"""Freeze a source-led surprise question before receiver-local calculation."""
from pathlib import Path
import hashlib,json,datetime,gzip
ROOT=Path(__file__).resolve().parents[3]
OUT=ROOT/'campaign-code/theory366/recurrent'
def sha(b): return hashlib.sha256(b).hexdigest()
def pin(p):
 p=Path(p);p=p if p.is_absolute() else ROOT/p;b=p.read_bytes();return {'path':str(p.relative_to(ROOT)) if p.is_relative_to(ROOT) else str(p),'sha256':sha(b),'bytes':len(b)}
def write(n,d):
 p=OUT/n
 if p.exists(): raise FileExistsError(p)
 p.write_text(json.dumps(d,indent=2,sort_keys=True)+'\n');return pin(p)
source=ROOT/'../poly-assist/sources/arxiv/2610.00289/source/main.tex'
lines=source.read_text().splitlines(keepends=True)
spans=[]
for a,b,label in [(738,817,'SNC nearby fibre and proper modification'),(891,942,'Euler Hodge realization boundary'),(1256,1339,'rational compactification independence')]:
 name=f'2610.00289-{a}-{b}.tex';p=OUT/name;p.write_text(''.join(lines[a-1:b]));spans.append({'start_line':a,'end_line':b,'role':label,'primary':pin(source),'excerpt':pin(p)})
raw=ROOT/'campaign-code/theory366/discovery-prep/runs/prospective-v1/queries/cp-test/CP2.json.gz'
d=json.load(gzip.open(raw,'rt'))
card=next(m for lib in d['actual_query']['literature_candidates']['libraries'] for m in lib['mechanisms']['matches'] if m.get('paper_id')=='2610.00289')
write('surprise-question-proposal-freeze-v1.json',{'schema':'Theory366SourceLedSurpriseFreeze-v1','created_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'role':'fresh cross-paper skeptical reader','actual_source_branch':pin(raw),'original_frozen_source_query':d['frozen_proposal'],'retrieved_card':card,'selected_primary':pin(source),'selected_spans':spans,'blind_freeze':pin('campaign-code/theory366/blind/freeze-manifest-v1.json'),'changed_receiver':pin('campaign-code/theory366/geometry/CM7-nodal-comparison-proof-v1.md'),'question':'Does the full motivic nearby invariant of the actual CM7 nodal blowup agree with the retained smooth carrier, and does the raw central fibre give the same invariant?','proposal':'Use the recalled ordinary-zero SNC formula on the two multiplicity-one components C7 and P1 at one point; compare their scissor classes and Hodge Euler realizations. Do not substitute the at-infinity compactification theorem for the local-zero receiver.','proposed_guards':['smooth regular total space of one-parameter B, reduced SNC central fibre, characteristic zero','two multiplicity-one components; Kummer covers trivial','push to absolute Grothendieck ring, not equality of relative classes over B0','Hodge Euler realization is not a degreewise integral comparison or cycle producer','triplebase total space may be singular and does not meet the recalled smooth-Y premise directly'],'constructors_executed_before_this_freeze':0,'source_primaries_read_before_freeze':True,'math_adjudication':'pending root only','automatic_promotions':0})
print('Frozen fresh actual-source question/proposal; no calculation or promotion yet.')
