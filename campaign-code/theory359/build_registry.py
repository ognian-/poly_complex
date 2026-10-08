"""Root reviewed literal registrations; no inferred operands or authority promotion."""
import json
from pathlib import Path
from hashlib import sha256
R=Path(__file__).resolve().parents[2]
def pin(p):return {'path':p,'sha256':sha256((R/p).read_bytes()).hexdigest()}
def write(p,v):
 q=R/p;q.parent.mkdir(parents=True,exist_ok=True);raw=json.dumps(v,indent=2,sort_keys=True)+'\n'
 if q.exists() and q.read_text()!=raw:raise ValueError('refuse changed existing artifact: '+p)
 q.write_text(raw)
# Each profile addresses an actual supplied mathematical receiver; companion profiles are one family.
profiles=[
 ('aligned-star','actual-aligned-star-flow','ActualAlignedStarFlowInput359','ActualAlignedStarFlowConstruction359','campaign-code/theory359/work2/changed-star-input.json','theory359-work2-adjudication.md',['Work2','correction','aligned star','coefficient cap','coupled optimum']),
 ('chosen-higher','actual-chosen-work2-higher','ActualChosenWork2HigherInput359','ActualChosenWork2HigherConstruction359','campaign-code/theory359/work2-native/higher-input.json','theory359-work2-adjudication.md',['Work2','group','F14','Z4','higher','Koszul','filtration']),
 ('full-log-metric','actual-snc-full-log-metric','ActualSNCFullLogMetricInput359','ActualSNCFullLogMetricConstruction359','campaign-code/theory359/metric/full-log-metric-input.json','theory359-metric-moment.md',['poly','object','full metric','Jacobian','energy','domain']),
 ('local-moment','actual-snc-local-moment','ActualSNCLocalMomentInput359','ActualSNCLocalMomentConstruction359','campaign-code/theory359/metric/exact-local-moment-input.json','theory359-metric-moment.md',['categorical','Kahler','moment','Lagrangian','action graph','compiler']),
 ('gamma-trace-3','actual-snc-original-gamma-trace','ActualSNCGammaTraceInput359','ActualSNCGammaTraceConstruction359','campaign-code/theory359/metric/original-gamma-trace-3-input.json','theory359-metric-moment.md',['Gamma','RDIC','FoxH','trace','Mellin','critical time']),
 ('gamma-trace-4','actual-snc-original-gamma-trace','ActualSNCGammaTraceInput359','ActualSNCGammaTraceConstruction359','campaign-code/theory359/metric/original-gamma-trace-4-input.json','theory359-metric-moment.md',['Gamma','RDIC','FoxH','trace','Mellin','trace class']),
 ('elliptic-infinity','actual-snc-elliptic-tube','ActualSNCEllipticTubeInput359','ActualSNCEllipticTubeConstruction359','campaign-code/theory359/elliptic-native/elliptic-infinity-input.json','theory359-period-adjudication.md',['poly','elliptic','Beta','Gamma','period','CM','Hodge','Pochhammer']),
 ('elliptic-noncancelling','actual-snc-elliptic-tube','ActualSNCEllipticTubeInput359','ActualSNCEllipticTubeConstruction359','campaign-code/theory359/elliptic-native/elliptic-noncancelling-input.json','theory359-period-adjudication.md',['poly','elliptic','period','noncancelling','CM','Hodge','Weierstrass']),
 ('hermitian-gram','actual-hermitian-fourfold-lattice','ActualHermitianFourfoldInput359','ActualHermitianFourfoldConstruction359','campaign-code/theory359/field-measure/hermitian-gram-input.json','theory359-field-measure-adjudication.md',['Hermitian','fourfold','plane','Gram','saturation','F4','Hodge']),
 ('hermitian-thickness','actual-hermitian-fourfold-lattice','ActualHermitianFourfoldInput359','ActualHermitianFourfoldConstruction359','campaign-code/theory359/field-measure/hermitian-finite-thickness-input.json','theory359-field-measure-adjudication.md',['Hermitian','Gram','finite thickness','Nygaard','valuation','integral']),
 ('milnor-degree2','actual-inseparable-milnor-product','ActualInseparableMilnorInput359','ActualInseparableMilnorConstruction359','campaign-code/theory359/field-measure/milnor-degree2-input.json','theory359-field-measure-adjudication.md',['field','Milnor','inseparable','degree2','object','residue','OpenAI009']),
 ('direct-cube-prior','actual-upper-sphere-cube-prior','ActualUpperSphereCubePriorInput359','ActualUpperSphereCubePriorConstruction359','campaign-code/theory359/field-measure/direct-cube-prior-input.json','theory359-field-measure-adjudication.md',['object','metric','direct cube','prior','dyadic','OpenAI140']),
 ('hermitian-galois-norm','actual-hermitian-galois-norm','ActualHermitianGaloisNormInput359','ActualHermitianGaloisNormConstruction359','campaign-code/theory359/descent/native-input.json','theory359-descent-adjudication.md',['Hermitian','Galois','norm','descent','retained splitting','cycle','compiler'])]
oldm=json.loads((R/'adjudication/theory358/manifest.json').read_text())
oldrows=(R/oldm['records']['path']).read_bytes();new=[];pins={r['path']:r for r in oldm['pins']}
for profile,interface,insort,outsort,input_path,proof,tags in profiles:
 base='search-examples/t359-'+profile;obj='input_t359_'+profile
 write(base+'-inputs.json',[{'id':obj,'type':insort,'value':json.loads((R/input_path).read_text())}])
 write(base+'-goal.json',{'label':interface,'output_type':outsort,'accepted_statuses':['constructed'],'alternatives':[{'rule':interface,'inputs':[{'object':obj}]}]})
 write(base+'-request.json',{'interface':interface,'inputs':[obj]})
 native={'profile':profile,'interface':interface,'input_sort':insort,'output_sort':outsort,'input_path':base+'-inputs.json','goal_path':base+'-goal.json','request_path':base+'-request.json'}
 new.append({'schema':'Theory359ManualReceiverBinding-v1','id':'t359-binding-'+profile,'title':'Actual '+profile+' construction','receiver':'literal '+insort,'tags':tags,'native_binding':native,'evidence':[pin(proof),pin(input_path)],'guards':['actual literal operands, retained marking/domain/trace/branch/coefficient/field choices','finite ingress separate from written theorem','fixture lattice invariants not universal native constants','no input inference or standing gate cast'],'authority_class':'independently reconstructed exact finite constructor plus explicitly scoped written realization','source_card_cast':False,'universal_benchmark_discharge':False,'residual':'Full parent scope retained in theory359-commitment-adjudication.json','adjudicated_by':'root','automatic_promotions':0})
 for p in [proof,input_path]+[native[k]for k in ['input_path','goal_path','request_path']]:pins[p]=pin(p)
rows_path='adjudication/theory359/records.jsonl';q=R/rows_path;q.parent.mkdir(parents=True,exist_ok=True);q.write_bytes(oldrows+''.join(json.dumps(r,sort_keys=True)+'\n' for r in new).encode())
write('adjudication/theory359/manifest.json',{'schema':'Theory359ManualReceiverRegistry-v1','parent_manifest':pin('adjudication/theory358/manifest.json'),'inherited_records':46,'new_records':13,'record_count':59,'native_interfaces':10,'records':pin(rows_path),'pins':list(pins.values()),'adjudicated_by':'root','automatic_promotions':0})
write('campaign-code/theory359/native-profiles.json',{'schema':'Theory359LiteralProfiles-v1','profiles':new,'companion_receipts_not_independent_families':True,'automatic_promotions':0})
print('PASS59 registrations preserving exact46-row prefix;13profiles/10ports')
