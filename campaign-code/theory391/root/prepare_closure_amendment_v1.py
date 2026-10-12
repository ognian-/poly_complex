"""Stage a closure refinement for review, preserving opening engine bytes."""
from pathlib import Path
import hashlib,json
R=Path(__file__).resolve().parents[3];H=Path(__file__).resolve().parent
src=R/'campaign-code/theory390-394/engineering/proposed-engine-v2/theory391/campaign-code/theory391/closure-prep/finish_campaign_v3.py'
out=H/'proposed-closure-v1.py'
s=src.read_text()
old=" need(new_sources['source_actions']==old_sources['source_actions'] and new_sources['additional_source_followups']==old_sources['additional_source_followups'],'Literal or supplemental original source-action records changed')"
new=" validate_source_growth(old_sources,new_sources,opening['source_followups'],portfolio['source_followups'],ids,tests)"
assert s.count(old)==1;s=s.replace(old,new)
helper='''def source_growth_contract(old_sources,new_sources,admission,old_ref,new_ref,record_ids,tests):
 need(new_sources['source_actions']==old_sources['source_actions'],'Literal original source actions changed')
 old=old_sources['additional_source_followups'];new=new_sources['additional_source_followups']
 need(type(new)is list and new[:len(old)]==old,'Supplemental original source prefix changed')
 need(all(type(x)is dict and type(x.get('id'))is str and x['id'] for x in new),'Invalid supplemental identity')
 need(len({x['id']for x in new})==len(new),'Duplicate supplemental identity')
 added=new[len(old):]
 if not added:return []
 need(type(admission)is dict and admission.get('root_adjudicated')is True and admission.get('adjudicated_by')=='root','New source growth requires root admission')
 zero(admission,'source growth')
 need(admission.get('old_sources')==old_ref and admission.get('new_sources')==new_ref,'Source growth pins differ')
 rows=admission.get('accepted',[])
 need(type(rows)is list and len(rows)==len(added) and {r['id']for r in rows}=={r['id']for r in added},'New source admission identity mismatch')
 bytest={t['id']:t for t in tests}
 for row in rows:
  need(row.get('record_id')in record_ids and row.get('successor_test_id')in bytest,'New source lacks current result or successor')
  need(row['record_id']in bytest[row['successor_test_id']]['consumes_record_ids'],'New source successor does not consume result')
  need(type(row.get('evidence'))is list and row['evidence'] and all({'path','bytes','sha256'}<=r.keys()for r in row['evidence']),'New source lacks pinned evidence')
 return rows

def validate_source_growth(old_sources,new_sources,old_ref,new_ref,record_ids,tests):
 path='campaign-code/theory391/root/source-growth-admission-v1.json'
 grew=len(new_sources['additional_source_followups'])>len(old_sources['additional_source_followups'])
 admission=read(path)if grew else None
 rows=source_growth_contract(old_sources,new_sources,admission,old_ref,new_ref,record_ids,tests)
 if rows:checked_pin_tree(admission)
 return rows

'''
marker='def artifact_sizes(base,clean=False):';assert marker in s;s=s.replace(marker,helper+marker)
out.write_text(s)
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
(H/'proposed-closure-amendment-v1.json').write_text(json.dumps(dict(schema='Theory391ProposedClosureAmendment-v1',automatic_promotions=0,root_adopted=False,original_engine=pin(R/'campaign-code/theory391/closure-prep/finish_campaign_v3.py'),clean_inventory_proposal=pin(src),proposed=pin(out),reason='Preserve every exact original source record while admitting genuinely new source obligations with pinned root decisions and executable successor consumers; clean inventory changes only equivalent clean enumeration.'),indent=2,sort_keys=True)+'\n')
print('Proposed append-only source growth and clean inventory closure refinement; not installed.')
