from pathlib import Path
import hashlib,json,gzip
O=Path(__file__).resolve().parent
P=json.loads((O/'assigned-parent-view-v1.json').read_text())['parents']
def digest(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def loadref(r):
 p=Path(r['manifest']['path']);assert digest(p)==r['manifest']['sha256'];j=json.loads(gzip.decompress(p.read_bytes())if p.suffix=='.gz' else p.read_bytes())
 for k in r['json_pointer'].strip('/').split('/'):j=j[int(k)]if isinstance(j,list)else j[k]
 assert hashlib.sha256(json.dumps(j,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()==r['canonical_sha256'];return j
anchors=[];actions=[]
for i,p in enumerate(P):
 for k,a in enumerate(p.get('accepted_pending_source_actions_from_theory368',[])):
  act=a['full_root_retained_source_action']['action'];aa=list(act.get('source_anchors',[]))
  for r in act.get('source_refs',[]):aa+=loadref(r).get('anchors',[])
  anchors+=aa;actions.append(dict(parent=p['commitment_id'],full_context_pointer=f'/parents/{i}/accepted_pending_source_actions_from_theory368/{k}',original_source_action_ref=a['full_original_source_action_ref'],source_anchors=aa,source_guards=act.get('source_guards',[]),receiver_specific_guard=act.get('receiver_specific_guard',act.get('action')),original_completion_test=p['completion_test'],imports_independently_certified=False))
unique={a['path']:a['sha256']for a in anchors}
extra=['../poly-assist/sources/arxiv/2609.23871v1/source/B0polycyclic_manuscript_arxiv.tex','../poly-assist/sources/arxiv/2609.24573v1/source/finalmainfile.tex']
for x in extra:unique[x]=digest(Path(x))
for x in [str(Path.home()/'github/openai/math/lean/docs/312.md'),str(Path.home()/'github/openai/math/lean/docs/376.md')]:unique[x]=digest(Path(x))
read_ranges={
'2609.37610':[[339,350],[435,492]],'2609.21513v1':[[120,235],[260,310],[737,835],[852,958]],'2610.02987':[[956,1029]],'2609.14957v1':[[496,565]],'2610.05892':[[340,375]],'2609.12290v2':[[190,229],[278,329],[377,407]],'2609.11210v1':[[318,369]],'2609.10592v2':[[160,225],[305,352],[415,435],[446,514]],'2609.24500v1':[[1844,1911]],'2609.16345v1':[[677,719],[744,787],[876,932],[1020,1095],[1121,1165],[1365,1434]],'2609.16922v1':[[773,856]],'2609.33912':[[517,625]],'2609.33826':[[600,667]],'2609.28677v1':[[536,549]],'2609.33488':[[1568,1581],[1735,1807]],'2609.34819':[[1072,1108],[1240,1305]],'2609.24750v1':[[97,122]],'2609.23671v1':[[221,267],[573,612]],'2609.23871v1':[[262,282]],'2609.24573v1':[[550,645]]}
rows=[]
for x,expected in sorted(unique.items()):
 p=Path(x);got=digest(p);assert got==expected,(x,got,expected)
 paper=p.parts[p.parts.index('arxiv')+1]if 'arxiv'in p.parts else p.name
 rr=read_ranges.get(paper,[[1,len(p.read_text().splitlines())]])
 if p.name=='tab_RLExact.tex':rr=[[1,35]]
 rows.append(dict(path=x,bytes=p.stat().st_size,sha256=got,declared_source_anchors=[a for a in anchors if a['path']==x],new_primary_ranges_read=rr,whole_source_independently_certified=False,source_theorem_imported=False))
R=dict(schema='Theory369IntegralHistorySourceVerification-v1',status='PASS',baseline='7db0dad2',automatic_promotions=0,mirrors_read_only=True,source_count=len(rows),accepted_source_action_count=len(actions),source_files=rows,source_actions=actions,scope='Digest verification plus actually read bounded primary ranges and receiver-local constructions. Unread imports, omitted source ranges, and source assertions remain source-scoped.',all_sources_before_selected_source_constructors=True)
(O/'source-verification-v1.json').write_text(json.dumps(R,ensure_ascii=False,sort_keys=True,indent=2)+'\n');print('PASS',len(rows),'physicalsourcepins and',len(actions),'full retained source actions')
