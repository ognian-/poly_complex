"""Derive a current manual proposal from exact root selection and runtime metadata.

Only publication-engineering is written. Root reviews the resulting commands
and adopts its exact bytes as root/manual-input-v2.md before publication.
"""
from pathlib import Path
from hashlib import sha256
import argparse,json,sys
R=next(p for p in Path(__file__).resolve().parents if(p/'AGENTS.md').is_file()and(p/'apoly').is_dir())
D='campaign-code/theory424/';E=Path(__file__).parent
sys.path.insert(0,str(R/D/'publication-prep'))
from campaign_context_v2 import load_capture

def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def main():
 ap=argparse.ArgumentParser();ap.add_argument('--revision',type=int,default=1);ap.add_argument('--selected',default=D+'root/selected-records-input-v1.json');a=ap.parse_args();assert a.revision>0
 capture=load_capture();selected=read(a.selected);assert selected['root_adjudicated']is True and type(selected['automatic_promotions'])is int and selected['automatic_promotions']==0
 by={r['ordinal']:r for r in selected['records']};mapping=read(D+'runtime/publication-role-map-v1.json');proposal=read(mapping['roles']['reviewed_contracts']['path']);services=proposal['services'];assert len(services)==3
 lines=['# Search operator manual — Theory424 reviewed frontier','',
  'The configured native frontend remains `'+capture['current_entrypoint']+'`. The immutable configuration is `theory424-search-current-v1.json`; the current alias is `search-current.json`. Theory424 adds {new_records} scoped written records and {new_services} separately callable services, giving {services} registered services. Source retains '+str(capture['native_rules'])+' rules and '+str(capture['native_interfaces'])+' interfaces; the admitted native union retains '+str(capture['current_entrypoint_rule_union'])+' rules and '+str(capture['current_entrypoint_interface_union'])+' interfaces. Automatic promotions remain zero. Written mathematics, checked instances and native constructions retain separate authority.','',
  '## Current written retrieval','',
  'Use exact current record IDs and literal receivers. Search results rank candidates; root mathematical admission remains separate.','',
  '```bash','python3 -B apoly/reviewed_frontier_qualified.py --config theory424-search-current-v1.json info']
 for n in (77,89,19):lines.append('python3 -B apoly/reviewed_frontier_qualified.py --config theory424-search-current-v1.json query '+by[n]['id']+' --limit 1')
 lines+=['python3 -B apoly/checked_source_service_qualified.py --config theory424-search-current-v1.json list --query t424','python3 apoly/corpus_card_search.py "Pham cycles" --library literature/october-2026-high-value --limit 2','```','',
  'A top-k miss remains bounded by the query, visible library and budget. Reviewed queries have a 4096-character cap. Corpus queries must be nonempty, at most 1000 characters, with limits 1–16. Source evidence is version pinned; the poly-assist mirror remains read-only.','',
  '## Separately callable current checks','',
  'All '+str(capture['previous_checked_service_count'])+' inherited service rows retain their exact bytes and mandatory receiver qualifications. The three new services have zero native Source ports. The current guarded service contracts are:', '', '| Service | Declared receiver |','|---|---|']
 for s in services:lines.append('| `'+s['id']+'` | '+str(s.get('receiver',s.get('receiver_type',s.get('input_schema','See exact service contract')))).replace('|','\\|')+' |')
 lines+=['','```bash']
 for s in services:lines.append('python3 -B apoly/checked_source_service_qualified.py --config theory424-search-current-v1.json execute '+s['id']+' --input '+D+'runtime/requests/'+s['family']+'-valid-v1.json')
 lines+=['```','',
  'Each command uses its literal `Theory424CheckedServiceRequest-v1` receiver envelope and current pinned dependencies. Inspect both dispatcher status and the nested mathematical result. Duplicate or unknown fields, Boolean integers, nonfinite values, wrong receivers and unsupported mathematical inputs reject or return an explicit guarded refusal. Core dispatcher tests use actual temporary caller inputs; final public frontend validation is separately recorded after root registry admission and alias activation. Replaying a checked instance adds no independent mathematical family.','',
  '## Current frontier and source accounting','',
  'The [root mathematical adjudication](campaign-code/theory424/root/mathematical-adjudication-v1.md) and [exact selected records]('+a.selected+') state current results, guards, original receiver boundaries and residuals. The written library contains {total} records: {scoped} scoped results and {pending} pending questions. The [source context](theory424-source-context-manifest-v1.json) and [discovery backlog](theory424-discovery-backlog-v1.json) retain exact predecessor source arrays and all current producer/consumer mappings. Identity counts and repeated consumer receipts are not independent execution credit.','',
  'The complete successor is `planning/after-theory424/scope-v1.json`; current counts derive from its exact final arrays. Theory425 is authorized by the enclosing Theory424–427 goal but remains unopened until its own complete opening. Theory424 closure alone does not complete that goal.','',
  '## Search and trajectory authority','',
  'The current experiment freezes questions before new producer annotation and compares unannotated temporal and whole-lineage holdouts with explicitly informed annotations under an equal cap of three contract checks and zero constructors per routing episode. Eighty routing traces quotient fourteen cases across six annotated producer families. Three shared service executions remain separate from routing and are counted once. Training effective sample size is zero; no learned model, reinforcement, return conditioning or default replacement is admitted. See the [current role map](campaign-code/theory424/runtime/publication-role-map-v1.json) for exact search, model-card, trace and evaluation pins. A bounded no-path reopens after a changed receiver, guard, producer or visible registry.','',
  'The inherited native components and their qualified policy routes remain pinned by the current configuration. Historical native commands and interpreter requirements are documented in the [Theory423 manual](theory423-search-manual-v1.md); native execution is reviewed separately from the current checked-service calls. No native execution receipt follows from written retrieval or a service result.','']
 text='\n'.join(lines);p=E/('manual-input-proposal-v'+str(a.revision)+'.md');raw=text.encode();assert not p.exists()or p.read_bytes()==raw;p.write_bytes(raw)
 out=dict(schema='Theory424ManualProposal-v1',root_adjudicated=False,automatic_promotions=0,proposal=pin(str(p.relative_to(R))),selected=pin(a.selected),runtime_role_map=pin(D+'runtime/publication-role-map-v1.json'),intended_root_destination=D+'root/manual-input-v2.md',public_execution_claimed=False,root_adoption_required=True,mathematical_execution_credit=0,source_execution_credit=0)
 q=E/('manual-input-proposal-v'+str(a.revision)+'.json');b=(json.dumps(out,sort_keys=True,indent=2)+'\n').encode();assert not q.exists()or q.read_bytes()==b;q.write_bytes(b);print(json.dumps(out,indent=2))
if __name__=='__main__':main()
