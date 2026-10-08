#!/usr/bin/env python3
"""Independent metadata/physical integrity audit; executes no mathematical constructors."""
import hashlib,json,pathlib,re,subprocess,collections
ROOT=pathlib.Path(__file__).resolve().parents[4]
OUT=ROOT/'campaign-code/theory359/review/final-integrity'
def load(p):return json.loads((ROOT/p).read_text())
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def canon(a):return json.dumps(a,sort_keys=True,separators=(',',':'),ensure_ascii=True)
def digest(a):return hashlib.sha256(canon(a).encode()).hexdigest()
failures=[]; warnings=[]; results={}
def check(ok,name,detail=None):
 if not ok:failures.append({'check':name,'detail':detail})
def refs(pinlist,name):
 bad=[]
 for p in pinlist:
  try: actual=sha(p['path'])
  except (OSError,KeyError) as e:bad.append({'pin':p,'error':str(e)});continue
  if actual!=p['sha256']:bad.append({'pin':p,'actual':actual})
 check(not bad,name,bad);return {'count':len(pinlist),'failures':bad}
m=load('theory359-runtime-dependencies.json');results['runtime_pins']=refs(m['pins'],'runtime physical pins')
check(len(m['pins'])==3678,'runtime pin count',len(m['pins']))
check(len({p['path'] for p in m['pins']})==len(m['pins']),'runtime unique path identities')
old=load(m['parent_manifest']['path']);pmap={p['path']:p['sha256'] for p in m['pins']}
missing=[p for p in old['pins'] if pmap.get(p['path'])!=p['sha256']]
check(not missing,'inherited runtime pins retained',missing)
refs([m['parent_manifest'],m['independent_draft_review'],m['root_review'],m['late_review']],'runtime review and parent pins')
service=(ROOT/'apoly/theory359_services.py').read_text();dep=sha('theory359-runtime-dependencies.json');assignment="DEPENDENCY_SHA='"+dep+"'"
check(service.count(assignment)==1,'sole exact activation assignment')
normalized=service.replace(assignment,"DEPENDENCY_SHA='PENDING'",1)
check(hashlib.sha256(normalized.encode()).hexdigest()==m['reviewed_unactivated_service']['sha256'],'exact frozen pending service normalization')
act=load('theory359-activation.json');check(act['dependency_manifest']['sha256']==dep,'activation current dependency digest')
check(act['reviewed_pending_service_sha256']==m['reviewed_unactivated_service']['sha256'],'activation reviewed draft digest')
results['activation']={'dependency_sha256':dep,'actual_service_sha256':sha('apoly/theory359_services.py'),'normalized_sha256':hashlib.sha256(normalized.encode()).hexdigest(),'only_assignment_changes':True}
registry=load('adjudication/theory359/manifest.json');oldregistry=load(registry['parent_manifest']['path']);rraw=(ROOT/registry['records']['path']).read_bytes();oraw=(ROOT/oldregistry['records']['path']).read_bytes()
check(rraw.startswith(oraw),'registry byte-for-byte inherited prefix');rows=[json.loads(s)for s in rraw.splitlines()];newrows=rows[46:]
check(len(rows)==59 and len(newrows)==13,'registry 59 and 13 counts')
check(len({r['native_binding']['interface']for r in newrows})==10,'new native interface count')
check(len({r['id']for r in rows})==59,'unique registry IDs')
refs([registry['records'],registry['parent_manifest']]+registry['pins'],'registry record and evidence pins')
for r in newrows:
 check(r['source_card_cast'] is False and r['universal_benchmark_discharge'] is False,'binding authority guards',r['id'])
 check(type(r['automatic_promotions'])is int and r['automatic_promotions']==0,'binding strict promotions',r['id'])
 check(all((ROOT/r['native_binding'][p]).is_file()for p in ['input_path','goal_path','request_path']),'literal profile paths',r['id'])
results['registry']={'records':59,'inherited_exact_byte_prefix':46,'new_profiles':13,'new_interfaces':10}
COLS=['nodes','edges','higher_cells','proof_routes','residual_signatures'];publication_reports=[];allnodes=[];allgrammar=[]
for tag in ['theory359','theory359-addendum']:
 pub=load(tag+'-publication.json');spec=load(tag+'-publication-spec.json');refs([pub['publisher'],pub['specification'],spec['main_review']],'publication source pins '+tag)
 am=load(pub['current']['atlas']);parent=load(am['parent_manifest']);check(sha(am['parent_manifest'])==am['parent_manifest_sha256'],'atlas parent digest '+tag)
 report={'tag':tag,'collections':{}}
 for c in COLS:
  dm=am['deltas'][c];meta=am['collections'][c];raw=(ROOT/dm['path']).read_bytes();entries=[json.loads(s) for s in raw.splitlines()]
  check(hashlib.sha256(raw).hexdigest()==dm['file_sha256'],'atlas delta digest '+tag+c)
  check(len(entries)==dm['record_count']==meta['delta_length'],'atlas delta length '+tag+c)
  check(meta['parent_length']==parent['collections'][c]['target_length'],'atlas exact parent count '+tag+c)
  check(meta['target_length']==meta['parent_length']+len(entries),'atlas append-only count '+tag+c)
  check(all(x['collection']==c and x['ordinal']==meta['parent_length']+i for i,x in enumerate(entries)),'atlas append-only ordinal '+tag+c)
  payloads=[e['payload']for e in entries];check(len({p['id']for p in payloads})==len(payloads),'atlas delta identity '+tag+c)
  for p in payloads:
   check(type(p['automatic_promotions'])is int and p['automatic_promotions']==0,'atlas strict promotions',p['id'])
   if c=='nodes':check(p.get('semantic_executable')is False,'atlas nodes nonexecutable',p['id'])
   if isinstance(p.get('evidence'),dict):refs([p['evidence']],'atlas evidence '+p['id'])
  if c=='nodes':allnodes.extend(payloads)
  report['collections'][c]={'parent':meta['parent_length'],'added':len(payloads),'target':meta['target_length']}
 gm=load(pub['current']['grammar']);pg=load(gm['parent_manifest']);graw=(ROOT/gm['delta_path']).read_bytes();entries=[json.loads(s)for s in graw.splitlines()]
 check(sha(gm['parent_manifest'])==gm['parent_manifest_sha256'],'grammar parent digest '+tag)
 check(gm['parent_length']==pg['target_length'],'grammar exact parent count '+tag)
 check(hashlib.sha256(graw).hexdigest()==gm['delta_sha256'],'grammar delta digest '+tag)
 check(len(entries)==gm['delta_length'] and gm['target_length']==gm['parent_length']+len(entries),'grammar append-only count '+tag)
 check(all(e['ordinal']==gm['parent_length']+i for i,e in enumerate(entries)),'grammar contiguous ordinals '+tag)
 for e in entries:
  g=e['payload'];refs([g['receipt']],'grammar proof pin '+g['id']);check(type(g['automatic_promotions'])is int and g['automatic_promotions']==0,'grammar strict promotions',g['id'])
  check(g['semantic_executable']is bool(g['executor']),'grammar execution boundary',g['id'])
  check(('explicit supplied literal' in g['native_binding'])if g['semantic_executable']else g['native_binding'].startswith('none; written'),'grammar native/written label',g['id'])
 allgrammar.extend(e['payload']for e in entries);report['grammar']={'added':len(entries),'target':gm['target_length']}
 cm=load(pub['current']['coordinates']);pc=load(cm['parent_manifest']['path']);refs([cm['parent_manifest']],'coordinates parent digest '+tag)
 check(sha(cm['parent_delta'])==cm['parent_delta_sha256'],'coordinates parent delta digest '+tag)
 check(sha(cm['jsonl'])==cm['jsonl_sha256'],'coordinate delta digest '+tag)
 check(cm['parent_count']==pc['target_count'] and cm['target_count']==cm['parent_count']+cm['new_count'],'coordinate append-only count '+tag)
 check(len(cm['records'])==cm['new_count'],'coordinate new length '+tag)
 for c in cm['records']:
  check(c['exact']is True and type(c['automatic_promotions'])is int and c['automatic_promotions']==0,'coordinate exact guarded authority',c['id'])
 report['coordinates']={'added':cm['new_count'],'target':cm['target_count']};publication_reports.append(report)
results['publications']=publication_reports
check(sum(g['semantic_executable']for g in allgrammar)==10,'ten executable native grammars')
check(len(allgrammar)==38,'38 new grammars')
check(len(allnodes)==105,'105 new atlas nodes')
# Evidence carriers are not broad receiver identifications. Identify the current ambiguous debt metadata.
amb=[{'id':n['id'],'receiver_scope':n['receiver_scope']}for n in allnodes if 'receiver_scope'in n]
if amb:warnings.append({'check':'component receiver_scope fields name remaining debt rather than accepted mathematical domain','items':amb,'required_resolution':'append-only clarification of accepted scoped domain and remaining_parent_obligation before closure'})
opening=load('planning/after-theory358/scope-v3.json');execution=load('campaign-code/theory359/execution-scope-v2.json');check(execution['questions']==opening['questions'],'complete opening full questions preserved')
check(execution['schema']=='ResearchCommitmentScope-v1','checker standard execution schema')
qmap={r['commitment_id']:r for r in opening['questions']};ad=load('theory359-commitment-adjudication-v2.json');amap={r['commitment_id']:r for r in ad['rows']};context=load('theory359-question-context.json');cmap={r['commitment_id']:r for r in context['rows']};corpus=load('campaign-code/theory359/corpus/advisory-by-question.json');corpusmap={r['commitment_id']:r for r in corpus['rows']}
check(set(qmap)==set(amap)==set(cmap) and len(amap)==63,'all63 full-question and context identities')
for qid,q in qmap.items():
 r=amap[qid];c=cmap[qid];s=corpusmap[qid]
 check(r['opening_record']==q,'literal full opening record preserved',qid)
 for key in ['question','completion_test','dependencies','watch_lines','retained_guards']:
  check(r[key]==q[key],'original question/test/guard/watch preserved '+key,qid)
 check(set(q['watch_inputs']).issubset(r['watch_inputs']),'old input watches preserved while allowing new discoveries',qid)
 check(r['original_registered_next_action']==s['original_registered_next_action'],'source original registration action restored',qid)
 check(r['full_parent_closed']is False and r['outcome']=='partial','broad parents remain pending',qid)
 inherited=q.get('retained_facets',[])+q.get('new_facets_from_theory357',[])+q.get('new_facets_from_theory358',[])
 check(all(f in r['retained_facets']for f in inherited),'all inherited facets retained',qid)
 check(c['literal_receiver_inference']is False and c['question']==q['question'],'source context noninferential',qid)
 check(c['source_ids']==r['source_ids'],'context exact selected source ids',qid)
 for p in r['proofs']:refs([p],'root question proof '+qid)
sources=load('campaign-code/theory359/corpus/selected-source-pins.json')['sources'];sourcemap={s['source_id']:s for s in sources};source_assoc=sum(len(s['parent_associations'])for s in sources)
check(len(sources)==39 and source_assoc==177,'39 physical sources and177 associations',{'sources':len(sources),'associations':source_assoc})
refs(sources,'all39 fresh physical source identities')
span_count=0
for s in sources:
 raw=(ROOT/s['path']).read_bytes();lines=raw.splitlines(keepends=True)
 for p in s['fresh_selected_read_spans']:
  span=b''.join(lines[p['start_line']-1:p['end_line']]);span_count+=1
  check(hashlib.sha256(span).hexdigest()==p['sha256'] and len(span)==p['bytes'],'fresh selected exact source span',{'source':s['source_id'],'span':p})
 for parent in s['parent_associations']:
  check(s['source_id']in amap[parent]['source_ids'],'all physical source parent associations retained',{'source':s['source_id'],'parent':parent})
for r in context['rows']:
 for s in r['source_context']:
  check(s['physical_source']==sourcemap[s['source_id']],'context physical source exact record',{'question':r['commitment_id'],'source':s['source_id']})
  refs(s['selected_passages'],'context excerpt pins')
  check(s['semantic_executable']is False if 'semantic_executable'in s else True,'source excerpt not executable')
facets=corpus['new_or_reopened_cross_lineage_facets'];check(len(facets)==9 and sum(len(f['parents'])for f in facets)==70,'nine source facets70 associations')
for f in facets:
 for qid in f['parents']:
  check(any(g['facet_id']==f['facet_id']and g==f for g in amap[qid]['accepted_cross_facets']),'complete accepted source facet parent association',{'facet':f['facet_id'],'parent':qid})
math={f['facet_id']:f for r in ad['rows'] for f in r['accepted_actual_math_facets']};check(len(math)==10,'ten actual math facets')
for fid,f in math.items():
 for qid in f['parents']:
  check(any(g==f for g in amap[qid]['accepted_actual_math_facets']),'all actual mathematical facet parent associations',{'facet':fid,'parent':qid})
results['continuity_before_closure']={'questions':63,'source_files':39,'source_associations':source_assoc,'exact_selected_spans':span_count,'source_facets':len(facets),'source_facet_associations':sum(len(f['parents'])for f in facets),'actual_math_facets':len(math),'broad_parents_closed':0,'original_actions_restored':63,'closure_pending':True}
ledger=(ROOT/'discovery-frontier/commitments-v1.jsonl').read_bytes()
# The opening bytes and digest are pinned in the prospectively frozen independent question.
frozen=load('campaign-code/theory359/review/final-integrity/frozen-question.json');lpin=next(p for p in frozen['pins']if p['path']=='discovery-frontier/commitments-v1.jsonl')
check(hashlib.sha256(ledger[:lpin['bytes']]).hexdigest()==lpin['sha256'],'immutable 228-event ledger byte prefix')
check(len(ledger[:lpin['bytes']].splitlines())==228,'opening ledger228 events')
paths=subprocess.check_output(['git','ls-files','-co','--exclude-standard','-z'],cwd=ROOT).split(b'\0');sizes=[]
for raw in paths:
 if not raw:continue
 p=ROOT/raw.decode()
 if p.is_file():sizes.append((p.stat().st_size,str(p.relative_to(ROOT))))
overs=[{'path':p,'bytes':n}for n,p in sizes if n>=100*1024*1024];check(not overs,'all repository commit candidates below100MiB',overs)
results['file_sizes']={'files_checked':len(sizes),'at_or_over100MiB':overs,'largest':sorted([{'path':p,'bytes':n}for n,p in sizes],key=lambda r:r['bytes'],reverse=True)[:8]}
receipt={'schema':'Theory359IndependentArtifactIntegrityReceipt-v2','supersedes':'campaign-code/theory359/review/final-integrity/artifact-receipt.json','audit_correction':'Original input-watch equality was too strict: new accepted source facets add watch inputs. All old watches are preserved by subset inclusion.','automatic_promotions':0,'mathematical_constructor_calls':0,'historical_replay_calls':0,'results':results,'failures':failures,'warnings':warnings,'status':'fail'if failures else'pass-with-required-metadata-clarification','closure_audit_pending':True}
(OUT/'artifact-receipt-v2.json').write_text(json.dumps(receipt,sort_keys=True,indent=2)+'\n')
print(json.dumps({'status':receipt['status'],'failure_count':len(failures),'warning_count':len(warnings),'results':results,'failures':failures},indent=2))
