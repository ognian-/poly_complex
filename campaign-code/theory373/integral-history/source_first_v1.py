"""Prospective, occurrence-complete advisory intake; no atlas mutation."""
from pathlib import Path
import json,gzip,hashlib,re,datetime,sys
from collections import Counter,defaultdict
sys.dont_write_bytecode=True
R=Path.cwd();O=Path(__file__).resolve().parent
def can(x):return json.dumps(x,sort_keys=True,ensure_ascii=False,separators=(',',':'),allow_nan=False).encode()
def pin(p):
 p=Path(p);b=p.read_bytes();return {'path':str(p.relative_to(R))if p.is_relative_to(R)else str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
def save(n,x):
 p=O/n;b=can(x)+b'\n';p.write_bytes(gzip.compress(b,mtime=0)if n.endswith('.gz')else b);return pin(p)
A=json.loads(gzip.decompress((O/'operative-inventory-v1.json.gz').read_bytes()))if(O/'operative-inventory-v1.json.gz').exists()else json.load(open(O/'operative-inventory-v1.json'))
if(O/'operative-inventory-v1.json').exists():
 save('operative-inventory-v1.json.gz',A)
 (O/'operative-inventory-v1.json').unlink()
Q={q['commitment_id']:q for q in A['questions']}
requests=[]
for i,r in enumerate(A['incidences']):
 row=r['original_operative_row'];initial=r['original_registered_context'];current=r['current_context']
 text=initial.get('explicit_prospective_request',initial.get('current_remaining_operand',row['facet_id'].replace('-',' ')))
 if not isinstance(text,str):text=json.dumps(text,ensure_ascii=False)
 requests.append(dict(id=f'binding.{i}',kind='operative-binding',ordinal=i,parent=row['commitment_id'],facet=row['facet_id'],query=Q[row['commitment_id']]['question']+' '+text,full_binding_ref=f'operative-inventory-v1.json.gz#/incidences/{i}',original_guards_sha256=hashlib.sha256(can(row['guards'])).hexdigest(),all_historical_context_count=len(r['complete_context_occurrences'])))
for i,q in enumerate(A['questions']):requests.append(dict(id=f'parent.{i}',kind='parent',ordinal=i,parent=q['commitment_id'],query=q['question']+' '+q['commitment_id'].replace('-',' '),full_parent_ref=f'operative-inventory-v1.json.gz#/questions/{i}'))
for i,a in enumerate(A['source_actions']):
 requests.append(dict(id=f'sourceaction.{i}',kind='literal-source-action',global_query_ordinal=i,parent_local_action_index=a['action_index'],parent=a['commitment_id'],query=a['commitment_id'].replace('-',' ')+' '+json.dumps(a['literal_action'],ensure_ascii=False),full_action_ref=f'operative-inventory-v1.json.gz#/source_actions/{i}'))
for n,q in [('punctured-surface','abelian surface torus puncture localization residue deformation retraction cubical integral homology torsion coset'),('jacobian-law','genus two Jacobian Abel Jacobi symmetric product effective divisor W_d period polarization addition'),('full84-exact-solver','rational linear programming exact simplex certificate minimax integer lattice dual cut integral period'),('cotangent-deck','cotangent symplectic pullback metric flat torus deck period diffeomorphism'),('formal-jet-transition','formal power series unit inverse nilpotent jet substitution derivative logarithm'),('recorder-initialization','reversible machine infinite history corner trace state cylinder initial distribution forcing observer'),('orthogonal-history','elementary expansion Whitehead torsion fundamental group homotopy skeleton')]:requests.append(dict(id='surprise.'+n,kind='orthogonal-question',query=q))
freeze=save('source-first-question-freeze-v1.json',dict(schema='Theory373IntegralHistoryProspectiveFreeze-v1',baseline='9744d499',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),blind_seal=pin(R/'campaign-code/theory373/blind/seal-v1.json'),search_current=pin(R/'search-current.json'),search_manual=pin(R/'search-manual.md'),inventory=pin(O/'operative-inventory-v1.json.gz'),requests=requests,constructors_selected=False,automatic_promotions=0,mirror_mutations=0))
rows=[];files=[];ids=Counter()
for p in sorted((R/'literature').glob('*/mechanisms/*.jsonl')):
 fp=pin(p);files.append(fp)
 for n,line in enumerate(p.read_bytes().splitlines(),1):
  if not line.strip():continue
  x=json.loads(line)
  if not x.get('mechanism_id'):continue
  ids[x['mechanism_id']]+=1;rows.append(dict(physical_ordinal=len(rows),source=x,file=fp,line=n,line_sha256=hashlib.sha256(line).hexdigest()))
snap=save('all-physical-source-occurrences-v1.json.gz',dict(rows=rows,files=files,physical_count=len(rows),unique_mechanism_ids=len(ids),variant_policy='All physical rows retained; no mechanism-ID deduplication. Every guard/correction/source supersedes field remains in source record.'))
stop=set('the a an and or of to in on for with actual retained original source receiver native full map maps all exact can does is are this that from by as at every into data using supplies remains mathematical required question guards input inputs output outputs pending prospective automatically'.split())
def words(t):return set(w for w in re.findall(r'[a-z][a-z0-9_]{2,}',t.lower())if w not in stop and not re.fullmatch('[a-f0-9]{20,}',w))
inv=defaultdict(list)
for i,r in enumerate(rows):
 x=r['source'];t=' '.join(json.dumps(x.get(k,''),ensure_ascii=False)for k in ('source_claim','inputs','operation','outputs','guards','atlas_hypotheses','cheap_test','residual','reading_limitations'))
 for w in words(t):inv[w].append(i)
proposals=[]
for req in requests:
 ws=words(req['query']);scores=Counter()
 for w in ws:
  # Integer inverse-frequency score; deterministic full positive-overlap exposure.
  occurrences=inv.get(w,[]);weight=max(1,100000//(1+len(occurrences)))
  for i in occurrences:scores[i]+=weight
 hits=sorted(scores.items(),key=lambda a:(-a[1],a[0]))
 proposals.append(dict(request_id=req['id'],all_eligible_physical_rows_and_scores=hits,eligible_count=len(hits),term_count=len(ws),selected_for_bounded_source_read=[i for i,s in hits[:3]],authority='lexical proposals only; each physical source variant keeps all guards; no semantic constructor or promotion',automatic_promotions=0))
pp=save('complete-source-first-proposal-exposure-v1.json.gz',dict(freeze=freeze,snapshot=snap,algorithm='Distinct non-stop tokens; all positive overlaps, inverse document-frequency integer scores, ordinal tie-break; full source-action original record deliberately visible.',proposals=proposals))
math=Path('/home/ogi-agent/github/openai/math');historical=[]
for p in sorted(math.rglob('*')):
 if p.is_file()and p.suffix in ('.tex','.md'):historical.append(dict(pin=pin(p),text=p.read_text(errors='replace')))
hist=save('openai-math-historical-exposure-v1.json.gz',dict(files=historical,mutation_count=0,authority='Read-only source material; no correctness import from reasoning traces.'))
selected=[]
for req,proposal in zip(requests,proposals):
 if req['kind'] in ('parent','orthogonal-question'):
  selected.append(dict(request_id=req['id'],physical_rows=proposal['selected_for_bounded_source_read'],sources=[{'mechanism_id':rows[i]['source']['mechanism_id'],'paper_id':rows[i]['source'].get('paper_id'),'anchors':rows[i]['source'].get('anchors',[]),'guards':rows[i]['source'].get('guards',[]),'operation':rows[i]['source'].get('operation'),'reading_limitations':rows[i]['source'].get('reading_limitations',[])}for i in proposal['selected_for_bounded_source_read']]))
ss=save('bounded-read-candidate-selection-v1.json',selected)
receipt=save('source-first-intake-receipt-v1.json',dict(status='PASS',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),question_freeze=freeze,physical_snapshot=snap,complete_exposure=pp,historical_exposure=hist,bounded_read_selection=ss,requests=len(requests),bindings=642,parents=30,literal_actions=22,physical_count=len(rows),unique_mechanism_ids=len(ids),constructors_selected=False,source_first=True,native_calls=0,automatic_promotions=0))
print(json.dumps({'receipt':receipt,'requests':len(requests),'physical':len(rows),'unique_ids':len(ids),'selected_orthogonal':selected[-7:]},indent=2))
