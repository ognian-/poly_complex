"""Exact token inspection only; no Source creation, route execution, or atlas mutation."""
import hashlib, json
from pathlib import Path
OUT=Path(__file__).resolve().parent
ROOT=OUT.parents[2]
CLIENTS={
'CH':['SelectedHodgeClass','FilteredPeriodPacket','ChowCarrier','PositivityWall','CycleClassMap','AlgebraicCycleFamily','FilteredPeriodComparison','GlobalAlgebraicCycleRealization'],
'CK':['ResponseJet','OperationalHigherDiagram','HarmonicCarrier','MomentPacket','OffDiagonalResponse','GeometricMorphism','SameObjectComparison','NonlinearMomentCorrespondence','NativeCategoricalKahlerComparison'],
'DL':['ActionGroupoid','BuildingApartment','CartanDefect','TraceRankPacket','EquivariantChainMap','MeasurableBoundaryMap','GlobalBuildingMorphism','RigidityRealization','EquivariantGlobalization'],
'CP':['CondensedObject','FiniteFreeComparison','SolidBaseChange','PerfectoidTower','FiniteFreeCondensedComparison','TensorLimitExchange','PerfectoidRealization','PerfectoidComparisonNerve']}
TOKENS=set(sum(CLIENTS.values(),[]))
pins={}
def pin(path):
    b=(ROOT/path).read_bytes(); pins[path]={'path':path,'sha256':hashlib.sha256(b).hexdigest(),'bytes':len(b)}; return b

def load_grammar(path):
    x=json.loads(pin(path)); rows=[]
    if 'parent_manifest' in x: rows=load_grammar(x['parent_manifest'])
    else:
        base=x['parent']; rows=[{'source':base,'ordinal':i,'declaration':p} for i,p in enumerate(json.loads(pin(base))['productions'])]
    delta=x['delta_path']
    for line in pin(delta).splitlines():
        r=json.loads(line); rows.append({'source':delta,'ordinal':r['ordinal'],'declaration':r['payload']})
    return rows

start='atlas-deltas/theory368/grammar-manifest.json'
rows=load_grammar(start)
results={}
for token in sorted(TOKENS):
    hits=[]
    for row in rows:
        d=row['declaration']; fields=[]
        if d.get('output_sort')==token: fields.append('output_sort')
        if token in d.get('input_sorts',[]): fields.append('input_sorts')
        if fields: hits.append(dict(row,matched_fields=fields))
    results[token]={'status':'declared-as-exact-production-sort' if hits else 'undeclared-in-pinned-native-grammar','declarations':hits,'native_binding_admitted':False}
# Pin the immutable current-written overlays without inspecting their mathematical content.
for path in ['atlas-deltas/theory368/atlas/manifest.json','atlas-deltas/theory393/grammar-manifest.json','atlas-deltas/theory393/atlas/manifest.json','theory368-coordinate-delta.json','adjudication/theory267/operational-records-v1.jsonl.gz']:
    pin(path)
(OUT/'declaration-pins-v1.json').write_text(json.dumps({'baseline':'1de56b21e6de4e137d03a96f2298ccbffeb529f3','native_grammar':start,'files':list(pins.values())},indent=2)+'\n')
(OUT/'declaration-probes-v1.json').write_text(json.dumps({'schema':'ExactGrammarTokenProbe-v1','grammar':start,'production_count':len(rows),'clients':CLIENTS,'tokens':results,'declaration_semantics':'Exact input/output sort occurrence in a native grammar production. Historical semantic_executable flags do not establish a current native binding. Missing tokens are declaration debt, never mathematical impossibility.','automatic_promotions':0},indent=2)+'\n')
print(json.dumps({c:{t:len(results[t]['declarations']) for t in ts} for c,ts in CLIENTS.items()},indent=2))
