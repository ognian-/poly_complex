"""Build the public adapter shape; root alone can admit the resulting proposal.

Run again with the final root-selected document: changing admission flags changes
record hashes, so a draft-row hash must never be used for an admitted row.
"""
from pathlib import Path
from hashlib import sha256
import argparse,json,copy
R=Path(__file__).resolve().parents[3];E=Path(__file__).parent;D='campaign-code/theory418/'
ap=argparse.ArgumentParser();ap.add_argument('--selected',default=D+'publication-engineering/selected-records-advisory-v2.json');ap.add_argument('--output-version',type=int,default=1);a=ap.parse_args()
def read(p):return json.loads((R/p).read_text())
def pin(p):
 p=R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=sha256(b).hexdigest())
def canonical(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
config=read('theory417-search-current-v1.json');oldref=config['reviewed_frontier']['current_receiver_qualifications'];assert pin(oldref['path'])==oldref
old=read(oldref['path']);s=read(a.selected);rows=s['records'];assert len(rows)==89
# All inherited qualifications stay byte-structure identical, including authority.
qq=copy.deepcopy(old['qualifications']);assert len(qq)==102;ids={q['record_id']for q in qq}
for r in rows:
 assert r['id']not in ids;ids.add(r['id'])
 qq.append(dict(record_id=r['id'],historical_record_sha256=sha256(canonical(r)).hexdigest(),historical_record_manifest=pin(a.selected),exact_selected_record=dict(manifest=pin(a.selected),json_pointer='/records/'+str(r['ordinal']-1),full_record_preserved=True),current_statement=r['statement'],current_guards=r['guards'],current_remaining_operand=r['remaining_operand'],current_next_exact_test=r['next_exact_test'],evidence=r['evidence'],native_execution=False,automatic_promotions=0,root_adjudicated=False,root_adoption_required=True,adjudicated_by=None,current_actual_receiver=r['actual_receiver'],authority_boundary='Current detached metadata view only; no native execution, whole-binding closure or promotion.'))
assert len(qq)==191 and len(ids)==191
out=dict(schema='ReviewedRecordReceiverQualifications-v1',campaign='Theory418',adjudicated_by=None,root_adjudicated=False,root_adoption_required=True,automatic_promotions=0,previous_qualifications=oldref,inherited_qualification_prefix_count=102,inherited_qualification_prefix_exact=True,current_selection=pin(a.selected),selection_was_root_adjudicated=s.get('root_adjudicated',False),current_selection_hashes_must_match_final_public_record_bytes=True,required_qualification_record_ids=[q['record_id']for q in qq],qualifications=qq,adoption_instruction='Root must regenerate this advisory against its exact final selected-record bytes after all edits, then independently admit the wrapper and new qualifications. Preserve all102 existing qualifications. No draft-to-root hash carryover is allowed.')
p=E/('reviewed-record-receiver-qualifications-advisory-v'+str(a.output_version)+'.json');b=(json.dumps(out,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();assert not p.exists()or p.read_bytes()==b;p.write_bytes(b)
admission=dict(schema='Theory418HistoricalQualificationAdmission-v1',root_adjudicated=False,root_adoption_required=True,adjudicated_by=None,automatic_promotions=0,current_selection=pin(a.selected),qualifications=qq[102:],inherited_qualification_prefix_preserved_by_helper=oldref,scope='Explicit current receiver metadata for the exact newly selected89 records. Old Mellin v1 numerical evidence remains forensic only; actual v2 evidence is required. No historical record bytes are rewritten.')
apath=E/('historical-qualification-admission-advisory-v'+str(a.output_version)+'.json');ab=(json.dumps(admission,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode();assert not apath.exists()or apath.read_bytes()==ab;apath.write_bytes(ab)
validation=dict(schema='Theory418ReviewedRecordQualificationAdvisoryValidation-v1',status='PASS-ADVISORY',wrapper=pin(str(p.relative_to(R))),exact_selected=pin(a.selected),historical_prefix_exact=qq[:102]==old['qualifications'],total_unique_record_ids=len(ids),new_exact_record_hashes=all(q['historical_record_sha256']==sha256(canonical(r)).hexdigest()for q,r in zip(qq[102:],rows)),root_adjudicated=False,automatic_promotions=0)
v=E/('reviewed-record-receiver-qualifications-validation-v'+str(a.output_version)+'.json');vb=(json.dumps(validation,indent=2)+'\n').encode();assert not v.exists()or v.read_bytes()==vb;v.write_bytes(vb);print(json.dumps(validation))
