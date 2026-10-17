from common_v1 import *
import datetime,subprocess,sys
rolepath='campaign-code/theory431/opening-engineering/projection-v1/integral-history-view-v1.json'
role=read(rolepath); verified={};refs={}
def scan(x):
 if isinstance(x,dict):
  if set(['path','sha256','bytes'])<=set(x):
   p=x['path']
   if p not in verified:
    got=pin(p);assert got['sha256']==x['sha256'] and got['bytes']==x['bytes'],p;verified[p]=got
  if set(['manifest','json_pointer'])<=set(x):refs[(x['manifest']['path'],x['json_pointer'])]=x
  for v in x.values():scan(v)
 elif isinstance(x,list):
  for v in x:scan(v)
scan(role)
resolved={}
for key,ref in refs.items():resolved[str(key)]=resolve(ref)
for field in ['tests','literal_obligations','current_source_consumers','current_discovery_consumers','current_discussion_consumers']:
 write('opening-'+field+'-read-v1.json.gz',dict(original=role[field],complete_references_resolved=True,source=pin(rolepath),mathematical_credit=0))
write('opening-reference-read-v1.json.gz',dict(schema='Theory431IntegralFullReferenceRead-v1',resolved=resolved,completed_scoped_operands=read(role['completed_scoped_operands']['path']),all184_locals_retained=True,automatic_promotions=0))
qs=[('phase','actual Work2 weighted lexicographic KKT all integer sector global interval beyond 0.57'),('localization','punctured abelian surface blowup log residue Cech Gysin filtered cone'),('coherence','chain homotopy cofree tensor coalgebra A infinity multiplicative higher Taylor coefficients'),('homotopy','twisted cup i local coefficient gauge descent first Postnikov k4 Sq2 nullhomotopy'),('building','p adic boundary semidirect clock projective moving lattice panel transfer'),('history','finite seven rule recorder initialized joint law transducer retained history physical clock'),('connection','Magnus ordered exponential linear operator norm curved transport sewing bounded fibre'),('metric','full marked integral homology transfer exterior cube CM3 compact residue Cayley Menger'),('source-to-receiver-hodge','boundary cone shifted filtered complex strict residue surjectivity'),('source-to-receiver-recorder','OAI376 finite recording seven transitions inverse full rectangle radix'),('source-to-receiver-cupi','2105.08025 cup i normalized ordered simplex coefficient algebra'),('source-to-receiver-bar','1607.03654 tensor coalgebra coderivation A infinity morphism')]
write('search-freeze-v1.json',dict(schema='Theory431IntegralProspectiveSearch-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),configuration=pin('theory430-search-current-v2.json'),manual=pin('theory430-search-manual-v2.md'),opening=pin('campaign-code/theory431/root/opening-completion-v1.json'),role=pin(rolepath),questions=[dict(id=k,question=q,direction='source-to-receiver'if k.startswith('source-to')else'receiver-to-source')for k,q in qs],constructors_not_implemented=True,automatic_promotions=0))
sys.path.insert(0,str(R/'apoly'));from reviewed_frontier_qualified_428 import QualifiedReviewedFrontier
owner=QualifiedReviewedFrontier(read('theory430-search-current-v2.json'));rows=[]
try:
 for k,q in qs:
  out=owner.query(q,4);write('search/'+k+'-reviewed.json',out)
  z=subprocess.run([sys.executable,'-B','apoly/corpus_card_search.py',q,'--limit','3'],cwd=R,capture_output=True,text=True);(D/'search'/f'{k}-corpus.json').write_text(z.stdout);(D/'search'/f'{k}-corpus.stderr').write_text(z.stderr);assert z.returncode==0
  rows.append(dict(id=k,question=q,reviewed=pin(D/'search'/f'{k}-reviewed.json'),corpus=pin(D/'search'/f'{k}-corpus.json'),returncode=z.returncode));print(k,flush=True)
finally:owner.close()
write('search-execution-v1.json',dict(schema='Theory431IntegralSearch-v1',rows=rows,automatic_promotions=0));write('opening-read-validation-v1.json',dict(status='PASS',verified_manifests=list(verified.values()),resolved_reference_count=len(refs),current_complete_local_count=184,reading_execution_credit=0,automatic_promotions=0))
