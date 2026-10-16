"""Prepare exact current service/evidence payloads for root review; never install."""
from pathlib import Path
from hashlib import sha256
import json,sys
R=next(p for p in Path(__file__).resolve().parents if(p/'AGENTS.md').is_file()and(p/'apoly').is_dir());E=Path(__file__).parent;D='campaign-code/theory421/'
def read(p):return json.loads((R/p).read_bytes())
def enc(x):return(json.dumps(x,sort_keys=True,indent=2,ensure_ascii=False)+'\n').encode()
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def expected(p,x):
 b=enc(x);return dict(path=p,bytes=len(b),sha256=sha256(b).hexdigest())
def save(n,x):
 p=E/n;b=enc(x);assert not p.exists()or p.read_bytes()==b,'Immutable template differs';p.write_bytes(b);return pin(str(p.relative_to(R)))
roles=read(D+'runtime/publication-role-map-v1.json')['roles'];proposal=read(roles['reviewed_contracts']['path']);review=pin(D+'review-runtime/advisory-review-v1.json')
contract=dict(proposal,adjudicated_by='root',root_adjudicated=True,root_admission_pending=True,root_adoption_required=False,mathematics_changed=False,selection_input=roles['reviewed_contracts'],independent_review=review)
cp=D+'root/candidate-service-contracts-v1.json';cref=expected(cp,contract)
evidence=dict(schema='Theory421PublicationEvidenceAdoption-v1',adjudicated_by='root',root_adjudicated=True,root_adoption_required=False,automatic_promotions=0,arithmetic_or_execution_changed=False,new_mathematical_authority=False,roles=dict(roles,root_contracts=cref),role_owners={k:v['path'].split('/')[2]for k,v in dict(roles,root_contracts=cref).items()},runtime_role_map=pin(D+'runtime/publication-role-map-v1.json'),independent_runtime_review=review,implementation=pin(D+'publication-prep/publication_evidence_v2.py'),native_boundary='No new native addition. Original nine raw roles remain intact; read-only publication views are not execution receipts. Actual postactivation native execution remains separately required.')
ep=D+'root/publication-evidence-adoption-v1.json';eref=expected(ep,evidence)
virtual={cp:contract,ep:evidence};vp=lambda p:expected(p,virtual[p])if p in virtual else pin(p);vr=lambda p:virtual[p]if p in virtual else read(p)
sys.path.insert(0,str(R/D/'publication-prep'))
from publication_evidence_v2 import load_adoption,runtime_publication_view,service_contract_bridge,trajectory_publication_view
adoption=load_adoption(vr,vp);runtime=runtime_publication_view(vr,vp,adoption);service_contract_bridge(vr,vp,adoption,runtime,cref);trajectory,native,checks=trajectory_publication_view(vr,vp,adoption)
blind_open=read(D+'root/blind-adjudication-v1.json');assert blind_open['root_adjudicated']is True and blind_open['automatic_promotions']==0
blind=dict(schema='Theory421BlindHaloRootAdjudication-v1',adjudicated_by='root',root_adjudicated=True,automatic_promotions=0,opening_adjudication=pin(D+'root/blind-adjudication-v1.json'),packet=blind_open['blind_packet'],accepted_blind_lead=blind_open['accepted_blind_lead'],authority='Adopts the exact already-adjudicated fresh four-client blind packet and its conditional Q8 lead; actual nine bounded probes and all original guards remain. No new replay, native execution, or benchmark gate closure is inferred. Exact namespace validation remains required.')
bp=D+'root/blind-publication-adjudication-v1.json'
ledger=read(D+'publication-engineering/ledger-encoding-admission-proposal-v1.json');ledger.update(root_adjudicated=True,adjudicated_by='root',root_adoption_required=False);lp=ledger.pop('intended_root_destination')
report=dict(schema='Theory421RootAdmissionTemplates-v1',status='PASS-ADVISORY-ROOT-ADOPTION-REQUIRED',automatic_promotions=0,root_adjudicated=False,authoritative_destinations_written=[],proposed=[dict(destination=cp,expected=cref,payload=contract),dict(destination=ep,expected=eref,payload=evidence),dict(destination=bp,expected=expected(bp,blind),payload=blind),dict(destination=lp,expected=expected(lp,ledger),payload=ledger)],checks=dict(exact_current_independent_runtime_review_valid=True,original_nine_raw_role_pins_valid=True,guarded_services=runtime['new_services'],total_services=runtime['total_services'],trajectory=checks),authority_boundary='Payload authority flags are prospective root-only templates. This wrapper has no root authority; root must inspect and deliberately adopt exact payload bytes. No atlas, source registry, grammar, selected mathematics or ledger is changed.')
ref=save('root-admission-templates-v2.json',report);print(json.dumps(dict(templates=ref,checks=report['checks']),indent=2))
