"""Prospective receiver questions, full source orders, and literal proof reads."""
import json,pathlib,hashlib,re,datetime,gzip,sys
sys.path.insert(0,'apoly')
from reviewed_frontier_search import ReviewedFrontier
P=pathlib.Path(__file__).parent
def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def sha(x):return hashlib.sha256(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def write(n,x):
 p=P/n;assert not p.exists();p.write_text(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n');return pin(p)
focus=[
 ('full-integral-H4','On actual A15 genus7 Jacobian, compute full integral rank33 Hodge lattice, seven integral divisor classes and their products; joint gluing with the twelve exceptional directions, not individual primitivity.'),
 ('isogeny-transfer','On actual factor addition isogeny X3 times X5 times X15 to A15 of degree2025, compute pullback pushforward of divisor and exceptional classes with polarization types and exact integral denominators.'),
 ('surface-producer','Actual smooth projective nonproduct surface with four rational Hodge maps and nonzero CM15 exceptional cup period; product surface and complete intersection falsifiers.'),
 ('cubic-branches','Literal cubic329 full nine variable Grassmann Hensel chart: continue every surviving quadratic, cubic and quartic ramification branch, including unit classes, general Eisenstein polynomial and residue extensions.'),
 ('moment-response','Actual volume Hamiltonian cubic inverse isotopy to moment Lagrangian correspondence and response receiver; full pullback symplectic form, Maslov spin support and Floer native realization.'),
 ('genus-gluing','Actual genus2 compactified universal Jacobian stability gluing and CM7 weighted same-surface six slot rational maps retain stack rigidification and all central cycle terms.'),
 ('source-saturation','Hermitian integral p-adic standard cycle Gram pairing saturation and source polarization contraction versus actual CM15 rank33 lattice.'),
 ('KS-target','Actual Kuga Satake ordered tensor correspondence with polarization factor integral kernel, no interchange between primitive factor divisors and mixed exceptional full Jacobian target.'),
 ('Rees-definable','Actual multi Rees degeneration log Calabi Yau valuation family and Simpson definable algebraization equations, retained choices central fiber specialization and cubic inverse third jet.'),
 ('Fermat-boundary','Affine Fermat cubic cover integral84 period SNC weight filtration Pochhammer resonant boundary Gysin cycle maps and proper correspondence.'),
 ('orthogonal-surprise','Historical reopening: integral Lefschetz divisor products, Pontryagin Fourier transform and polarization contraction on CM abelian varieties versus exceptional lattice saturation; primitive integral divisor intersections need not generate saturated degree4 lattice.'),
 ('parallel-splitting','Complementary projectors unital rings retained kernel image splitting parallel obstruction versus integral factor gluing isogeny and divided power quadratic theta classes.')]
qref=write('questions-before-constructor-v1.json',dict(schema='Theory372GeometryProspectiveQuestions-v1',time_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),blind_seal=pin('campaign-code/theory372/blind/seal-v1.json'),complete_scope=pin('planning/after-theory371/scope-v1.json'),questions=[dict(id=k,question=q)for k,q in focus],constructors_selected=False,automatic_promotions=0))
owner=ReviewedFrontier(json.load(open('search-current.json')))
reviewed=[dict(id=k,question=q,actual_result=owner.query(q,4))for k,q in focus];owner.verify();info=owner.info();owner.close()
rref=write('current-written-before-constructor-v1.json',dict(schema='Theory372GeometryActualReviewedQueries-v1',question_freeze=qref,configuration=pin('search-current.json'),actual_info=info,queries=reviewed,automatic_promotions=0))
corpora=[]
for folder in ['literature/september-2026/mechanisms','literature/october-2026-high-value/mechanisms']:
 library=[];pins=[]
 for f in sorted(pathlib.Path(folder).glob('*.jsonl')):
  pins.append(pin(f))
  for n,line in enumerate(f.read_text().splitlines(),1):
   if line.strip():library.append((str(f),n,json.loads(line),set(re.findall(r'[a-z0-9][a-z0-9]{2,}',line.lower()))))
 rows=[]
 for k,q in focus:
  terms=set(re.findall(r'[a-z0-9][a-z0-9]{2,}',q.lower()));ranked=sorted([(len(terms&w),f,n,r)for f,n,r,w in library],key=lambda z:(-z[0],z[1],z[2]));eligible=[dict(score=s,path=f,line=n,canonical_sha256=sha(r))for s,f,n,r in ranked if s]
  rows.append(dict(id=k,question=q,full_eligible_order=eligible,displayed=[dict(score=s,path=f,line=n,record=r,canonical_sha256=sha(r))for s,f,n,r in ranked[:4]]))
 corpora.append(dict(library=folder,input_pins=pins,total_records=len(library),queries=rows))
cref=write('literal-both-corpus-before-constructor-v1.json',dict(schema='Theory372GeometryFullPoolSourceQueries-v1',question_freeze=qref,corpora=corpora,ranking='literal word overlap; descending score then exact path,line; full eligible order kept; displayed4',automatic_promotions=0))
old=json.load(open('campaign-code/theory371/geometry/primary-literal-source-before-constructor-v1.json'));reads=[]
for s in old['source_packets']:
 f=pathlib.Path(s['file']['path']);lines=f.read_text().splitlines();ranges=[dict(start_line=x['start_line'],end_line=x['end_line'],literal=lines[x['start_line']-1:x['end_line']])for x in s['actual_literal_read']];reads.append(dict(file=pin(f),literal_reads=ranges))
# Full CM source proof sections, not only the endpoint surface proposition.
folder=pathlib.Path('../openai/math/preprints/The-rational-Hodge-conjecture-for-CM-abelian-varieties-September-30-2026/build/sections')
for f in sorted(folder.glob('*.tex')):
 lines=f.read_text().splitlines();reads.append(dict(file=pin(f),literal_reads=[dict(start_line=1,end_line=len(lines),literal=lines)]))
sref=write('literal-primary-proofs-before-constructor-v1.json',dict(schema='Theory372GeometryPinnedPrimaryProofReads-v1',packets=reads,source_mirror_mutations=0,source_authority='source-scoped; only receiver mathematics decides promotion',automatic_promotions=0))
write('before-constructor-seal-v1.json',dict(schema='Theory372GeometryBeforeConstructorSeal-v1',time_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),question_freeze=qref,current_written=rref,source_queries=cref,primary_reads=sref,constructors_selected=False,constructors_run=False,automatic_promotions=0))
print(json.dumps(dict(status='SEALED',questions=len(focus),corpus_rows=[x['total_records']for x in corpora],primary_files=len(reads))))
