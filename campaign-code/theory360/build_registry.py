"""Root-specified literal registrations; install only after mathematical review."""
import json,hashlib
from pathlib import Path
R=Path(__file__).resolve().parents[2]
def read(p):return json.loads((R/p).read_text())
def pin(p):return {'path':p,'sha256':hashlib.sha256((R/p).read_bytes()).hexdigest()}
def write(p,v):
 q=R/p;q.parent.mkdir(parents=True,exist_ok=True);raw=json.dumps(v,indent=2,sort_keys=True)+'\n'
 if q.exists()and q.read_text()!=raw:raise ValueError('refuse frozen mutation '+p)
 q.write_text(raw)
P='theory360-period-adjudication.md';W='theory360-work2-adjudication.md';M='theory360-mellin-support.md'
profiles=[
 ('triple-identity','actual-triple-pochhammer','ActualTriplePochhammerInput360','ActualTriplePochhammerConstruction360','campaign-code/theory360/period-hodge/native-input-identity.json',P,['poly','Hodge','compiler','period','Gamma','Pochhammer','surface','integral']),
 ('triple-projective','actual-triple-pochhammer','ActualTriplePochhammerInput360','ActualTriplePochhammerConstruction360','campaign-code/theory360/period-hodge/native-input-projective.json',P,['poly','period','projective','resonance','weight','deck','84']),
 ('two-star','actual-balanced-two-star','ActualTwoStarInput360','ActualTwoStarConstruction360','campaign-code/theory360/group-higher/balanced-two-star-input.json',W,['Work2','correction','two star','balanced','sharp','Hall','coupled']),
 ('d8-filtration','actual-d8-integral-filtration','ActualD8FiltrationInput360','ActualD8FiltrationConstruction360','campaign-code/theory360/group-higher/d8-integral-filtration-input.json',W,['Work2','group','nonabelian','integral','H series','filtration','augmentation']),
 ('d8-cover','actual-work2-d8-cover','ActualWork2D8CoverInput360','ActualWork2D8CoverConstruction360','campaign-code/theory360/group-higher/work2-d8-cover-input.json',W,['Work2','group','cover','F14','D8','higher','compiler','commutator']),
 ('mellin-positive','actual-original-clock-mellin','ActualOriginalClockMellinInput360','ActualOriginalClockMellinConstruction360','campaign-code/theory360/root/mellin-positive-input.json',M,['Gamma','FoxH','Mellin','original clock','moment','inversion','positive']),
 ('mellin-zero','actual-original-clock-mellin','ActualOriginalClockMellinInput360','ActualOriginalClockMellinConstruction360','campaign-code/theory360/root/mellin-zero-input.json',M,['Gamma','Mellin','constant','zero','support']),
 ('mellin-operator','actual-original-clock-mellin','ActualOriginalClockMellinInput360','ActualOriginalClockMellinConstruction360','campaign-code/theory360/root/mellin-operator-input.json',M,['poly','RDIC','Gamma','FoxH','Mellin','spectral gap','Bochner','operator']),
 ('complex-support','actual-complex-deck-support','ActualComplexDeckSupportInput360','ActualComplexDeckSupportConstruction360','campaign-code/theory360/root/complex-support-input.json',M,['Gamma','RDIC','complex','entangled','ancilla','support','entropy']),
 ('complex-large-ancilla','actual-complex-deck-support','ActualComplexDeckSupportInput360','ActualComplexDeckSupportConstruction360','campaign-code/theory360/root/complex-large-ancilla-input.json',M,['Gamma','RDIC','complex','ancilla','finite','sparse','support'])]
old=read('adjudication/theory359/manifest-v2.json');oldraw=(R/old['records']['path']).read_bytes();pins={r['path']:r for r in old['pins']};rows=[]
for profile,interface,ins,out,inp,proof,tags in profiles:
 base='search-examples/t360-'+profile;obj='input_t360_'+profile
 write(base+'-inputs.json',[dict(id=obj,type=ins,value=read(inp))])
 write(base+'-goal.json',dict(label=interface,output_type=out,accepted_statuses=['constructed','obstructed'],alternatives=[dict(rule=interface,inputs=[dict(object=obj)])]))
 write(base+'-request.json',dict(interface=interface,inputs=[obj]))
 native=dict(profile=profile,interface=interface,input_sort=ins,output_sort=out,input_path=base+'-inputs.json',goal_path=base+'-goal.json',request_path=base+'-request.json')
 rows.append(dict(schema='Theory360ManualReceiverBinding-v1',id='t360-binding-'+profile,title='Actual '+profile+' construction',receiver='literal '+ins,tags=tags,native_binding=native,evidence=[pin(proof),pin(inp)],guards=['strict literal actual operands and exactcoefficients/branch/orientation/deck/trace/domain','rankdeficiency and integralproducerindex retained','written realization separate from exact native arithmetic','no sourcecard or standingtarget cast; no automatic adapter'],authority_class='root-adjudicated scoped written proofs and independently reconstructed finite inputs',source_card_cast=False,universal_benchmark_discharge=False,residual='Full original parents/facets retained in theory360-commitment-adjudication.json',adjudicated_by='root',automatic_promotions=0))
 for p in [proof,inp]+[native[k]for k in ['input_path','goal_path','request_path']]:pins[p]=pin(p)
p='adjudication/theory360/records.jsonl';q=R/p;q.parent.mkdir(parents=True,exist_ok=True);newraw=oldraw+''.join(json.dumps(r,sort_keys=True)+'\n'for r in rows).encode();assert not q.exists();q.write_bytes(newraw)
write('adjudication/theory360/manifest.json',dict(schema='Theory360ManualReceiverRegistry-v1',parent_manifest=pin('adjudication/theory359/manifest-v2.json'),inherited_records=59,new_records=10,record_count=69,new_native_interfaces=6,records=pin(p),pins=list(pins.values()),adjudicated_by='root',automatic_promotions=0))
write('campaign-code/theory360/native-profiles.json',dict(schema='Theory360LiteralProfiles-v1',profiles=rows,companion_receipts_not_independent_families=True,automatic_promotions=0))
print('Prepared69bindings; exact59prefix;10profiles/6ports')
