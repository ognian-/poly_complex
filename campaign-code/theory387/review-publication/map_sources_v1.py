"""Advisory source/receiver associations, explicitly selected after source review."""
from pathlib import Path
import gzip,hashlib,json,re
R=Path(__file__).resolve().parents[3];D='campaign-code/theory387/';B=R/D;O=B/'review-publication'
def read(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return json.loads(gzip.decompress(b)if p.suffix=='.gz'else b)
def pin(p):
 p=Path(p);p=p if p.is_absolute()else R/p;b=p.read_bytes();return dict(path=str(p.relative_to(R)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def norm(x):
 if isinstance(x,dict):
  if {'path','bytes','sha256'}<=x.keys():
   p=Path(x['path'])
   if p.is_absolute()and p.is_relative_to(R):return dict(x,path=str(p.relative_to(R)))
  return {k:norm(v)for k,v in x.items()}
 if isinstance(x,list):return[norm(v)for v in x]
 return x
def ptr(p,q):return dict(manifest=pin(p),json_pointer=q,full_record_preserved=True)
def at(x,p):
 for bit in p.strip('/').split('/'):x=x[int(bit)]if isinstance(x,list)else x[bit]
 return x
s=read(B/'root/selected-records-input-v2.json')['records'];bytest={r.get('test_ordinal'):r['id']for r in s if r.get('test_ordinal')};byid={r['id']:r for r in s}
# Receiver choice is explicit and reviewed; neither parent overlap nor search score selects it.
mapping={0:[19],1:[19],2:[22],3:[7],4:[45],5:[9],6:[34],7:[12],8:[5],9:[46],10:[23,24,32,33],11:[20],12:[25],13:[27],14:[30],15:[53],16:[53],17:[53],18:[53],19:['t387-integral-chain-metric-cancellation'],20:[27],21:[42],22:[52],23:[14],24:[44],25:[37],26:[38],27:[44],28:[14],29:[41],30:[3],31:[29],32:[4],33:[6],34:[2],35:[22],36:[21],37:[47],38:[12],39:[35],40:[12],41:[29],42:[17],43:[39],44:[40],45:[10]}
# These are bounded source applications beside, rather than enlargements of, the main clause.
adjunct={2,13,15,16,17,18,19,20,22,23,28,31,32}
# Completed numerical/finite clauses must not reappear as missing producers.
residual_updates={
1:'The Q(sqrt2) surface has the independently marked class h^2; identify the stronger original ordered cubic target and supply its actual correspondence/marking beyond this old span.',
6:'The actual original eta and tau are now inputs. Construct the literal receiver-specific state/core/operator maps for all97 watched targets while retaining weak-star continuity and domain assumptions.',
8:'The displayed k=2,3 integral degree-two/Tor comparisons are inputs. Supply the full coefficient-correct exterior resolution or faithful original primitive target map, without transferring a field-only theorem.',
13:'The finite CW/Rees Smith and degreewise torsion comparison is an input. Construct an actual Frobenius-semilinear Nygaard producer and marked finite filtered receiver before any prismatic transport.',
19:'The addressed-cube correction is a bounded input. Supply the original target integral coboundary/filler with its coefficient bound; integral-valued delta(f) alone remains insufficient.',
20:'Use the actual incoming d2 target cokernel Z/9 as an input. Construct the original filtered target and its coefficient/Frobenius marking; the source SL2 result does not transfer automatically.',
23:'Retain the equal-budget exact-guard experiment as one bounded family. Supply actual native source-to-proposal dependencies and independent holdouts before a learned ranking or RL readiness claim.',
29:'The specified fixed-support source objective, inequivalent squared-Laplace Hessian and fixed-Q strict convexity are inputs. Supply the full original chart/source-asymptotic comparison, retaining moving-support and unrestricted-Thorin obligations.',
39:'Prove time-integrated production uniform integrability/convergence beyond every Lp, p>1, or an explicit time-integrated concentration defect. Infinite initial production alone does not settle that question.',
40:'The stated joint-limit trace majorant and fixed-label mass loss are inputs. Construct the original geometric/RDIC state correspondence and check any source global or changed-domain hypotheses.',
45:'The declared complete-distortion Toeplitz return is an input. Supply the source exact-C1/actual-volume and heat-selector comparison; the positive Kadison defect remains.'}
assign={};reviews={};anchors={};primary={}
geo_reads=read(B/'geometry/literal-source-reads-v1.json')
int_anchors=read(B/'review-integral/source-anchor-verification-v1.json')['actions']
ana_primary=read(B/'analytic/source-action-applications-v1.json')['rows'];ana_bytes=read(B/'review-analytic/source-byte-verification-v1.json')['spans']
for lane,name in [('geometry','geometry'),('integral','integral-history'),('analytic','analytic')]:
 ap=B/f'continuity-prep/assignment-{name}-v1.json';a=read(ap)
 for i,x in enumerate(a['original_literal_source_action_assignments']):assign[x['inventory_ordinal']]=(x,ap,i)
 rp=B/f'review-{lane}'/('source-action-reviews-v1.json'if lane=='analytic'else'source-reviews-v1.json');doc=read(rp);key='source_actions'if lane=='geometry'else'actions'if lane=='integral'else'rows'
 for i,x in enumerate(doc[key]):reviews[x.get('ordinal',x.get('inventory_ordinal'))]=(lane,x,rp,'/'+key+'/'+str(i))
scopepath=B/'execution-scope-v1.json';scope=read(scopepath);sp=pin(scopepath);associations=[]
for n,targets in mapping.items():
 lane,x,rp,xptr=reviews[n];a,ap,ai=assign[n];parent=a['commitment_id'];literal=at(scope,a['original_action_ref']['json_pointer'])
 cb=json.dumps(literal,sort_keys=True,ensure_ascii=False,separators=(',',':')).encode();assert hashlib.sha256(cb).hexdigest()==a['original_action_ref']['canonical_sha256']
 if lane=='geometry':
  application=x['reviewed_mathematical_application'];guard=x['remaining_original_guard'];rem=guard
  ranges=[geo_reads[i]for i in x['primary_source_range_indices']]
  evidence=norm(x.get('reviewed_evidence',[]));papers=[]
 elif lane=='integral':
  application=x['new_application'];guard=x['independent_review']['qualification'];rem=a['precise_missing_producer']['exact_required_input']
  ranges=next(q['spans']for q in int_anchors if q['ordinal']==n);evidence=norm(x.get('evidence',[]));papers=[]
 else:
  application=x['reviewed_actual_application'];guard=x['independent_qualification'];rem=x['remaining_operand']['exact_required_input']
  pp=next(q for q in ana_primary if q['inventory_ordinal']==n);papers=pp['source_papers'];ranges=[z for z in ana_bytes if any(p in z['path']for p in papers)];evidence=norm(pp['evidence'])
 historical_application=application
 if n==30:application='The changed attaching loop [g0^2,g1^5] with a new free edge u and one two-cell gives an actual elementary expansion. The primary full_addressed_filling array is empty and is not an original rectangle filling certificate; the nonfree algebraic cube cancellation is a separate comparison.'
 if n==43:application='The actual good-reduction cubic and quarter-affine deck cocycle have primitive logarithmic period(0,0,2,5) and the exact character extension test. The original81 star rows (one relation) plus4 compact rows remain a different full period receiver.'
 sources=[]
 for z in ranges:
  path=z['path'];arxiv=re.findall(r'\b\d{4}\.\d{4,5}(?:v\d+)?\b',path)
  for q in arxiv:
   if q not in papers:papers.append(q)
  if not arxiv and '/preprints/'in path:
   q='openai:'+path.split('/preprints/',1)[1].split('/')[0]
   if q not in papers:papers.append(q)
  sources.append(dict(source_path=path,source_sha256=z['sha256'],start_line=z.get('start_line',z.get('start')),end_line=z.get('end_line',z.get('end'))))
 assert sources and papers,(n,'missing exact source')
 for target in targets:
  rid=bytest[target]if isinstance(target,int)else target;r=byid[rid];sameparent=parent in r['parents']
  kind='separate-receiver-comparison-only'if not sameparent else 'separately-scoped-reviewed-source-adjunct'if n in adjunct else 'source-mechanism-on-declared-receiver'
  row=dict(inventory_ordinal=n,literal_parent=parent,record_id=rid,application_kind=kind,source_papers=papers,
   literal_original_action=ptr(scopepath,a['original_action_ref']['json_pointer']),assignment=ptr(ap,'/original_literal_source_action_assignments/'+str(ai)),
   original_literal_next_action=a['original_literal_next_action'],original_literal_falsifier=a['original_literal_falsifier'],
   reviewed_source_application=application,historical_review_application=historical_application,source_to_receiver_qualification=guard,remaining_operand=residual_updates.get(n,rem),
   historical_review_remaining_operand=rem,original_source_scope_and_guards_preserved=True,source_spans=sources,
   independent_source_review=ptr(rp,xptr),evidence=evidence+[pin(rp)],
   main_record_statement_enlarged=False,new_parent_relation_inferred=False,whole_action_closed=False,source_theorem_automatically_imported=False,
   original_receiver_automatically_realized=False,native_execution=False,semantic_executable=False,
   authority='Advisory exact source-to-receiver association; root must review before search admission.',root_adjudication_required=True,automatic_promotions=0)
  associations.append(row)
assert {a['inventory_ordinal']for a in associations}==set(range(46))
report=dict(schema='Theory387AdvisorySearchableSourceAssociations-v1',status='ADVISORY-ROOT-MANUAL-ADMISSION-REQUIRED',selected=pin(B/'root/selected-records-input-v2.json'),source_actions=46,association_count=len(associations),records=associations,new_parent_relations=0,main_statements_enlarged=False,root_adjudicated=False,automatic_promotions=0)
(O/'source-association-proposal-v1.json').write_text(json.dumps(report,ensure_ascii=False,indent=2,sort_keys=True)+'\n')
summary=['# Source application mapping for root review','', 'All 46 literal actions are attached by explicit receiver choice. Parent mismatch means a separate comparison, never a new relation. Source13,17,23 are explicitly scoped adjuncts where the main record does not itself state their additional finite calculation. Current residuals consume already completed local clauses.','']
for a in associations:summary.append(f"- Action{a['inventory_ordinal']} → `{a['record_id']}` ({a['application_kind']}): {a['source_to_receiver_qualification']} Sources: {', '.join(a['source_papers'])}.")
(O/'source-association-review-v1.md').write_text('\n'.join(summary)+'\n')
print(json.dumps(dict(actions=46,associations=len(associations),kinds={k:sum(a['application_kind']==k for a in associations)for k in sorted({a['application_kind']for a in associations})})))
