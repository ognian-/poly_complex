"""Append a catalogue-shape correction without rewriting an atlas manifest."""
from copy import deepcopy
import json
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory154_atlas import fast_materialize
from atlas_delta_adapter import digest_value
from theory267_live_search import CURRENT

if __name__=='__main__':
    oldpath='atlas-deltas/theory267/atlas/manifest.json'
    oldmanifest=json.loads((ROOT/oldpath).read_text());old=fast_materialize(oldpath)
    overlay=deepcopy(oldmanifest['top_level_overlay'])
    overlay['identifier']='Coh_poly/Theory267-exposure-and-retained-support/v2'
    overlay['parent']=oldpath
    overlay['active_search']['native_objects']={'path':'theory267-native-objects-v2.json',
      'sha256':file_sha(ROOT/'theory267-native-objects-v2.json')}
    overlay['catalogue_shape_correction']={'retained_predecessor':'theory267-native-objects.json',
      'evidence':'theory267-live-correction.md','scope':'two input rows corrected, no new result or authority'}
    cols=('nodes','edges','higher_cells','proof_routes','residual_signatures')
    target={**overlay,**{c:old[c] for c in cols}}
    manifest={'format_version':2,'parent_manifest':oldpath,'parent_manifest_sha256':file_sha(ROOT/oldpath),
      'parent_semantic_digest':digest_value(old),'top_level_overlay':overlay,'deltas':{},
      'collections':{c:{'parent_length':len(old[c]),'delta_length':0,'target_length':len(old[c]),
        'target_collection_digest':digest_value(old[c])} for c in cols},'target_semantic_digest':digest_value(target)}
    install(CURRENT['atlas'],json_data(manifest))
    parent=json.loads((ROOT/'theory267-publication.json').read_text())
    install('theory267-publication-v2.json',json_data({**parent,'schema':'Theory267Publication-v2',
      'retained_predecessor':{'path':'theory267-publication.json','sha256':file_sha(ROOT/'theory267-publication.json')},
      'current':CURRENT,'correction_only':True,'no_new_atlas_records':True,
      'native_catalogue':overlay['active_search']['native_objects']}))
    assert digest_value(fast_materialize(CURRENT['atlas']))==digest_value(target)
    print({'corrected_inputs':2,'atlas_records_added':0,'current':CURRENT['atlas']})
