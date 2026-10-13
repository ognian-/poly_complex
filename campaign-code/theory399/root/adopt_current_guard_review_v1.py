"""Root's final current-guard adoption; all prior input versions remain immutable."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[3];D=R/'campaign-code/theory399';H=D/'root'
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
a=D/'publication-support-followup/all-current-fields-audit-v1.json';review=json.loads(a.read_text());prev=H/'selected-records-input-v3.json';assert review['selected']==pin(prev);s=json.loads(prev.read_text());by={r['ordinal']:r for r in s['records']}
assert len(review['proposed_changes'])==14 and review['records_compared']==75
for c in review['proposed_changes']:
 r=by[c['ordinal']];assert r['id']==c['record_id']
 if c['field'].startswith('guards/'):
  i=int(c['field'].split('/')[1]);assert r['guards'][i]==c['before'];r['guards'][i]=c['proposed']
 else:
  assert c['field']=='statement' and r['statement']==c['before'];r['statement']=c['proposed']
note=H/'mathematical-adjudication-v4.md';assert not note.exists();note.write_text('''# Theory399 final current-guard adjudication

Root adopts mathematical-adjudication-v1.md through v3 and the14 explicit
current-field replacements in publication-support-followup/all-current-fields-audit-v1.json.
Root compared those replacements with the already reviewed receiver-local
mathematics. The complete75-record audit is a publication consistency check,
not another proof or source-execution family.

The W5 restriction is now computed to be zero; the actual Cech unit gauge and
finite marked Frobenius comparison, all25/all40 numerical detector calculations,
and24 K3 curve equations are completed inputs. Their larger monic-ideal,
physical/crystalline, integral Chow, saturation and missing divisor questions
remain. The formal conductor collision does not construct the original global
compactification. The odd-H1 route excluded by slopes must change target or
variance before reopening. The weight4 rank255 and exponent12 statement names
the256-puncture surface explicitly. Historical primary prose remains preserved
by pinned prior versions; it is not an operative pending instruction.

The final selectionv4 is the current publication authority for75 scoped results.
No new native rule, full original binding, broader parent or hard gate is closed.
The five separately callable checked services retain their exact limits and
runtime evidence. All original predicates, useful alternate proofs, negative
bounds and reopening conditions remain in the full successor.
''')
s['previous_selection']=pin(prev);s['root_decisions']=pin(note);s['final_current_field_adjudication']=dict(root_adjudicated=True,review=pin(a),adopted_changes=14,previous_precision=pin(H/'receiver-precision-adjudication-v1.json'),mathematics_changed=False)
for r in s['records']:
 r['evidence'] += [pin(a),pin(note)];r['current_guard_adjudication']=pin(note)
p=H/'selected-records-input-v4.json';assert not p.exists();p.write_text(json.dumps(s,indent=2,sort_keys=True,ensure_ascii=False)+'\n');print(json.dumps(pin(p)))
