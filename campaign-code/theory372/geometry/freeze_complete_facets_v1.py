"""Complete prospective geometry receiver/source pass, preserving literal context."""
import pathlib,json,hashlib,re,datetime,gzip,importlib.util,collections
P=pathlib.Path(__file__).parent
spec=importlib.util.spec_from_file_location('inventory','campaign-code/theory372/continuity-prep/read_inventory_v1.py');inv=importlib.util.module_from_spec(spec);spec.loader.exec_module(inv);a=inv.lane_payload('geometry')
def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def sha(x):return hashlib.sha256(inv.canonical(x)).hexdigest()
def write(n,x):
 p=P/n;assert not p.exists();p.write_text(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n');return pin(p)
def text(v):
 if isinstance(v,str):return v
 return json.dumps(v,ensure_ascii=False,sort_keys=True)
byfacet={}
for i,r in enumerate(a['incidences']):
 o=r['original_operative_row'];f=o['facet_id'];byfacet.setdefault(f,[]).append((i,r))
questions=[]
for f,rr in sorted(byfacet.items()):
 # All current literal operands and guards remain in the request. The object
 # is content-pinned before this exact facet's subsequent candidate probe.
 variants=[]
 for i,r in rr:
  o=r['original_operative_row'];c=r['current_context'];variants.append(dict(parent=o['commitment_id'],literal_remaining_operand=c['current_remaining_operand'],literal_guards=c.get('literal_registered_guards',o['guards']),binding_index=i,full_all_context_refs=r['all_context_refs'],current_context_sha256=sha(c)))
 query=f.replace('-',' ')+' '+ ' '.join(sorted({text(v['literal_remaining_operand']) for v in variants}))
 questions.append(dict(facet_id=f,question=query,variants=variants,constructors_run_for_this_facet=False))
qref=write('complete-facet-prospective-questions-v1.json',dict(schema='Theory372GeometryAllProspectiveFacetQuestions-v1',time_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),assignment=pin('campaign-code/theory372/continuity-prep/assignment-geometry-v1.json'),questions=questions,parent_questions=[dict(id=q['commitment_id'],literal_question=q['question'],literal_completion_test=q['completion_test'])for q in a['questions']],literal_source_actions=a['source_actions'],primary_constructors_already_selected_under_prior12question_seal=True,new_unassigned_facet_constructors_run=False,automatic_promotions=0))
pools=[];primary={};funnel=[]
for folder in ['literature/september-2026/mechanisms','literature/october-2026-high-value/mechanisms']:
 library=[];pins=[]
 for f in sorted(pathlib.Path(folder).glob('*.jsonl')):
  pins.append(pin(f))
  for n,line in enumerate(f.read_text().splitlines(),1):
   if line.strip():library.append((str(f),n,json.loads(line),set(re.findall(r'[a-z0-9][a-z0-9]{2,}',line.lower()))))
 results=[]
 for q in questions:
  terms=set(re.findall(r'[a-z0-9][a-z0-9]{2,}',q['question'].lower()));ranked=sorted([(len(terms&w),p,n,r)for p,n,r,w in library],key=lambda z:(-z[0],z[1],z[2]));selected=ranked[:2]
  results.append(dict(facet_id=q['facet_id'],question_canonical_sha256=sha(q),full_eligible_order=[dict(path=p,line=n,score=s,canonical_sha256=sha(r))for s,p,n,r in ranked if s],selected=[dict(path=p,line=n,score=s,canonical_sha256=sha(r),record=r)for s,p,n,r in selected]))
  for s,p,n,r in selected:
   for an in r.get('anchors',[]):
    if 'path'in an and 'start_line'in an and 'end_line'in an:
     path=an['path'];key=(path,an['start_line'],an['end_line']);primary.setdefault(key,[]).append(dict(facet_id=q['facet_id'],mechanism_id=r.get('mechanism_id'),retrieval_score=s,record_path=p,record_line=n,expected_source_sha256=an.get('sha256')))
  funnel.append(dict(facet_id=q['facet_id'],library=folder,recorded=len(library),eligible=sum(bool(s)for s,p,n,r in ranked),selected_count=len(selected)))
 pools.append(dict(library=folder,input_pins=pins,total_rows=len(library),results=results))
raw=json.dumps(dict(schema='Theory372GeometryEveryFacetLiteralSourceQueries-v1',question_freeze=qref,pools=pools,ranking='literal word overlap; all eligible order retained; selected2 per complete pool',automatic_promotions=0),ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
f=P/'complete-facet-source-queries-v1.json.gz';assert not f.exists();f.write_bytes(gzip.compress(raw,mtime=0));cref=pin(f)
literal=[];unavailable=[]
for (path,start,end),uses in sorted(primary.items()):
 p=pathlib.Path(path)
 if not p.exists():unavailable.append(dict(path=path,start_line=start,end_line=end,uses=uses,reason='literal source path unavailable; no theorem transport'));continue
 lines=p.read_text(errors='strict').splitlines();literal.append(dict(source=pin(p),start_line=start,end_line=end,actual_literal_lines=lines[start-1:end],uses=uses,actual_source_bytes_checked=True,source_digest_matches_all_supplied_anchors=all(not u['expected_source_sha256']or u['expected_source_sha256']==pin(p)['sha256']for u in uses)))
sref=write('complete-facet-primary-source-reads-v1.json',dict(schema='Theory372GeometryActualFacetPrimaryAnchorReads-v1',source_queries=cref,reads=literal,unavailable=unavailable,mathematical_receiver_maps_not_inferred=True,source_mirror_mutations=0,automatic_promotions=0))
write('complete-facet-before-probe-seal-v1.json',dict(schema='Theory372GeometryCompleteFacetBeforeProbeSeal-v1',time_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),questions=qref,source_queries=cref,primary_reads=sref,funnel=funnel,facets=len(questions),bindings=len(a['incidences']),parents=len(a['questions']),source_actions=len(a['source_actions']),source_primary_anchors=len(literal),unavailable_primary_anchors=len(unavailable),native_constructors_for_unassigned_original_receivers_run=False,automatic_promotions=0))
print(json.dumps(dict(status='SEALED',facets=len(questions),bindings=len(a['incidences']),primary_anchors=len(literal),unavailable=len(unavailable),compressed_bytes=len(f.read_bytes()))))
