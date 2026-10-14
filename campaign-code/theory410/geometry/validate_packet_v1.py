from pathlib import Path
import json,hashlib,ast
D=Path(__file__).parent
pins={};fail=[];count=0
# Validate current packet-created pins. Old full inherited guards contain separately qualified history and are not silently rewritten.
def walk(o):
 global count
 if isinstance(o,dict):
  if 'path'in o and'sha256'in o and'bytes'in o:
   p=Path(o['path']);pins[(str(p),o['sha256'])]=o
  for k,v in o.items():
   if k not in ['inherited_guards','original_test','exact_remaining_clause_refs']:walk(v)
 elif isinstance(o,list):
  for v in o:walk(v)
for p in D.glob('*.json'):
 try:o=json.load(open(p));count+=1
 except Exception as e:fail.append([str(p),str(e)]);continue
 if p.name in ['packet-v1.json','proposed-records-v1.json','crosslane-producer-consumption-v1.json','root-Chow-producer-consumption-v1.json','Work2-actual-mixed-maps-consumption-v1.json','root-common-conic-producer-consumption-v1.json','source-read-pins-v1.json','literal-binding-handoff-v1.json','literal-variant-handoff-v1.json','source-consumer-passes-v1.json','discovery-consumer-passes-v1.json','watched-producer-passes-v1.json','new-source-followups-v1.json','trajectory-export-v1.json']:walk(o)
for (p,h),o in pins.items():
 b=Path(p).read_bytes()
 if hashlib.sha256(b).hexdigest()!=h or len(b)!=o['bytes']:fail.append([p,'pin mismatch'])
scriptpins=[]
for p in D.glob('*.py'):
 ast.parse(p.read_text());b=p.read_bytes();scriptpins.append({'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()})
files=[p for p in D.rglob('*')if p.is_file()];large=[str(p)for p in files if p.stat().st_size>=100_000_000];assert not large
coverage=json.load(open(D/'coverage-validation-v1.json'));assert [coverage[k]for k in ['tests','owned_literal_bindings','watched_producers','discovery_consumers','source_consumers']]==[27,609,1003,802,156]
effort=json.load(open(D/'effort-ledger-v1.json'));assert effort['actual_estimated_paper_implementation']>=30 and effort['actual_estimated_paper_implementation']>=.25*effort['actual_estimated_total']
owned=json.load(open(D/'literal-binding-handoff-v1.json'))['rows'];outof=[r['predecessor_row_index']for r in owned if not r['current_receiver_passes']];assert len(outof)==25 and all(r['crosslane_only_changed_producer_guard']['current_owner_integration_required']for r in owned if not r['current_receiver_passes'])
assert not fail,fail
out={'schema':'Theory410GeometryFinalValidation-v1','status':'PASS','json_files_parsed':count,'unique_current_pins_checked':len(pins),'scripts':scriptpins,'all_artifacts_under_100MB':True,'largest_bytes':max(p.stat().st_size for p in files),'counts':coverage,'out_of_lane_owned_binding_indices':outof,'out_of_lane_guard':'Current owners must supply their passes during root continuity integration. Geometry preserved literalpredicates andreceiverdecisions withzeroindependentexecutioncredit.','planned_vs_actual_effort':[90,30,effort['actual_estimated_total'],effort['actual_estimated_paper_implementation']],'mathematical_validation':'Exactresearchprogramoutputs andfullwrittenproofs supplied. Independentreview is pending; thisvalidation checks packaging/pins/syntax/counts, not theoremtruth.','automatic_promotions':0}
(D/'final-validation-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS final geometry pins',len(pins),'counts all;maxbytes',out['largest_bytes'])
