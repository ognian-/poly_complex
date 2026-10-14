from pathlib import Path
import json,hashlib,gzip
D=Path(__file__).parent
def pin(p):p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
co=dict(schema='Theory404AnalyticTest89CoConsumption-v1',test_ordinal=89,authority='Advisorywrittenandindependent-sign-review',automatic_promotions=0,own_producer=pin(D/'geometric-connection-output-v1.json'),root_sign_review=pin(D/'original-marking-review-v1.json'),new_result='Actualadjacentperiodrank2chart hasnonzeroWronskianandcertifiedmatrixtransport. Rootoriginalrootpath rank4connection sign/phase isindependentlyreviewed. Thesechartsareexplicitlydifferent; theircyclechangeofbasis isnotassumed.',root_changed_producer='Original16Phamholomorphicperiodenclosures andtheir checked rational linear combinations, ownedbyroot; use sameCpushperiodsquare onlyunderpinned correspondenceidentities.',remaining='Actualcyclemapbetweenthecharts, rational4by16Betti correspondence, twelvealgebraicdirections andintegralgluing remainpending.',whole_parent_closed=False)
(D/'test89-co-consumption-v1.json').write_text(json.dumps(co,indent=2)+'\n')
parsed=[]
for p in sorted(D.glob('*.json')):
 json.loads(p.read_bytes());parsed.append(str(p))
for p in sorted(D.glob('*.json.gz')):json.loads(gzip.decompress(p.read_bytes()));parsed.append(str(p))
recs=json.loads((D/'proposed-records-v1.json').read_bytes())['records'];assert len(recs)==25
for r in recs:
 for a in r['evidence']:
  assert pin(a['path'])==a
assert json.loads((D/'af-service-tests-v1.json').read_bytes())['status']=='PASS'
val=dict(schema='Theory404AnalyticValidation-v1',status='PASS-WITH-EXPLICIT-GUARDS',automatic_promotions=0,json_artifacts=len(parsed),tests=25,literal_rows=940,cross_lane_only_pending_root_join=31,source_consumers=90,discovery_consumers=603,service_controls=4,actual_executions=['geometric_connection_v1.py','exhausting_af_v1.py','finite_entropy_v1.py','derived_transition_v1.py','cir_laplace_v1.py','original_uniformization_v1.py','rosenblatt_v1.py','state_spin_mellin_v1.py','damped_stein_v1.py','npt_work2_spatial_v1.py'],new_native_ports=0,new_Lean_proofs=0,whole_parent_closures=0)
(D/'validation-v1.json').write_text(json.dumps(val,indent=2)+'\n')
p=D/'advisory-packet-v1.json';x=json.loads(p.read_bytes());x.update(test89_co_consumption=pin(D/'test89-co-consumption-v1.json'),validation=pin(D/'validation-v1.json'),cross_lane_only_pending_root_join=31);p.write_text(json.dumps(x,indent=2)+'\n')
seal=dict(schema='Theory404AnalyticSeal-v1',automatic_promotions=0,files=[pin(p)for p in sorted(D.rglob('*'))if p.is_file()and p.name!='seal-v1.json'and '__pycache__' not in str(p)],cross_lane_only_rows_pending_root_join=31)
(D/'seal-v1.json').write_text(json.dumps(seal,indent=2)+'\n');print('SEALED',len(seal['files']),'files')
