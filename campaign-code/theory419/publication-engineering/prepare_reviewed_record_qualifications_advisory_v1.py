"""Hash exact final root-selected rows; preserve the entire inherited qualification prefix."""
from pathlib import Path
from hashlib import sha256
import argparse,json,copy
R=next(p for p in Path(__file__).resolve().parents if(p/'AGENTS.md').is_file()and(p/'apoly').is_dir());E=Path(__file__).parent;D='campaign-code/theory419/'
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def canonical(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
def put(n,x):
 p=E/n;b=(json.dumps(x,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b);return pin(str(p.relative_to(R)))
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--selected',required=True);ap.add_argument('--revision',type=int,default=1);a=ap.parse_args();assert a.revision>0
 cfg=read('theory418-search-current-v1.json');oldref=cfg['reviewed_frontier']['current_receiver_qualifications'];assert pin(oldref['path'])==oldref;old=read(oldref['path']);s=read(a.selected);rows=s['records'];assert len(rows)==89
 qq=copy.deepcopy(old['qualifications']);n=len(qq);assert n==191;ids={q['record_id']for q in qq}
 for r in rows:
  assert r['id']not in ids;ids.add(r['id']);qq.append(dict(record_id=r['id'],historical_record_sha256=sha256(canonical(r)).hexdigest(),historical_record_manifest=pin(a.selected),exact_selected_record=dict(manifest=pin(a.selected),json_pointer='/records/'+str(r['ordinal']-1),full_record_preserved=True),current_statement=r['statement'],current_guards=r['guards'],current_remaining_operand=r['remaining_operand'],current_next_exact_test=r['next_exact_test'],current_actual_receiver=r['actual_receiver'],evidence=r['evidence'],native_execution=False,automatic_promotions=0,root_adjudicated=False,root_adoption_required=True,adjudicated_by=None,authority_boundary='Detached exact receiver metadata only; no native construction, whole-binding completion or automatic promotion.'))
 assert len(qq)==len(ids)==280 and qq[:n]==old['qualifications']
 wrapper=dict(schema='ReviewedRecordReceiverQualifications-v1',campaign='Theory419',adjudicated_by=None,root_adjudicated=False,root_adoption_required=True,automatic_promotions=0,previous_qualifications=oldref,inherited_qualification_prefix_count=n,inherited_qualification_prefix_exact=True,current_selection=pin(a.selected),selection_was_root_adjudicated=s.get('root_adjudicated',False),required_qualification_record_ids=[q['record_id']for q in qq],qualifications=qq,current_selection_hashes_must_match_final_public_record_bytes=True)
 w=put(f'reviewed-record-receiver-qualifications-advisory-v{a.revision}.json',wrapper)
 ad=dict(schema='Theory419HistoricalQualificationAdmission-v1',root_adjudicated=False,root_adoption_required=True,adjudicated_by=None,automatic_promotions=0,current_selection=pin(a.selected),qualifications=qq[n:],inherited_qualification_prefix_preserved_by_helper=oldref,scope='Exact89 current selected records; preserve191 inherited receiver qualifications including valid418 observer and corrected Mellin authority. New419 rejected raw-radius claims are superseded only as explicitly stated.')
 p=put(f'historical-qualification-admission-advisory-v{a.revision}.json',ad)
 print(json.dumps(dict(status='PASS-ADVISORY',wrapper=w,admission=p,total_records=280,exact_final_selection=s.get('root_adjudicated')is True),indent=2))
if __name__=='__main__':main()
