import json,re,hashlib,pathlib,datetime
P=pathlib.Path('campaign-code/theory369/geometry');qs=json.load(open(P/'operative-inputs-v1.json'))
def pin(p):
 b=pathlib.Path(p).read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
libs=[]
for d in ['literature/september-2026/mechanisms','literature/october-2026-high-value/mechanisms']:
 for p in sorted(pathlib.Path(d).glob('*.jsonl')):
  for n,l in enumerate(p.read_text().splitlines(),1):
   if not l.strip(): continue
   z=json.loads(l);libs.append((p,n,z,set(re.findall(r'[a-z][a-z0-9-]{3,}',l.lower()))))
stop=set('actual original complete comparison receiver target marked theory current pending missing proposed construct verify compute source retained distinct already supply after before coefficient coefficients nonzero literal integral rational family field'.split())
rows=[]
for q in qs:
 variants={}
 for f in q['current_facet_receiver_interpretations']:variants.setdefault(f['facet_id'],[]).append(f)
 for fid,fs in variants.items():
  text=q['question']+' '+fid+' '+str(fs[-1].get('explicit_prospective_request',''))
  ts=set(re.findall(r'[a-z][a-z0-9-]{3,}',text.lower()))-stop
  scored=sorted(((len(ts&t),str(p),n,z)for p,n,z,t in libs),key=lambda z:(-z[0],z[1],z[2]))[:3]
  matches=[dict(score=s,path=p,line=n,source_id=z.get('paper_id'),mechanism_id=z.get('mechanism_id'),operation=z.get('operation'),inputs=z.get('inputs'),outputs=z.get('outputs'),guards=z.get('guards'),anchors=z.get('anchors'),authority='advisory lexical retrieval; exact source/receiver tests required')for s,p,n,z in scored if s>0]
  rows.append(dict(commitment_id=q['commitment_id'],facet_id=fid,question=q['question'],original_completion_test=q['completion_test'],all_interpretation_variants=fs,new_question=text,matches=matches,constructor_selected=False))
d=dict(schema='Theory369GeometryFrozenQuestionsProposals-v1',timestamp_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),blind=pin('campaign-code/theory369/blind/advisory-v1.json'),scope=pin('campaign-code/theory369/execution-scope-v1.json'),operator='fresh deterministic read-only literal-token metadata exploration; not current Source search or semantic execution',library_files=[pin(p)for p in sorted({r[0]for r in libs})],library_records=len(libs),parent_count=len(qs),unique_parent_facet_count=len(rows),historical_interpretation_occurrences=sum(len(r['all_interpretation_variants'])for r in rows),automatic_promotions=0,source_reading_before_constructor=True,records=rows)
(P/'questions-proposals-frozen-v1.json').write_text(json.dumps(d,indent=2)+'\n');print(json.dumps({k:v for k,v in d.items()if k!='records'and k!='library_files'},indent=2))
