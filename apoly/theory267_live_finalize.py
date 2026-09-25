"""Finalize append-only live correction with complete empty-delta schema."""
from copy import deepcopy
import json
from hashlib import sha256
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory154_atlas import fast_materialize
from atlas_delta_adapter import digest_value
from theory267_live_search import CURRENT
from theory267_hodge import support_descent

def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def load(p):return json.loads((ROOT/p).read_text())

if __name__=='__main__':
    catalogue=load('theory267-native-objects-v2.json')
    datum=next(r for r in catalogue['objects'] if r['id']=='t267-support-loss')
    result=support_descent(**datum['value'])
    assert result['kernel_dimension']==1 and len(datum['value']['contraction'][0])==3
    assert len(datum['value']['contraction'])==2 and not result['descends_to_image']
    search=load('theory267-search-v3.json');row=next(r for r in search['rows'] if r['id']=='q-nonunit')
    r=row['execution']['result']
    values=[r[k] for k in ('v_p_constant','denominator_power','degree','source_denominator_exponent_at_most','witness_denominator_exponent')]
    assert values==[1,7,9,16,81]
    supplement={'schema':'Theory267CoordinateBindingSupplement-v1','automatic_promotions':0,
      'main_argument':pin('theory267-final-integration-addendum.md'),
      'bindings':[
        {'id':'coord-t267-support-kernel','values':[3,2,1],
         'exact_input':datum['value'],'exact_result':result,
         'source':{**pin('theory267-native-objects-v2.json'),'object_id':'t267-support-loss'},
         'prior_receipt_scope':'hodge.json gives a different 2-dimensional example; theorem valid but numeric operand binding was incomplete',
         'authority':'main checked explicit rational map, not geometry'},
        {'id':'coord-t267-coefficient-witness','values':values,
         'source':{**pin('theory267-search-v3.json'),'row_id':'q-nonunit','field':'execution.result'},
         'prior_receipt_scope':'solid.json gives other denominator exponents; this is the exact q-nonunit search instance',
         'exact_result':r,'authority':'main checked coefficient witness, not arbitrary solid evaluation'}]}
    install('theory267-coordinate-bindings.json',json_data(supplement))
    oldpath='atlas-deltas/theory267/atlas/manifest.json';oldmanifest=load(oldpath);old=fast_materialize(oldpath)
    overlay=deepcopy(oldmanifest['top_level_overlay'])
    overlay.update(identifier='Coh_poly/Theory267-exposure-and-retained-support/v3',parent=oldpath,
      retained_failed_manifest='atlas-deltas/theory267/atlas/manifest-v2.json',
      coordinate_binding_supplement=pin('theory267-coordinate-bindings.json'),
      final_integration_addendum=pin('theory267-final-integration-addendum.md'))
    overlay['active_search']['native_objects']=pin('theory267-native-objects-v2.json')
    cols=('nodes','edges','higher_cells','proof_routes','residual_signatures')
    target={**overlay,**{c:old[c] for c in cols}};deltas={}
    for c in cols:
        path=f'atlas-deltas/theory267/atlas/empty-{c}-v3.jsonl';install(path,b'')
        deltas[c]={'path':path,'file_sha256':sha256(b'').hexdigest(),'record_count':0}
    manifest={'format_version':2,'parent_manifest':oldpath,'parent_manifest_sha256':file_sha(ROOT/oldpath),
      'parent_semantic_digest':digest_value(old),'top_level_overlay':overlay,'deltas':deltas,
      'collections':{c:{'parent_length':len(old[c]),'delta_length':0,'target_length':len(old[c]),
        'target_collection_digest':digest_value(old[c])} for c in cols},'target_semantic_digest':digest_value(target)}
    install(CURRENT['atlas'],json_data(manifest))
    parent=load('theory267-publication.json')
    install('theory267-publication-v3.json',json_data({**parent,'schema':'Theory267Publication-v3',
      'retained_predecessors':[pin('theory267-publication.json'),pin('theory267-publication-v2.json')],
      'current':CURRENT,'correction_only':True,'no_new_atlas_records':True,
      'native_catalogue':overlay['active_search']['native_objects'],
      'coordinate_binding_supplement':pin('theory267-coordinate-bindings.json')}))
    assert digest_value(fast_materialize(CURRENT['atlas']))==digest_value(target)
    print({'corrected_inputs':2,'clarified_coordinate_bindings':2,'atlas_records_added':0,'current':CURRENT['atlas']})
