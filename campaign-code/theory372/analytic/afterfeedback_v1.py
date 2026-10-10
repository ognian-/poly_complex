"""Campaign-local cached read-only execution of the published FTS ordering."""
import gzip,hashlib,json,re,sqlite3,sys,time
from pathlib import Path
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[3];O=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'));import september_intake as intake
from reviewed_frontier_search import ReviewedFrontier
x=json.load(gzip.open(O/'full-assignment-resolved-v1.json.gz','rt'))
families={
'coefficient':dict(query='operator valued conditional expectation normal bimodule state history matrix entropy pinching',new_component='proofs-v1.md sections1-3: literal coset-twisted R_B/S_B, full fixed-B products and actual E/G/state squares; order log7',boundary='Only first-coordinate band±6 and entire fixed B; other degrees/coordinates discarded, central products leave the band; original81/native history/core maps absent.'),
'normalentropy':dict(query='Araki relative entropy normal positive states domination pinching support order',new_component='proofs-v1.md section3: normal-reference monotonicity/scaling implies omega<=Cnu -> D<=logC; actual S_B/Sscalar range C7',boundary='Normal support and reference functional are retained; neither arbitrary wholeA entropy contraction nor sharp log7 follows. Native original81 E/core absent.'),
'choice':dict(query='Toeplitz positive definite Gram unitary extension seventh moment retained choices correlation inverse eigenvector',new_component='proofs-v1.md section4: actual strict-reset two complement unitaries U± and certified degree7 separation2h>1.45342',boundary='Finite six moments determine a reset only on the existing band; completion is not unique on the full torus and supplies no native selection law.'),
'wholeobserver':dict(query='Gamma Bernstein Laplace inverse Mellin two tails positive finite Thorin approximation quadrature',new_component='proofs-v1.md sections5-6: measured actual-clock and rational Gamma evaluator; full u4,rhalf interval plus actual64atom error≥0.123506',boundary='Executed u4,rhalf and rational Γ1/4,1/2,3/2 are computational receipts. No density/score/TV, arbitrary-budget law adapter or finite FoxH equality follows.'),
'stein':dict(query='Gamma Stein independent two leg damped inverse weighted Laplace kernel integrability',new_component='proofs-v1.md section7: correct apply-before-weight inverse-half feature bounded for allu>0; three-node actual ordinaryGram outward determinant>0',boundary='Finite-first-moment source theorem cannot apply unrestricted to the infinite-mean original clock; bounded new tests are proved locally; finite nodes not characteristic and naive postweight remains biased.'),
'sector':dict(query='weak star analytic semigroup complex time sector completely bounded Fourier multiplier',new_component='proofs-v1.md section8: actual band±6 weakstar entire action and cb sector bound12/(e cosθ)',boundary='Finite-band bound grows with count on wider bands; no global normal weakstar/core/E81 extension, no replacement by an L2 norm.'),
'contact':dict(query='contact Ricci nilmanifold spectral multiplicity heat trace critical collapse gap derivative crossing',new_component='New prospective coefficient/reference probe: diagonal spectral Gibbs weights are fixed by Q and have D_D0; accurate Psi evaluator supplies literal gap/trace function values, not a geometry map.',boundary='Actual contact multiplicities/criticalu>3 and branch domains remain; source Kähler/Robin/RCD assumptions do not become contact heat or original81 RDIC inputs.'),
'weighted':dict(query='weighted transport adjoint divergence half density force boundary kinetic energy smooth core',new_component='Fresh producer probe: normalized finite full-history corner θ composes coefficient receiver with transported marks; root integral/history owns changed cubic metric Gamma conjugacy.',boundary='A partial cylinder trace isomorphism is not a smooth stationary prescribed-force/core map; whole-box tensor, seam work and forced-energy comparison remain literal.'),
'lawjet':dict(query='nonlinear third jet transition highest derivative quotient constant rank cotangent retained law',new_component='Fresh changed-input probe: entrywise full-history θ retains chosen state and literal marks; changed cubic metric/thirdjet producers owned by integral/history require receiver cotangent/law map.',boundary='B-valued state/history is not a complex ruled-surface full nonlinear jet bundle; top-symbol quotient, dimension and local map do not supply the original EML/object transition.'),
'metric':dict(query='pullback metric Jacobian heat Laplace unitary conditional expectation Gamma state correspondence',new_component='Fresh comparison: literal R_B/S_B norm error1/7 on central Lipschitz Fourier ball; watch actual cubic pullback g=DF^TDF detg1 and changed-metric heat conjugacy from integral/history.',boundary='Original flat-heat mismatch and retained metric/branch/state guards survive. Need common original81 state/expectation/native algebra/core maps, not determinant metadata.'),
'fold':dict(query='algebraic differential inverse branch analytic germ unital coefficient normalization characteristic recursion',new_component='New receiver guard probe: rational Γnormalizer evaluator uses exp/log only plus positive integrals, not a finite algebraic/EML inverse primitive; fixed-B preservation is *algebraic, not an HSI/Fold realization.',boundary='Positive-characteristic coefficient/Frobenius and selected real branch guards are distinct from normal complex-vonNeumann CP. No native Fold/EML operations are inferred.'),
'group':dict(query='group convolution conditional history disintegration averaging trace augmentation multiplication',new_component='Fresh source2609.18348 shared-intermediate disintegration product is compared to actual twisted β(B) multiplicativity; scalar erasure is isolated exactly as T_B.',boundary='Atomless L1 DunfordPettis ideal assumptions do not transport to finite matrices or the group vonNeumann trace; augmentation and normalization remain separate.'),
'geometry':dict(query='Hamiltonian moment graph tensor period orientation global cover metric law transition',new_component='New crossline input test: actual full coefficient history and normalized corner state can be retained before scalar summaries; degree7 alternative completions demonstrate retained choice outside the finite moment band.',boundary='No period/Floer/chain/orientation/native tensor map is supplied by the analytic state receiver. Geometry/integral line producers must be bound with their exact metric and seam guards.'),
'finiteancilla':dict(query='complete entropy BKM centered kernel invariant corners accessible faithful reference stabilization',new_component='New actual coefficient receiver has entire fixed-B centered sector: any nonconstant centered b inB has A_gamma(b)=0; centered allA gap is0 despite positive nonfixed Fourier rates.',boundary='Source centered-corner endpoint and faithful-reference guards must use relative E_B quotient; positive nonfixed gap cannot become a global positive entropy constant or original81 M3tensorM3 adapter.'),
}
def family(fid,parent=''):
 z=fid.casefold()
 if any(t in z for t in ('degree7','moment-completion','unitary-moment','extension-test')):return 'choice'
 if any(t in z for t in ('mellin','foxh','foxh','gamma-normalization','positive-atom','positive-mixture','gamma-sum','random-completion','compact-density','compact-score','total-variation','selected-tv','positive-finite-eml','clock-37471','atomic-tail','original-p','effective-actual','original-law-cell','actual-law-cell','original-clock-laws','original-clock-dirichlet','clock-positive-rate','original-positive-domain-jump','tilted-jump','positive-heat','compact-observer','practical-whole')):return 'wholeobserver'
 if 'stein' in z or 'jump-discrepancy' in z:return 'stein'
 if 'contact' in z or 'spectrum' in z or 'spectral' in z or 'gap' in z or 'trace-choice' in z:return 'contact'
 if any(t in z for t in ('log7','araki','entropy-convergence','bounded-density','normal-entropy','entropy-adapter','fejer-relative','domination')):return 'normalentropy'
 if any(t in z for t in ('bkm','ancilla','fixed-projection','hc-hostile','entangled','complete-order')):return 'finiteancilla'
 if any(t in z for t in ('state','full-group','rank7','central-free','word-ball','free-window','free-fibre','schur-diagonal','signed-m7','poisson-channel','expectation-relative','normal-cp')):return 'coefficient'
 if any(t in z for t in ('pde','force','half-divergence','weighted-recorder','normal-compensated','weighted-adjoint','full-field','checkpoint','conservative-transport')):return 'weighted'
 if any(t in z for t in ('third-jet','full-jet','law','transition','topological-power')):return 'lawjet'
 if any(t in z for t in ('cosine','metric','graph-dimension','heat-adapter','rank-two','fullmetric','volume-selection','trial-ceiling')):return 'metric'
 if any(t in z for t in ('hsi','fold','eml','frobenius','recursion','polynomial-differential','q-power','germ-operation','inverse-value','real-cubic')):return 'fold'
 if any(t in z for t in ('augmentation','root-pair','rootcurve','root-conic','localization','chain-product','work2','heisenberg-history')):return 'group'
 if 'difference' in z or 'campanato' in z:return 'sector'
 return 'geometry'
# Cache the immutable databases once; ordering and validation exactly match
# theory357_literature.card_query, without repeating manifest IO per query.
conns=[];allissued={};backend=[]
for name in ('september-2026','october-2026-high-value'):
 root=ROOT/'literature'/name;manifests=intake.load_shard_manifests(root);census,assignments=intake.load_assignments(root)
 db=root/'search.sqlite';conn=sqlite3.connect(db.as_uri()+'?mode=ro&immutable=1',uri=True)
 meta={k:json.loads(v) for k,v in conn.execute('SELECT key,value FROM index_meta')};intake._check_index_metadata(meta,manifests,census,root)
 conns.append((name,conn,assignments));backend.append(dict(library=name,index=meta,database_bytes=db.stat().st_size,readonly=True,immutable=True));allissued[name]={}
def source_query(q,limit=2):
 out=[];expr=intake._fts_expression(q)
 for name,conn,assignments in conns:
  hits=[];seen=set()
  for clause in (expr.replace(' OR ',' AND '),expr):
   if not clause:continue
   for payload,score in conn.execute('SELECT c.payload,bm25(cards_fts) FROM cards_fts JOIN cards c ON c.mechanism_id=cards_fts.mechanism_id WHERE cards_fts MATCH ? ORDER BY bm25(cards_fts),c.mechanism_id LIMIT ?',(clause,limit)):
    c=json.loads(payload)
    if c['mechanism_id'] in seen:continue
    seen.add(c['mechanism_id']);allissued[name][c['mechanism_id']]=c;hits.append(dict(full_card=c,score=score,lexical_match='all-terms' if ' AND ' in clause else 'OR-fallback'))
   if len(hits)>=limit:break
  out.append(dict(library=name,matches=hits[:limit],limit=limit,native_checker_calls=0,automatic_promotions=0))
 return out
start=time.perf_counter();unique={}
for r in x['incidences']:unique.setdefault(r['binding']['facet_id'],r)
owner=ReviewedFrontier(json.load(open(ROOT/'search-current.json')));queries=[]
try:
 for fid,r in unique.items():
  fam=family(fid);f=families[fam];terms=re.sub(r'^(t?\d+)-(frontier-)?','',fid).replace('-',' ')
  q=terms+' '+f['query'];queries.append(dict(kind='facet',address=fid,question=q,changed_input=f['new_component'],family=fam,source_libraries=source_query(q),reviewed_atlas=owner.query(q,limit=2),receiver_guard=f['boundary'],automatic_promotions=0))
 for p in x['parents']:
  parent=p['row']['commitment_id'];q=p['row']['original_question']+' '+parent.replace('-',' ');queries.append(dict(kind='parent',address=parent,question=q,source_libraries=source_query(q),reviewed_atlas=owner.query(q,limit=2),automatic_promotions=0))
 for i,s in enumerate(x['source_actions']):
  parent=s['commitment_id'];a=s['literal_action']['full_root_retained_source_action']['action'];q=parent.replace('-',' ')+' '+str(a.get('next_action',a.get('action','')));queries.append(dict(kind='source-action',address=str([3,4,5,6,7,14,28,29,38,39,40,45][i]),question=q,full_action_ref=s['full_action_ref'],source_libraries=source_query(q),reviewed_atlas=owner.query(q[:4000],limit=2),automatic_promotions=0))
 for fam,f in families.items():queries.append(dict(kind='orthogonal-afterfeedback',address=fam,question=f['query'],source_libraries=source_query(f['query']),reviewed_atlas=owner.query(f['query'],limit=2),automatic_promotions=0))
 owner.verify()
finally:owner.close()
for name,conn,assignments in conns:
 count=intake.verify_issued_source_pins(list(allissued[name].values()),assignments)
 backend[next(i for i,b in enumerate(backend) if b['library']==name)]['unique_issued_cards']=len(allissued[name]);backend[next(i for i,b in enumerate(backend) if b['library']==name)]['source_files_checked']=count;conn.close()
obj=dict(schema='Theory372AnalyticAfterfeedbackActualSearch-v1',queries=queries,families=families,backend=backend,wall_seconds=time.perf_counter()-start,first_origin_claimed=False,source_ranking='all-terms-first; OR fallback; BM25; multiple mechanisms per paper',algorithm='campaign-local cached read-only execution of published card_query SQL and manifest/source-pin guards',automatic_promotions=0,native_ports=0,native_checker_calls=0)
with gzip.open(O/'afterfeedback-search-v1.json.gz','wt') as f:json.dump(obj,f,indent=2,ensure_ascii=False,sort_keys=True)
print(json.dumps(dict(status='PASS',queries=len(queries),wall_seconds=obj['wall_seconds'],families=14,backend=[{k:v for k,v in b.items() if k!='index'} for b in backend])))
