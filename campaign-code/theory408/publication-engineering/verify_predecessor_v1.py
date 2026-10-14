"""Read-only exact407 final qualification and closure dependency verification."""
from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3]
EXPECTED={
 'theory407-search-current-v2.json':'8e17e88f6381140d26d82991de6f345e5b263491a200579dc0d8af70dd40f538',
 'theory407-search-manual-v2.md':'22e14a80f21c76d61e1325a340f83bc0b0d99ad2834d6ae11e895e4ec494353a'}
def need(ok,msg):
 if not ok:raise ValueError(msg)
def pin(path):
 b=(R/path).read_bytes();return dict(path=path,bytes=len(b),sha256=sha256(b).hexdigest())
def read(path):return json.loads((R/path).read_bytes())
def checked(ref):
 need(pin(ref['path'])==ref,'Changed predecessor pin '+ref['path']);return read(ref['path'])
def verify():
 for p,h in EXPECTED.items():need(pin(p)['sha256']==h,'Final407 snapshot changed '+p)
 cfg=read('theory407-search-current-v2.json');qref=cfg['reviewed_frontier']['current_receiver_qualifications'];q=checked(qref)
 ext=read('campaign-code/theory407/root/current-qualification-extension-v1.json')
 need(ext['current_configuration']==pin('theory407-search-current-v2.json')and ext['current_manual']==pin('theory407-search-manual-v2.md')and ext['current_qualifications']==qref,'Final extension snapshot pins differ')
 old=checked(ext['previous_qualifications']);need(len(old['qualifications'])==18 and len(q['qualifications'])==24 and q['qualifications'][:18]==old['qualifications'],'Inherited18+6 prefix differs')
 admission=checked(ext['admission']);correction=checked(ext['correction'])
 rows=q['qualifications'][18:];need(rows==admission['qualifications'],'Six admitted qualification rows differ')
 need([r['ordinal']for r in rows]==[8,13,14,41,49,64],'Six Thorin consumers differ')
 for row in rows:
  need(row['native_execution']is False and row['root_adjudicated']is True and row['automatic_promotions']==0,'Qualification authority differs')
  need('epsilon'in row['current_statement'] and any('fixed bounded Laplace window'in g for g in row['current_guards']),'Thorin quantifier/window guards absent')
  for ref in row['evidence']:need(pin(ref['path'])==ref,'Qualified evidence pin differs')
 registry=checked(cfg['checked_source_services']['manifest']);need(len(registry['services'])==cfg['checked_source_services']['services']==233,'Inherited service count differs')
 need(cfg['checked_source_services']==ext['services_unchanged']and cfg['runtime_revision']==ext['native_runtime_unchanged'],'Service/native extension scope differs')
 return dict(schema='Theory408PredecessorFinalQualificationCheck-v1',status='PASS-READ-ONLY',configuration=pin('theory407-search-current-v2.json'),manual=pin('theory407-search-manual-v2.md'),qualifications=qref,extension=pin('campaign-code/theory407/root/current-qualification-extension-v1.json'),qualification_count=24,inherited_prefix=18,additional_thorin_qualifications=6,services=233,automatic_promotions=0,repository_writes=0)
if __name__=='__main__':print(json.dumps(verify(),indent=2,sort_keys=True))
