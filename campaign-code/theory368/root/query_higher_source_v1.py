"""One fresh source-specific request; actual current standalone metadata arm."""
from pathlib import Path
from hashlib import sha256
from types import SimpleNamespace
import json,gzip,sqlite3,os,fcntl,sys
sys.dont_write_bytecode=True
HERE=Path(__file__).resolve().parent;ROOT=HERE.parents[2];SCOPE=HERE.parent/'scope-design'
sys.path.insert(0,str(SCOPE))
from common_v1 import Resolver
from run_metadata_arm_v1 import metadata_query, seal, verify_external
def pin(p):
    b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=sha256(b).hexdigest())
def save(name,x):
    p=HERE/name;raw=(json.dumps(x,sort_keys=True,indent=2)+'\n').encode()
    with p.open('xb')as f:f.write(gzip.compress(raw,mtime=0)if name.endswith('.gz')else raw)
    return pin(p)
def main():
    plan=json.loads((SCOPE/'metadata-arm-plan-v1.json').read_text())
    request_path=HERE.parent/'higher-history/new-source-question-v1.json'
    request=json.loads(request_path.read_text());assert request['constructors_selected']is False
    code=pin(Path(__file__).resolve());question=request['requests'][0]['question']
    freeze=save('higher-signature-source-freeze-v1.json',dict(schema='Theory368AdditionalSourceArmFreeze-v1',automatic_promotions=0,
        request=pin(request_path),question=question,code=code,primary_pass=request['source_pass'],
        current_metadata_plan=pin(SCOPE/'metadata-arm-plan-v1.json'),native_checker_budget=0,display_cap=4,
        original293_plus5_unchanged=True,constructor_selected=False))
    required=[*plan['canonical_data_pins'],*plan['public_helper_import_closure'],*plan['code_pins'],request['source_pass'],code]
    for p in required:Resolver({}).verify_pin(p)
    for p in [plan['immutable_database'],plan['existing_entry_owner'],plan['existing_cache_owner']]:verify_external(p)
    sys.path.insert(0,str(ROOT/'apoly'))
    from theory267_retrieval import DeterministicTextIndex
    from theory323_source import metadata_rows,annotate
    from theory253_global_index import grammar_chain,coordinate_chain
    fd=os.open(plan['existing_shared_lease_path'],os.O_RDONLY|os.O_NOFOLLOW);fcntl.flock(fd,fcntl.LOCK_SH|fcntl.LOCK_NB)
    db=Path(plan['immutable_database']['path']);c=sqlite3.connect(db.as_uri()+'?mode=ro&immutable=1',uri=True)
    try:
        assert dict(c.execute('SELECT key,value FROM persistent_meta'))['root_digest']==plan['cache_root_digest']
        cfg=json.loads((ROOT/plan['configuration']['path']).read_text())['data']
        grammar,gh=grammar_chain(ROOT,cfg['grammar']);coords,ch=coordinate_chain(ROOT,cfg['coordinates']);handles={**gh,**ch}
        view=SimpleNamespace(atlas=SimpleNamespace(connection=c),grammar=grammar,coordinates=coords,handle=lambda key:handles[key])
        index=DeterministicTextIndex(metadata_rows(view))
        annotate(SimpleNamespace(metadata=index,reviewed=SimpleNamespace(rows={})),json.loads((ROOT/'theory267-coordinate-bindings.json').read_text()),json.loads((ROOT/'theory269-source-clarifications.json').read_text()))
        fmap=json.loads((ROOT/'theory367-metadata-family-map-v1.json').read_text());assert fmap['automatic_promotions']==0 and fmap['adjudicated_by']=='root'
        lookup={ident:row for row in fmap['families']for ident in row['exact_metadata_ids']if ident in index.rows}
        initial=seal(index);proposal=metadata_query(index,lookup,question,4);assert seal(index)==initial
        for p in required:Resolver({}).verify_pin(p)
        for p in [plan['immutable_database'],plan['existing_entry_owner'],plan['existing_cache_owner']]:verify_external(p)
    finally:c.close();os.close(fd)
    receipt=save('higher-signature-actual-source-proposal-v1.json.gz',dict(schema='Theory368AdditionalActualSourceArm-v1',status='PASS',automatic_promotions=0,
        frozen_request=request,freeze=freeze,question=question,proposal=proposal,index_digest=initial,
        all_initial_final_canonical_pins_checked=True,all_eligible_rows_preserved=True,initial_final_index_seals_equal=True,
        actual_standalone_metadata_calls=1,full_Source_calls=0,native_checker_calls=0,model_calls=0,
        source_theorem_verified=False,constructor_choice_separate=True,
        authority='Same public current367 metadata arm and exact reviewed display families as earlier298; all omitted fullSource arms remain omitted. No theorem or native-input inference.'))
    print('PASS additional signature actualcurrent metadata request',receipt)
if __name__=='__main__':main()
