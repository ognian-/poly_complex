"""Append-only metadata repair after independent publication review."""
import json
from copy import deepcopy
from atlas_delta_adapter import digest_value
from theory154_atlas import fast_materialize
from theory257_adjudication import ROOT,install,json_data,file_sha
def read(p):return json.loads((ROOT/p).read_text())
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def build():
 halo=read('theory320-conditioned-halo.json')
 halo['schema']='Theory320ConditionedHalo-v2';halo['previous_receipt']=pin('theory320-conditioned-halo.json')
 for c in halo['clients']:
  c['baseline_typed_trigger_outcome']=c.get('typed_trigger_outcome')
  c['typed_trigger_outcome']=c['delta']
 halo['publication_clarification']=pin('theory320-publication-clarifications.md')
 install('theory320-conditioned-halo-v2.json',json_data(halo))
 hm=read('halo-deltas/theory320/manifest.json');hm.update(schema='Theory320HaloManifest-v2',previous_manifest=pin('halo-deltas/theory320/manifest.json'),conditioned_receipt=pin('theory320-conditioned-halo-v2.json'))
 install('halo-deltas/theory320/manifest-v2.json',json_data(hm))
 config=read('search-current.json');assert config['data']['atlas']=='atlas-deltas/theory320/atlas/manifest-v2.json'
 install('theory320-current-config-v2.json',json_data(config))
 install('theory320-search-manual-snapshot-v2.md',(ROOT/'search-manual.md').read_bytes())
 oldpath='atlas-deltas/theory320/atlas/manifest.json';old=fast_materialize(oldpath)
 prior=read(oldpath);overlay=deepcopy(prior['top_level_overlay'])
 overlay.update(identifier='Coh_poly/Theory320-native-Chow-singular-interfaces/v2',parent=oldpath,
  halo='halo-deltas/theory320/manifest-v2.json',publication_clarifications=pin('theory320-publication-clarifications.md'))
 overlay['active_search'].update(immutable_configuration=pin('theory320-current-config-v2.json'),manual_snapshot=pin('theory320-search-manual-snapshot-v2.md'))
 overlay['residual_transitions']=list(old.get('residual_transitions',[]))+[{'id':'T320-transition-native-Chow',
  'previous':'T319-RESIDUAL-Hodge','new':'T320-RESIDUAL-Hodge','kind':'partial-discharge',
  'discharged':'D1,D2,D3 and R vanish in rational Chow for the named pointed cycles',
  'retained':'ambient integral saturation, integral torsion, new class span, arbitrary Hodge producer',
  'evidence':pin('theory320-hodge.md'),'automatic_promotions':0}]
 cols=('nodes','edges','higher_cells','proof_routes','residual_signatures');target={**overlay,**{c:old[c] for c in cols}}
 empty='atlas-deltas/theory320/atlas/empty-v2.jsonl';install(empty,b'')
 m={'format_version':2,'parent_manifest':oldpath,'parent_manifest_sha256':file_sha(ROOT/oldpath),
  'parent_semantic_digest':digest_value(old),'top_level_overlay':overlay,
  'deltas':{c:{'path':empty,'file_sha256':file_sha(ROOT/empty),'record_count':0} for c in cols},
  'collections':{c:{'parent_length':len(old[c]),'delta_length':0,'target_length':len(old[c]),'target_collection_digest':digest_value(old[c])} for c in cols},
  'target_semantic_digest':digest_value(target)}
 newpath=config['data']['atlas'];install(newpath,json_data(m))
 p=read('theory320-publication-v1.json');p.update(schema='Theory320Publication-v2',previous_publication=pin('theory320-publication-v1.json'),current=config['data'],
  revision=pin('apoly/theory320_publication_revision.py'),clarification=pin('theory320-publication-clarifications.md'),
  active_halo=pin('theory320-conditioned-halo-v2.json'),active_atlas=pin(newpath))
 install('theory320-publication-v2.json',json_data(p))
 assert digest_value(fast_materialize(newpath))==digest_value(target)
 print('PASS append-only halo/chronology/residual-transition revision',flush=True)
if __name__=='__main__':build()
