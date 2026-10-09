"""Remaining bounded actual controls only. No repeated63 questions or positive theorem."""
from pathlib import Path
from hashlib import sha256
from copy import deepcopy
from types import MappingProxyType
import json,time
from theory363_live_search_current_v2 import AtlasObjectBoundSearch, CURRENT, EXTENSION_SHA, EXTERNAL_PATH
from verified_pin_snapshot import SnapshotRejected
BASE=Path(__file__).resolve().parent;ROOT=BASE.parents[4]
def sha(path):return sha256(path.read_bytes()).hexdigest()
assert EXTENSION_SHA!='PENDING'
valid=json.loads((ROOT/'search-examples/t361-graph-inputs.json').read_text())
start=time.monotonic();live=AtlasObjectBoundSearch(given=valid,use_catalogue=False,config=CURRENT);controls=[]
try:
    print(json.dumps({'remaining_control_source_initialized':True,'elapsed':time.monotonic()-start}),flush=True)
    card=json.loads((ROOT/EXTERNAL_PATH).read_text())['cards'][0]
    try:live.native.registry.__class__([{'id':'independent_raw_SourceCard','type':'SourceCard','value':card}],extra_raw_types=live.native.registry.raw_types)
    except ValueError as e:controls.append({'name':'actual raw SourceCard sort registry rejection','status':'PASS','rejection':str(e),'checker_calls':0})
    else:raise AssertionError('raw SourceCard admitted')
    before=dict(live._pins);snapshot=live._snapshot
    try:live.source_proposals('Gamma Mellin contour residue',[],limit=4)
    except ValueError as e:assert 'literal' in str(e)
    else:raise AssertionError('nonliteral reading scope accepted')
    assert dict(live._pins)==before and live._strict_source_extension is False
    controls.append({'name':'nonliteral selected scope rejects before permanent transition without pin mutation','status':'PASS'})
    envelope=live.propose(json.loads((ROOT/'search-examples/t361-graph-request.json').read_text()),max_steps=1)
    goal=envelope['translation']['goal']
    result=live.source_proposals('Gamma Mellin contour residue','mellin-residue-contour',limit=4)
    assert live._strict_source_extension and live._snapshot is snapshot
    assert result['selected_sources_checked_at_issuance'] is True and result['aliases_are_native_bindings'] is False
    assert any(not (ROOT/p).resolve().is_relative_to(ROOT) for p in before)
    assert dict(live._pins)=={**live._sealed_pins,**live._authorized_source_expansions}
    for p,h in result['issuance_reference_pins'].items():assert sha(ROOT/p)==h
    live.verify()
    controls.append({'name':'actual safe existing selected source scope preserves API with external prefix and permanent exact full SHA','status':'PASS','scope':'mellin-residue-contour','selected_cards':len(result['portfolio']),'selected_reference_count':len(result['issuance_reference_pins']),'external_prefix_retained':True,'new_pin_count':len(set(live._pins)-set(before)),'snapshot_resealed':False})
    if dict(live._pins)!=before:
        try:live.run(envelope,goal=goal,reviewer='independent operational review',evidence='old envelope after explicit source expansion',checker_budget=0)
        except ValueError as e:assert 'envelope pins' in str(e)
        else:raise AssertionError('old envelope survived changed source pins')
        controls.append({'name':'actual expanded source map invalidates old native envelope pins','status':'PASS','checker_calls':0})
    else:controls.append({'name':'actual selected references already covered; envelope pin-change premise not fabricated','status':'PASS'})
    # Execute no old theorem: callable replacement is a local software hostile.
    original=live.native.bind;live.native.bind=lambda *a,**k:None
    try:live.verify()
    except SnapshotRejected as e:assert 'callable identity' in str(e)
    else:raise AssertionError('changed native bind callable accepted')
    live.native.bind=original
    try:live.verify()
    except SnapshotRejected as e:assert 'complete reinitialization' in str(e)
    else:raise AssertionError('failed owner silently healed after method restoration')
    controls.append({'name':'real native callable replacement fails and restoration cannot heal owner','status':'PASS'})
    receipt={'schema':'Theory363IndependentRemainingRuntimeControls-v2','status':'PASS','authority':'new bounded actual API/native guards only; no63 query replay or old positive theorem construction','automatic_promotions':0,'extension_sha':EXTENSION_SHA,'source_query_invocations':0,'positive_native_executions':0,'native_checker_calls':0,'controls':controls,'elapsed_seconds':time.monotonic()-start,'code_sha':sha(Path(__file__)),'backend_sha':sha(ROOT/'apoly/theory363_live_search_current_v2.py')}
    (BASE/'remaining-controls-receipt-v2.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n');print(json.dumps({'status':'PASS','controls':len(controls),'elapsed':receipt['elapsed_seconds']}),flush=True)
finally:live.close()
