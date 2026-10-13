"""Explicitly adjudicated current-only repairs; immutable earlier evidence remains."""
from pathlib import Path
from hashlib import sha256
import json,copy
R=Path(__file__).resolve().parents[3];D='campaign-code/theory396/';H=D+'root/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def freeze(p,j):
 b=(json.dumps(j,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();q=R/p
 if q.exists():assert q.read_bytes()==b
 else:q.write_bytes(b)
src=H+'selected-records-input-v3.json';inv=D+'admission-review/required-corrections-v1.json';authority=pin(H+'current-guard-adjudication-v1.md')
sel=read(src);old=copy.deepcopy(sel['records']);inventory=read(inv);assert inventory['input']==pin(src)
changes={}
for q in inventory['corrections']:
 r=sel['records'][q['record_ordinal']-1]
 assert r['id']==q['record_id']and old[r['ordinal']-1]['guards'][q['guard_index']]==q['old_guard']
 changes.setdefault(r['ordinal'],{})[q['old_guard']]=q['proposed_current_guard']
for n,m in changes.items():
 r=sel['records'][n-1];r['historical_superseded_active_guards']=[dict(old=k,current=v,authority=authority)for k,v in m.items()]
 r['guards']=[m.get(g,g)for g in r['guards']]
 for field in ['remaining_operand','next_exact_test']:
  for a,b in m.items():r[field]=r[field].replace(a,b)
 r['evidence'] += [authority,pin(inv),pin(D+'admission-review/advisory-packet-v1.json')]
r=sel['records'][12]
r['next_exact_test']='Investigate other positive three-scale branches outside the800 saved boxes, or a richer family, matching the fifth residue and an independent regular Mellin point with positivity, normalization, maximal strip and all pole multiplicities checked.'
r=sel['records'][32]
r['historical_superseded_active_guards']=[dict(old=r['guards'][i],authority=authority)for i in [4,5]]
r['guards'][4]='The original20-parameter extension block and the actual512-by20 Picard mixed family are completed inputs. Mixed Atiyah products involving S/graded-piece deformations and the three normal lifts remain.'
r['guards'][5]='Use the integrated B-Picard block while computing rational normal lifts and mixed S/graded-piece obstructions; these do not determine the original full-p source.'
r['evidence'] += [authority,pin(inv),pin(D+'admission-review/advisory-packet-v1.json')]
r=sel['records'][71]
r['remaining_operand']='Consume the actual translation graph projectors, invariant-metric-and-weight closed-domain reduction, graded image ranks and sign/cup/mark losses. Compare the specified original Work2/physical metric and state; construct coherent conditional updates in every degree with retained literal marks, integral lattice index and a cup correction. The failed prescribed DPP update does not exclude all updates, and the full85-mark obligation remains.'
r['next_exact_test']=r['remaining_operand']
r=sel['records'][73]
r['remaining_operand']='Use the strict actual expectation checker, completed720-order classification and finite M81 geometric module as inputs to an original infinite geometric/recorder representation and closed-form/core comparison. General prefix embeddings and full35-endpoint/875-start/four-colour graph/Cstar obligations remain. Extend the known hostile memory-mode calculation to other noncommuting orders and actual PF weights; source noise centering and independence need separate producers.'
r['next_exact_test']=r['remaining_operand']
affected=set(changes)|{33}
for r in sel['records']:
 if r['ordinal']in affected:
  # A complete old residual is historical if a more precise current one replaced it.
  prior=old[r['ordinal']-1]
  if prior['remaining_operand']!=r['remaining_operand']:
   r['historical_superseded_remaining_operand']=prior['remaining_operand']
   r['guards']=[g for g in r['guards']if g!=prior['remaining_operand']]
  r['guards']=list(dict.fromkeys(r['guards']+[r['remaining_operand']]))
  r['current_guard_adjudication']=authority
for n,m in changes.items():assert not(set(sel['records'][n-1]['guards'])&set(m))
assert all(a==b for a,b in zip(old,sel['records'])if a['ordinal']not in affected)
dec=read(H+'selected-clause-decisions-v3.json')
for row in dec['rows']:
 if row['ordinal']in affected:
  r=sel['records'][row['ordinal']-1]
  for k in ['statement','remaining_operand','next_exact_test','guards']:row[k]=r[k]
  row['current_guard_adjudication']=authority
dec.update(schema='Theory396RootClauseDecisions-v4',previous_revision=pin(H+'selected-clause-decisions-v3.json'),current_guard_adjudication=authority)
freeze(H+'selected-clause-decisions-v4.json',dec)
sel.update(schema='Theory396RootSelectedRecords-v4',previous_revision=pin(src),current_guard_adjudication=authority,root_decisions=pin(H+'selected-clause-decisions-v4.json'))
freeze(H+'selected-records-input-v4.json',sel)
print('Repaired18 active guards in9 records plus Picard precision;74 records and all historical evidence retained.')
