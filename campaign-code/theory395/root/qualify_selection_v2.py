"""Append a narrowly scoped active-guard correction; preserve the old selection."""
from pathlib import Path
from hashlib import sha256
import json,copy
R=Path(__file__).resolve().parents[3];H='campaign-code/theory395/root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,j):
 b=(json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();t=R/p
 if t.exists():assert t.read_bytes()==b
 else:t.write_bytes(b)
old='Integral/right module versus field/left source assumptions remain explicit.'
new="Integral LEFT module versus the source's field/left-module coefficient assumptions remain explicit."
decision=read(H+'selected-clause-decisions-v1.json');q=decision['rows'][4];assert q['ordinal']==5 and q['guards'].count(old)==1
q['guards']=[new if g==old else g for g in q['guards']]
decision.update(schema='Theory395RootClauseDecisions-v2',previous_revision=pin(H+'selected-clause-decisions-v1.json'),typing_correction=pin(H+'selection-typing-correction-v1.md'))
freeze(H+'selected-clause-decisions-v2.json',decision)
selected=read(H+'selected-records-input-v1.json');original=copy.deepcopy(selected['records']);r=selected['records'][4];assert r['ordinal']==5 and r['guards'].count(old)==1
r['guards']=[new if g==old else g for g in r['guards']];r['evidence'].append(pin(H+'selection-typing-correction-v1.md'))
assert all(r==s for i,(r,s)in enumerate(zip(original,selected['records']))if i!=4)
selected.update(schema='Theory395RootSelectedRecords-v2',previous_revision=pin(H+'selected-records-input-v1.json'),typing_correction=pin(H+'selection-typing-correction-v1.md'),root_decisions=pin(H+'selected-clause-decisions-v2.json'))
freeze(H+'selected-records-input-v2.json',selected)
print('Selected74 v2: corrected one active handedness guard, preserved all other records and historical candidate evidence.')
