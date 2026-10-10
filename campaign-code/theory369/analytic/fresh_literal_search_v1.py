import json,pathlib,re,hashlib,collections,time
out=pathlib.Path(__file__).parent
scope=json.loads((out/'assigned-parent-view-v1.json').read_text())
files=sorted(pathlib.Path('literature').glob('*/mechanisms/*.jsonl'))
records=[];pins=[]
for p in files:
 raw=p.read_bytes();pins.append({'path':str(p),'bytes':len(raw),'sha256':hashlib.sha256(raw).hexdigest()})
 for i,l in enumerate(raw.decode().splitlines(),1):
  if not l.strip():continue
  try:d=json.loads(l)
  except json.JSONDecodeError:continue
  body=' '.join(str(d.get(k,'')) for k in ('mechanism_id','paper_id','source_claim','inputs','operation','outputs','guards','residual','reopening_condition')).casefold()
  records.append((p,i,d,body,set(re.findall('[a-z0-9]{3,}',body))))
stop=set('the actual original native source full current with from into that this question receiver remaining pending complete construct supply scoped theory facet using after before already target'.split())
qs=[]
for q in scope['questions']:qs.append(('parent',q['commitment_id'],q['question']))
fs={}
for q in scope['questions']:
 for f in q['current_facet_receiver_interpretations']:fs.setdefault(f['facet_id'],f)
for k,f in fs.items():qs.append(('facet',k,k+' '+str(f.get('explicit_prospective_request',''))))
qs.extend([('cross','full-group-nonscalar','free group conditional expectation trace preserving positive Fourier semigroup'),('cross','relative-angular-truncation','compression averaging torus completely positive Lipschitz composition'),('cross','contact-degeneration','heat trace multiplicity collapse spectral probability uniform')])
result=[]
for kind,k,query in qs:
 terms=collections.Counter(t for t in re.findall('[a-z0-9]{3,}',query.casefold()) if t not in stop and not t.isdigit() and not re.fullmatch('t[0-9]+',t))
 hits=[]
 for p,i,d,body,words in records:
  score=sum(min(2,v) for t,v in terms.items() if t in words)
  if score:hits.append((score,str(p),i,d))
 hits.sort(key=lambda x:(-x[0],x[1],x[2]))
 result.append({'kind':kind,'address':k,'query':query,'query_terms':sorted(terms),'match_rule':'literal casefold alphanumeric token intersection, query occurrence capped at2; ties path/line; candidate only','top_matches':[{'score':a,'path':b,'line':c,'full_record':d} for a,b,c,d in hits[:3]],'automatic_promotions':0,'native_constructors_run':0})
d={'schema':'Theory369AnalyticFreshLiteralMechanismSearch-v1','baseline':'7db0dad2904f11d5e423e7b751aee2ca2d4e79ed','source_files':pins,'record_count':len(records),'queries':result,'query_count':len(result),'parent_count':17,'distinct_facet_count':len(fs),'constructor_choice_frozen_after_this_pass':False,'source_service':'fresh read-only local literal mechanism search; no Source backend owner or old receipts replayed','automatic_promotions':0}
(out/'fresh-literal-mechanism-search-v1.json').write_text(json.dumps(d,indent=2)+'\n')
print(json.dumps({'queries':len(result),'records':len(records),'files':len(files),'facets':len(fs),'parents':17}))
