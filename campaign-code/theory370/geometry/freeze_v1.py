"""Frozen source proposal pool precedes all Theory370 geometry constructors."""
import json,pathlib,hashlib,datetime,re
P=pathlib.Path(__file__).parent
def sha(x): return hashlib.sha256(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
a=pathlib.Path('campaign-code/theory370/root/assignment-geometry-v1.json');d=json.loads(a.read_text());ap=pin(a)
old=json.load(open('campaign-code/theory369/geometry/selected-source-before-construction-v1.json'))
src={}
for act in old['source_actions']:
 for passage in act.get('passages',[]):
  an=passage['anchor'];path=an['path'];src.setdefault(path,[]).append((an['start_line'],an['end_line'],act['commitment_id']))
src.setdefault('../poly-assist/sources/arxiv/2405.20394v5/source/IUMJ_accepted.tex',[]).extend([(249,267,'CM11-all-power-divisor-meaning'),(464,491,'Hodge-MT-definition'),(921,977,'CM-reflex-envelope'),(1022,1064,'integral-character-kernel'),(1069,1106,'composite15-nine-relations'),(881,905,'good-prime-fatness-guard'),(1899,1928,'arithmetic-Gamma-composite15')])
source_packets=[]
for path,ranges in src.items():
 ls=pathlib.Path(path).read_text().splitlines();source_packets.append(dict(file=pin(path),anchors=[dict(start_line=s,end_line=e,role=role,literal_lines=ls[s-1:e]) for s,e,role in ranges]))
libs=[]
for folder in ('literature/september-2026/mechanisms','literature/october-2026-high-value/mechanisms'):
 for p in sorted(pathlib.Path(folder).glob('*.jsonl')):
  for n,l in enumerate(p.read_text().splitlines(),1):
   if l.strip(): libs.append((p,n,json.loads(l),set(re.findall(r'[a-z][a-z0-9-]{3,}',l.lower()))))
frozen=[]
for fid in d['facets']:
 inds=[i for i,x in enumerate(d['incidences']) if x['facet_id']==fid]
 words=set(re.findall(r'[a-z][a-z0-9-]{3,}',fid.lower()))
 scored=sorted(((len(words&t),str(p),n,z) for p,n,z,t in libs),key=lambda z:(-z[0],z[1],z[2]))[:5]
 frozen.append(dict(facet_id=fid,question=fid+' with every exact inherited receiver binding and original completion test retained',binding_refs=[dict(manifest=ap,json_pointer='/incidences/'+str(i),canonical_sha256=sha(d['incidences'][i]),full_record_preserved=True) for i in inds],proposal_pool=[dict(score=s,path=p,line=n,canonical_sha256=sha(z),record=z) for s,p,n,z in scored],constructor_selected=False))
out=dict(schema='Theory370GeometrySourceFirstFrozen-v1',timestamp_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),baseline='5b2af526b365d28151e7edc3e0c809cad55ec84a',assignment=ap,blind=pin('campaign-code/theory370/blind/advisory-v1.json'),automatic_promotions=0,source_primary_packets=source_packets,proposal_services='fresh deterministic lexical pool; source inspection; root current Source backend packet separately pinned when complete',library_family_warning='generated companion rows are one family, not independent evidence',source_actions=[dict(parent=x['parent'],assignment_json_pointer='/source_actions/'+str(i),canonical_sha256=sha(x),full_original_record_preserved=True) for i,x in enumerate(d['source_actions'])],facets=frozen)
(P/'source-proposals-frozen-v1.json').write_text(json.dumps(out,ensure_ascii=False,indent=2)+'\n')
print(json.dumps(dict(facets=len(frozen),bindings=sum(len(x['binding_refs']) for x in frozen),source_actions=len(out['source_actions']),primary_sources=len(source_packets),pin=pin(P/'source-proposals-frozen-v1.json'))))
