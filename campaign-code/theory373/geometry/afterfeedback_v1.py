"""Fresh complete physical-pool search after actual new receiver feedback."""
import pathlib,json,gzip,re,hashlib,datetime,sys
P=pathlib.Path(__file__).parent
def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def can(x):return json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode()
def wr(n,x,g=False):
 p=P/n;assert not p.exists();b=can(x);p.write_bytes(gzip.compress(b,mtime=0)if g else b+b'\n');return pin(p)
questions=[('pair-integral','Explicitboth originalCM15 Hermitianpair isometries now found, firstδinE notF; integrallatticeindices25/24025 and inverse denominators5/155. Actualprincipal3surface commonfiniteSchwartz inputs stabilizerdeepercover descent rationalH1 maps andnonzeroorderedperiod stillrequired.'),('all-terminal-deaths','All8inheritedseed2purecubic terminals dieatpi13; all128purequartic oddunit terminals dieatpi17; new8nonmonomial pi^e=2(u±pi),e3/4,u1/3 dieat13/17. NewF4unramifiedresidue64/256 branches through7/9. Seek generalEisenstein fullchart/residue and actualcharacteristic0cycle, finitefield death is bounded.'),('W5-effective','ActualW5=AbelimageSym5C15 gives effectivecodim2 cycle with integralclass theta²/2 byPontryagin; not Chowdivisionby2. Needexceptional12targetandindex5gluer algebraicity, source rationalH1surface maps.'),('punctured-J5','ActualJ(C5) principalpolarization vsX5(3,3), Sy mn(C5) addition on restrictedpreimages. AminusA[3] quotient[3]finiteetale81 gives algebraicaveraging projector rationalMHSsplitcompactH3rank4+Tate80; nativeprojectorleastdenominator3 preventsintegralequivariantsplit. Needactualfull84markedcompactandpunctureperiodforms, originalaffineFermatcomparison.'),('localized-Floer','ActualcompactcutoffcubicHamiltonianonT*S1 agreesoriginalR2Dflow on[-1,1]², transportedexactgradedSpinfiber yieldswrappedcontinuationreceiverHW=Z[t±1], backgroundw2=0. Needoriginalnativephysicalforcingresponse fullgraph/highermorphism originalmetric globaldeck/momentaction maps.'),('odd-original-native','Actualq3compactpositiveFermatCH8rank2 withTatetwist explicitfield stillnotoriginalaffine84/95 SNC/normalcircleintegralperiodcomparison. New q5Jacobian/SymAbelpuncturedsurface isdifferentcomparison; preservecompactGL10markingboundarytorsionbranchorientation.')]
qpin=wr('afterfeedback-questions-v1.json',dict(schema='Theory373GeometryActualFeedbackQuestions-v1',time_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),actual_feedback_inputs=[pin(P/n)for n in ['CM15-explicit-both-switch-isometries-v1.json','ramification-summary-v1.json','unramified-quadratic-residue-v1.json.gz','CM15-actual-effective-W5-theta-half-square-v1.json','C5-actual-Jacobian-Symn-Abel-Jacobi-v1.json','punctured-A-three-torsion-rational-MHS-v1.json','cubic-compact-cylinder-Hamiltonian-Floer-v1.json']],questions=[dict(id=k,question=q)for k,q in questions],automatic_promotions=0))
catalog=json.loads(gzip.decompress((P/'source-catalog-v1.json.gz').read_bytes()));records=catalog['records'];qs=[];anchors={}
for k,q in questions:
 terms=set(re.findall(r'[a-z0-9][a-z0-9]{2,}',q.lower()))
 for pool in catalog['pools']:
  rank=sorted(((len(terms&set(re.findall(r'[a-z0-9][a-z0-9]{2,}',can(records[i]['record']).decode().lower()))),i)for i in pool['indices']),key=lambda z:(-z[0],records[z[1]]['path'],records[z[1]]['line']));selected=[i for s,i in rank[:2]];qs.append(dict(id=k,library=pool['library'],full_eligible_order=[[i,s]for s,i in rank if s],selected=selected))
  for i in selected:
   for a in records[i]['record'].get('anchors',[]):
    if all(x in a for x in ['path','start_line','end_line']):anchors.setdefault((a['path'],a['start_line'],a['end_line']),[]).append(dict(question_id=k,catalog_index=i,expected_sha256=a.get('sha256')))
qsp=wr('afterfeedback-full-source-orders-v1.json.gz',dict(schema='Theory373GeometryActualAfterFeedbackSourceOrders-v1',question_freeze=qpin,catalog=pin(P/'source-catalog-v1.json.gz'),queries=qs,automatic_promotions=0),True)
reads=[];missing=[]
for(path,lo,hi),uses in sorted(anchors.items()):
 f=pathlib.Path(path)
 if not f.exists():missing.append(dict(path=path,start_line=lo,end_line=hi,uses=uses));continue
 try:s=f.read_text();encoding='utf8'
 except UnicodeDecodeError:s=f.read_text(encoding='latin1');encoding='latin1lossless'
 pp=pin(f);reads.append(dict(source=pp,start_line=lo,end_line=hi,literal_lines=s.splitlines()[lo-1:hi],uses=uses,encoding=encoding,expected_digest_matches=all(not x['expected_sha256']or x['expected_sha256']==pp['sha256']for x in uses)))
rp=wr('afterfeedback-primary-source-reads-v1.json.gz',dict(schema='Theory373GeometryActualFeedbackSourceReads-v1',queries=qsp,reads=reads,source_unavailable=missing,automatic_promotions=0),True)
sys.path.insert(0,'apoly');from reviewed_frontier_search import ReviewedFrontier
owner=ReviewedFrontier(json.loads(pathlib.Path('search-current.json').read_bytes()));results=[dict(id=k,result=owner.query(q,4))for k,q in questions];owner.verify();owner.close();wp=wr('afterfeedback-current-written-v1.json',dict(schema='Theory373GeometryActualAfterFeedbackWrittenQueries-v1',question_freeze=qpin,results=results,automatic_promotions=0))
wr('afterfeedback-seal-v1.json',dict(schema='Theory373GeometryPostFeedbackSearchSeal-v1',time_utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),questions=qpin,source_orders=qsp,primary_reads=rp,current_written=wp,physical_pool_variant_denominators=[p['total_records']for p in catalog['pools']],actual_new_guards_reopened=True,no_automatic_promotions=True))
print('PASS feedback search',flush=True)
