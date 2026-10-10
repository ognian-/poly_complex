"""Actual feedback queries after new full lattices and positive odd bridge."""
import pathlib,json,hashlib,re,datetime,sys
sys.path.insert(0,'apoly')
from reviewed_frontier_search import ReviewedFrontier
P=pathlib.Path(__file__).parent
def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def sha(x):return hashlib.sha256(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()).hexdigest()
def write(n,x):
 p=P/n;assert not p.exists();p.write_text(json.dumps(x,ensure_ascii=False,sort_keys=True,indent=2)+'\n');return pin(p)
questions=[('joint5-cycle','Actual fullA15 rank33 integral Hodge lattice has saturated divisor rank21 plus exceptional rank12 with cross-piece Z5 gluing. Construct actual exceptional CH2 cycle with controlled proper integral polarization contractions.'),('lower-curve-Fermat','Actual C15 curve quotient C3 j0 elliptic via x5, Gysin5, proper codim8 H1toH3 Fermat compact cycle. Supply affine84 SNC normalcircle fullperiod comparison and exact field square cube roots.'),('CM11-NS','Actual full mixed CM11 normalized graph lattice saturated index1, fullNSrank12 discriminant minus11power9. Seek actual native target tensor coefficient or integral source pairing adapter.'),('principal3-surface','Actual principal3 anisotropic CM15 arithmetic ball surface and two exceptional switch Hermitian line coefficients. Construct same surface finiteSchwartz rational Hodge maps and nonzero ordered cup period.'),('seed2-survivors','Six totallyramified quadraticQ2 fields excluded on actual two full Grassmann chart seeds; seed2 cubicpi12 eight and quarticalloddunitclassespi14 sixteen survivors. General Eisenstein residue extensions elimination to actual characteristiczero plane.'),('Kahler-response','Actual EML cubic exact cotangent Hamiltonian graph and transported global Kahler complex normal chart. Standard complex structure not preserved, compact Floer response moment action and original graphmetric prior remain guarded.')]
qref=write('afterfeedback-questions-v1.json',dict(schema='Theory372GeometryActualFeedbackQuestions-v1',time_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),new_inputs=[pin(P/f)for f in ['CM15-full-integral-H4-and-divisor-products-v1.json','CM11-full-ambient-NS-graph-saturation-v1.json','CM15-curve-Fermat-bridge-feedback-probe-v1.json','ramification-summary-v1.json','cubic-exact-cotangent-Kahler-graph-v1.json']],questions=[dict(id=i,question=q)for i,q in questions],automatic_promotions=0))
owner=ReviewedFrontier(json.load(open('search-current.json')));res=[dict(id=i,question=q,actual_result=owner.query(q,4))for i,q in questions];owner.verify();info=owner.info();owner.close();rref=write('afterfeedback-current-written-v1.json',dict(schema='Theory372GeometryActualFeedbackCurrentSearch-v1',question_freeze=qref,actual_info=info,results=res,automatic_promotions=0))
pools=[];primary={}
for folder in ['literature/september-2026/mechanisms','literature/october-2026-high-value/mechanisms']:
 lib=[];pins=[]
 for f in sorted(pathlib.Path(folder).glob('*.jsonl')):
  pins.append(pin(f))
  for n,l in enumerate(f.read_text().splitlines(),1):
   if l.strip():lib.append((str(f),n,json.loads(l),set(re.findall(r'[a-z0-9][a-z0-9]{2,}',l.lower()))))
 results=[]
 for i,q in questions:
  terms=set(re.findall(r'[a-z0-9][a-z0-9]{2,}',q.lower()));ranked=sorted([(len(terms&w),p,n,r)for p,n,r,w in lib],key=lambda z:(-z[0],z[1],z[2]));eligible=[dict(path=p,line=n,score=s,canonical_sha256=sha(r))for s,p,n,r in ranked if s];top=ranked[:3];results.append(dict(id=i,question=q,full_eligible_order=eligible,selected=[dict(path=p,line=n,score=s,record=r,canonical_sha256=sha(r))for s,p,n,r in top]))
  for s,p,n,r in top:
   for an in r.get('anchors',[]):
    if all(k in an for k in ['path','start_line','end_line']):primary.setdefault((an['path'],an['start_line'],an['end_line']),[]).append(dict(question_id=i,record=r,source_record_path=p,source_record_line=n))
 pools.append(dict(library=folder,rows=len(lib),input_pins=pins,results=results))
cref=write('afterfeedback-both-source-pools-v1.json',dict(schema='Theory372GeometryActualFeedbackCorpusQueries-v1',question_freeze=qref,pools=pools,ranking='literalwordoverlap; alleligibleorder retained; displayed3',automatic_promotions=0))
packets=[];unavailable=[]
for (path,start,end),uses in sorted(primary.items()):
 p=pathlib.Path(path)
 if not p.is_file()or p.read_bytes().startswith(b'%PDF'):unavailable.append(dict(path=path,start_line=start,end_line=end,uses=uses,reason='No literal textreceiver fromprimarybytes; source notcertified'));continue
 raw=p.read_bytes()
 try:lines=raw.decode('utf-8').splitlines();encoding='UTF8'
 except UnicodeDecodeError:lines=raw.decode('latin-1').splitlines();encoding='Latin1losslessbytes'
 packets.append(dict(source=pin(p),start_line=start,end_line=end,literal=lines[start-1:end],encoding=encoding,uses=uses))
sref=write('afterfeedback-primary-proof-reads-v1.json',dict(schema='Theory372GeometryActualFeedbackNativeProofReads-v1',question_freeze=qref,source_queries=cref,packets=packets,unavailable=unavailable,source_authority='Source-scoped; no automaticreceivertransport',automatic_promotions=0))
write('afterfeedback-search-receipt-v1.json',dict(schema='Theory372GeometryActualFeedbackSearchReceipt-v1',status='PASS',questions=qref,current_written=rref,source_queries=cref,primary_reads=sref,question_count=len(questions),source_pool_denominators=[p['rows']for p in pools],source_native_maps_imported=0,native_ports=0,source_mirror_mutations=0,automatic_promotions=0))
print(json.dumps(dict(status='PASS',queries=len(questions),source_denominators=[p['rows']for p in pools],literal_primary_anchors=len(packets),unavailable=len(unavailable))))
