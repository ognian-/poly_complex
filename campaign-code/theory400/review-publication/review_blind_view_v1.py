"""Independent documentary audit of the current blind publication adapter."""
from pathlib import Path
import copy,hashlib,json,sys
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
sys.path.insert(0,str(R/'campaign-code/theory400/publication-prep'))
import preflight_v6 as pf
def read(p):return json.loads((R/p).read_bytes())
def pin(p):
 b=(R/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def main():
 base='campaign-code/theory400/';original=read(base+'blind/advisory-v1.json');view=read(base+'blind/advisory-packet-v1.json');actual=copy.deepcopy(view);qualification=actual.pop('publication_qualification')
 mapping={'search-current.json':base+'blind/frozen/search-current.json','search-manual.md':base+'blind/frozen/search-manual.md'}
 changes=[]
 def walk(x,p=''):
  if isinstance(x,dict):
   if {'path','bytes','sha256'}<=x.keys() and x['path'] in mapping:
    old=copy.deepcopy(x);x['path']=mapping[x['path']];assert pin(x['path'])==x;changes.append(dict(pointer=p,original=old,frozen=x))
   for k,v in x.items():walk(v,p+'/'+k.replace('~','~0').replace('/','~1'))
  elif isinstance(x,list):
   for i,v in enumerate(x):walk(v,p+'/'+str(i))
 expected=copy.deepcopy(original);walk(expected)
 assert actual==expected and len(changes)==2
 seen=pf.check_declared_packet_refs(base+'blind/advisory-packet-v1.json')
 decl=read(base+'publication-prep/blind-reference-namespace-v1.json')
 hostile=[]
 for name,mutate in [('stale-packet-pin',lambda d:d['packet'].update(sha256='0'*64)),('omitted-reference-occurrence',lambda d:d['pin_occurrences'].pop()),('inferred-namespace',lambda d:d.update(namespace_inferred_at_runtime=True)),('wrong-namespace-base',lambda d:d.update(reference_base=base+'blind'))]:
  bad=copy.deepcopy(decl);mutate(bad)
  try:pf.check_declared_packet_refs(base+'blind/advisory-packet-v1.json',declaration=bad)
  except (ValueError,AssertionError) as e:hostile.append(dict(name=name,status='REJECTED',reason=str(e)))
  else:raise AssertionError('Failed hostile '+name)
 scripts=['root/prepare_blind_publication_view_v1.py','publication-prep/preflight_v6.py','publication-prep/run_publication_v16.py']
 x=dict(schema='Theory400BlindPublicationViewReview-v1',status='PASS-ADVISORY',automatic_promotions=0,root_adjudicated=False,original=pin(base+'blind/advisory-v1.json'),view=pin(base+'blind/advisory-packet-v1.json'),namespace=pin(base+'publication-prep/blind-reference-namespace-v1.json'),original_conclusions_commands_and_outputs_exactly_preserved=True,only_two_operational_alias_paths_changed=True,substituted_paths=[dict(pointer=c['pointer'],historical_path=c['original']['path'],frozen_pin=c['frozen'])for c in changes],pins_validated=len(seen),literal_reference_occurrences=decl['pin_occurrence_count'],hostile_namespace_controls=hostile,reviewed_implementations=[pin(base+p)for p in scripts],phase_preflight={'publish':'Requires opening aliases; original blind live aliases now reference immutable identical-byte snapshots.','assemble_continuity_activate':'Checks declared blind reference namespace without requiring opening aliases; activate separately checks both current aliases against opening or published bytes.','full_current_phase_preflight':'Pending final root-authorized inputs; not claimed executed by this bounded adapter audit.'},mathematical_replays=0)
 p=D/'blind-view-review-v1.json';b=(json.dumps(x,indent=2,sort_keys=True)+'\n').encode();assert not p.exists() or p.read_bytes()==b;p.write_bytes(b)
 print('PASS exact two-path blind projection;',len(seen),'distinct pins;',len(hostile),'hostile namespace rejections')
if __name__=='__main__':main()
