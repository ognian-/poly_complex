from pathlib import Path
import json,hashlib,gzip,datetime
D=Path(__file__).parent

def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def save(n,z):(D/n).write_text(json.dumps(z,indent=2,sort_keys=True)+'\n')
x=json.load(open(D/'new-discovery-questions-v1.json'));x['questions']=[q for q in x['questions'] if q['id'] not in ['t428-analytic-hollow-rounding-actual-work2-gram','t428-analytic-fixed-genus3-actual-character-placement']];x['questions'] += [
 dict(id='t428-analytic-hollow-rounding-actual-work2-gram',question='Normalize the new actual Work2 Jacobian/Q8 metric Gram to unit diagonal and test the2609.31389 hollow sign-rounding mechanism. Supply or avoid the imported cube-section distribution; compare a resulting signed-vector construction to the original Work2 constraints, not just an abstract normalized Gram.',tests=[9,59,64,70],watched_producers=['Work2-Jacobian-Gram','Q8-pullback-metric','2609.31389'],source=pin('../poly-assist/sources/arxiv/2609.31389/source/vaaler.tex'),status='pending-source-to-original-receiver-adapter',question_closed=False,automatic_promotions=0),
 dict(id='t428-analytic-fixed-genus3-actual-character-placement',question='The fixed genus3 quotient carries the literal k0 selected form but does not match the ten constant fourfold classes. Locate its actual marked character/tensor consumers and compare its degree4 trace with original integral marks; preserve the distinct elliptic quotient construction that does match the four non-Tate constants.',tests=[35,52,65,70,84,85],watched_producers=['octic-quotient-character-comparison','original24-Pham','geometric-compiler-marking'],producer=pin(D/'isotrivial-quotient-output-v1.json'),status='pending-marked-comparison',question_closed=False,automatic_promotions=0)]
save('new-discovery-questions-v1.json',x)
# Reconciled active-work estimate, not a stopwatch or inflated consumer count.
save('effort-v1.json',dict(schema='Theory428AnalyticEffortEstimate-v1',measurement='Retrospective coarse active-agent minute-equivalents; approximately35percent estimation uncertainty. Wall-clock CPU wait and concurrent peer work are not counted as active research.',substantive_agent_minutes_estimate=34,protected_paper_to_execution_minutes_estimate=20,protected_fraction_estimate=20/34,components=[dict(work='Actual geometric quotient maps, weighted beta-Haar exact/certified adapter and source mechanism',minutes=5,protected=True),dict(work='Full noncentral entropy and centralizer form proof, fresh noncommuting trace-power adapter',minutes=4,protected=True),dict(work='Fractional Gamma source integral, normalization and changed derivative controls',minutes=3,protected=True),dict(work='Relative Cartier/PD naturality and all-map truncation adapter',minutes=3,protected=True),dict(work='Actual NPT boundary/source BKM gradient and interval replacement',minutes=5,protected=True),dict(work='Physical all12 metrics/CK data, cable positive-cone obstruction, dependent reciprocal acquisition argument',minutes=7,protected=False),dict(work='Substantive strict-interface implementation, hostile execution and packet verification',minutes=5,protected=False),dict(work='Changed-donor mathematical comparisons and cross-line guard review',minutes=2,protected=False)],excluded='Reading alone, catalogue/provenance administration, copied consumer rows, unchanged replay, CPU waiting, peer/root work and future independent review receive no protected credit.',native_new_constructors=0,separately_callable_new_services=6,distinct_mathematical_families=8,additional_source_companion_independent_credit=0,automatic_promotions=0))
# Every runtime dependency is pinned alongside the contracts; old source files remain unchanged.
checks=[]
for c in json.load(open(D/'candidate-contracts-v1.json'))['contracts']:
 for key in ['code','request','positive_output','changed_request','changed_output','validation']:
  p=c[key];assert pin(p['path'])==p,(c['id'],key)
 checks.append(c['id'])
V=json.load(open('campaign-code/theory428/opening-engineering/projection-v2/analytic-view-v1.json'));T=json.load(open(D/'per-test-results-v1.json'))['tests'];assert [r['ordinal']for r in T]==V['ordinals'];assert len(T)==25
for f,k,count in [('literal-results-v1.json.gz','rows',1450),('source-consumer-results-v1.json.gz','rows',336),('discovery-consumer-results-v1.json.gz','rows',2314),('discussion-consumer-results-v1.json','rows',3)]:
 b=(D/f).read_bytes();z=json.loads(gzip.decompress(b)if f.endswith('.gz')else b);assert len(z[k])==count
assert len(json.load(open(D/'proposed-records-v1.json'))['records'])==8
assert all(not r['full_parent_closed'] for r in T)
# Resolve reference manifests and pointers recursively in the owned JSON/gzip packet.
seen={};parsed={};refcount=0
for f in D.glob('*'):
 if f.suffix not in ['.json','.gz']or f.name in ['seal-v1.json','validation-v1.json']:continue
 try:z=json.loads(gzip.decompress(f.read_bytes())if f.suffix=='.gz'else f.read_bytes())
 except ValueError:continue
 def visit(v):
  global refcount
  if isinstance(v,dict):
   if set(['path','bytes','sha256'])<=set(v):
    pp=v['path']
    if pp not in seen:seen[pp]=pin(pp)
    actual=seen[pp];assert all(actual[k]==v[k]for k in ['bytes','sha256']),(f,pp)
   if 'manifest'in v and 'json_pointer'in v:
    pp=Path(v['manifest']['path'])
    if pp not in parsed:
     bb=pp.read_bytes();parsed[pp]=json.loads(gzip.decompress(bb)if pp.suffix=='.gz'else bb)
    o=parsed[pp]
    for key in v['json_pointer'].split('/')[1:]:
     key=key.replace('~1','/').replace('~0','~');o=o[int(key)]if isinstance(o,list)else o[key]
    refcount+=1
   for w in v.values():visit(w)
  elif isinstance(v,list):
   for w in v:visit(w)
 visit(z)
save('validation-v1.json',dict(schema='Theory428AnalyticValidation-v1',status='PASS',services=checks,public_calls=42,positive_changed_calls=12,hostile_calls=30,tests=25,literal_bindings=1450,discovery_consumers=2314,source_consumers=336,discussion_consumers=3,mathematical_families=8,exact_references_resolved=refcount,dependency_files_verified=len(seen),original_parent_closures=0,automatic_promotions=0))
files=[pin(p)for p in sorted(D.rglob('*'))if p.is_file()and p.name!='seal-v1.json'and'__pycache__'not in p.parts]
save('seal-v1.json',dict(schema='Theory428AnalyticAdvisorySeal-v1',time=datetime.datetime.now(datetime.timezone.utc).isoformat(),status='SEALED-ADVISORY-ROOT-REVIEW-REQUIRED',files=files,validation=pin(D/'validation-v1.json'),records=pin(D/'proposed-records-v1.json'),full_parent_closed=False,root_adjudicated=False,automatic_promotions=0))
print('PASS sealed',len(files),'files;',refcount,'exact references;',len(seen),'dependency files')
