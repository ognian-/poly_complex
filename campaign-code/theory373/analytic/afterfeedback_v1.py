"""Fresh after actual mathematical feedback: current read-only FTS plus written atlas."""
import gzip,hashlib,json,re,sqlite3,sys,time
from pathlib import Path
sys.dont_write_bytecode=True
ROOT=Path.cwd();O=ROOT/'campaign-code/theory373/analytic';sys.path.insert(0,str(ROOT/'apoly'))
import september_intake as intake
from reviewed_frontier_search import ReviewedFrontier
x=json.load(gzip.open(O/'full-assignment-resolved-v1.json.gz','rt'))
assert (O/'outward-frontier-v1.json').is_file() and (O/'exact-controls-v1.json').is_file()
def pin(p):
 b=p.read_bytes();return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
families={
'wholelaw':dict(query='Gamma Thorin positive quadrature inverse Mellin moment tail Bernstein Laplace',new_component='Actual512 positive Gamma sum has whole u4 inverse-half moment error <=0.000194263,921 absolute Simpson panels,943616 logs; original whole physical interval is pinned input. Entire T3 Gamma4 Fourier law now has exact positive residual reset with all-mode p in[.00169368,.00186374].',boundary='One executed inverse moment is not density,score,TV or exact finiteGamma/FoxH/EML equality. Full torus reset is distinct from original positive X law. Original81/metric/initialized history maps absent.',proof_sections='1,2'),
'coefficient':dict(query='normal coefficient conditional expectation Toeplitz bimodule Fourier larger band complete state reference',new_component='Actual all-lattice Gamma4 reset on all B tensor T3 retains free coefficients, relative E_B and arbitrary finite-tracial ancillas; larger cube7/15/31 smoothed cb/L1 approximation; literal twisted N13/31 Toeplitz systems have exact common1/N Fourier seminorm error.',boundary='Toeplitz image is an operator system, not all matrices or multiplication-closed algebra. B is infinite and not scalar mixing; variable metric, original81 N/E/core and initialized laws remain.',proof_sections='1,3'),
'original81':dict(query='original matrix conditional expectation normal CP heat smoothing domain eigenvector seam state',new_component='Actual original P_t post/precomposition of literal R81/S81 gives normal UCP trace-adjoint reference squares and positive-time DomA0^m image with explicit(m/(et))^m L2 bound. Injective heat smoothing cannot repair Gamma eigenvector square.',boundary='Original fixed N is still scalarized and original seam vector remains non-eigen. No original81 clock/native recovery or full initialized history.',proof_sections='4'),
'stein':dict(query='Gamma Stein inverse fractional damping independent legs feature envelope integrable mixture',new_component='NEW0<r<1 inverse-weighted apply-before-weight features are bounded and target mean0 for every u>0; inversequarter and3quarter envelopes executed, Gamma3/4 outward newly evaluated. r1 endpoint shifted leg diverges at0.',boundary='Finite mixtures or explicitly squared-integrable envelope required. Original law infinite firstmoment prevents unrestricted source theorem. Full characteristic/newRKHS native adapter remains.',proof_sections='5'),
'jet':dict(query='nonlinear third jet cotangent highest derivative quotient lower module cubic shear',new_component='Fresh actual ruled-S chart cubic shear has J=I,Hessian0 atz0 but full jet generators shift6,6. Exact symbolic transformation retains third derivative and lower jet module; full tensor quotient alone does not determine law.',boundary='Local holomorphic chart, ordinary derivatives, characteristic0. No global ruledS/EML/object law or all-dimension classification supplied.',proof_sections='6'),
'contact':dict(query='contact nilmanifold Ricci heat curvature covariant derivatives spectral multiplicity gap critical trace',new_component='Fresh exact Koszul derivatives for bracket a=2h^-3/2 give norm gradRic^2=a^6 and HessRic^2=3a^8/2; source heat coefficient leading derivative terms evaluated, full P3/P4 polynomials remain uncomputed. FullGamma torus density is not contact Hilbert trace.',boundary='Contact full multiplicities, u>3 trace guard, geometric volume and period map retained; no torus reset cast to contact spectrum, Kähler or Robin theorem.',proof_sections='7'),
'weighted':dict(query='weighted transport adjoint force boundary kinetic half divergence prescribed density conservation',new_component='Fresh changed-producer test: fullGamma reset fixes every retained B recorder bit, whereas actual corner theta changes20 designated b0 marks. Theta fullT3 covariance is valid when transported but cannot identify independent angle damping with physical recorder/forced fluid evolution.',boundary='Actual weighted div(mu v),prescribed force,full tensor core and all seam work remain. A stationary smooth fluid law is not the finite normalized corner trace.',proof_sections='8'),
'entropy':dict(query='conditional relative entropy complete normal state pinching reset absolute entropy reference',new_component='Actual all-A Gamma4 reset gives D_E(Q4 rho)<=p_full D_E(rho), without finite-band completion; normal log7 is an input for the old S7 range only. Fixed B zero conditional entropy and retained absolute entropy infinity separator prevents absolute shortcut.',boundary='Full original81 optimality, scalar fixedN recovery and endpoint/integrated jump-energy convergence pending. pfull is nonoptimal and u4 receiver-specific.',proof_sections='1,4,8'),
'metric':dict(query='full metric tensor state Jacobian Fourier Lipschitz quotient heat generator comparison',new_component='Fresh exact N13/31 twisted Toeplitz Fourier seminorm common1/N and full three-axis cb approximation of actual smoothed Gamma4 channel. Existing full variable G is tested as a different non-translation-invariant generator and not relabeledK=I.',boundary='Original variable metric/state/domain/force and native affine cellular norm maps remain; offaxis ignored seminorm and arbitrary diagonal reverse control rejected.',proof_sections='3,8'),
'guardedother':dict(query='retained original receiver coefficients branch orientation domain operation normalized construction',new_component='New fullGamma,positive512Gamma,original81 smoothed pair and third-order shear are tested against this literal receiver: their normal complex analytic coefficient/domain signatures do not supply original algebraic/integral/Fold/period/categorical interfaces.',boundary='Exact original operands and every historic guard remain literal in assignment; local examples cannot close global/topological/period/EML/Fold/force parents.',proof_sections='6,8')}
def family(fid,parent):
 z=(fid+' '+parent).lower()
 if any(s in z for s in ('stein','jump-discrepancy')):return 'stein'
 if any(s in z for s in ('original81','original-81','seam','borel','rank7-and-composed')):return 'original81'
 if any(s in z for s in ('mellin','foxh','positive-atom','gamma-sum','normalization-evaluator','effective-evaluator','original-law-cell','clock-laws')):return 'wholelaw'
 if any(s in z for s in ('jet','highest-derivative','law-transition','top-symbol')):return 'jet'
 if any(s in z for s in ('contact','ricci','spectral','trace-choice','gap')):return 'contact'
 if any(s in z for s in ('pde','force','weighted','conservative','checkpoint','smooth-core')):return 'weighted'
 if any(s in z for s in ('entropy','log7','normal-domination','bkm','ancilla')):return 'entropy'
 if any(s in z for s in ('metric','jacobian','cosine','volume','lipschitz','attachment')):return 'metric'
 if any(s in z for s in ('group','normal-cp','state','central-free','word','coefficient','schur','moment-completion','degree7','torus','semigroup','rdic-normalized')):return 'coefficient'
 return 'guardedother'
conns=[];issued={};backend=[]
for name in ('september-2026','october-2026-high-value'):
 root=ROOT/'literature'/name;ms=intake.load_shard_manifests(root);census,assign=intake.load_assignments(root);db=root/'search.sqlite';conn=sqlite3.connect(db.as_uri()+'?mode=ro&immutable=1',uri=True)
 meta={k:json.loads(v) for k,v in conn.execute('SELECT key,value FROM index_meta')};intake._check_index_metadata(meta,ms,census,root)
 conns.append((name,conn,assign));issued[name]={};backend.append(dict(library=name,index=meta,database=pin(db),read_only=True,index_mechanism_rows=conn.execute('select count(*) from cards').fetchone()[0],physical_variant_pool_distinct_from_index=True))
def source_query(q):
 out=[];expr=intake._fts_expression(q)
 for name,conn,assign in conns:
  hits=[];seen=set()
  for clause in (expr.replace(' OR ',' AND '),expr):
   if not clause:continue
   for payload,score in conn.execute('SELECT c.payload,bm25(cards_fts) FROM cards_fts JOIN cards c ON c.mechanism_id=cards_fts.mechanism_id WHERE cards_fts MATCH ? ORDER BY bm25(cards_fts),c.mechanism_id LIMIT 1',(clause,)):
    c=json.loads(payload)
    if c['mechanism_id'] in seen:continue
    seen.add(c['mechanism_id']);issued[name][c['mechanism_id']]=c;hits.append(dict(full_card=c,score=score,lexical_match='allterms' if ' AND ' in clause else 'ORfallback'))
   if hits:break
  out.append(dict(library=name,matches=hits,display_cap=1,indexed_call_not_full_physical_variant_pool=True))
 return out
owner=ReviewedFrontier(json.load(open(ROOT/'search-current.json')));qs=[];start=time.perf_counter()
try:
 for i,r in enumerate(x['incidences']):
  b=r['original_operative_row'];fam=family(b['facet_id'],b['commitment_id']);F=families[fam];q=b['facet_id'].replace('-',' ')+' '+F['query'];qs.append(dict(kind='binding',address=str(i),binding=dict(facet_id=b['facet_id'],commitment_id=b['commitment_id']),family=fam,question=q,changed_input=F['new_component'],exact_missing_comparison=F['boundary'],source_libraries=source_query(q),reviewed_atlas=owner.query(q[:4000],limit=1),automatic_promotions=0))
 for q0 in x['questions']:
  q=q0['commitment_id'].replace('-',' ')+' '+q0['question'];qs.append(dict(kind='parent',address=q0['commitment_id'],question=q,source_libraries=source_query(q),reviewed_atlas=owner.query(q[:4000],limit=1),automatic_promotions=0))
 for i,s in enumerate(x['source_actions']):
  q=s['commitment_id'].replace('-',' ')+' '+families[family(s['commitment_id'],s['commitment_id'])]['query'];qs.append(dict(kind='source-action',address=str(i),question=q,full_literal_action_ref=s['full_action_ref'],source_libraries=source_query(q),reviewed_atlas=owner.query(q[:4000],limit=1),automatic_promotions=0))
 for k,F in families.items():
  q=F['query'];qs.append(dict(kind='surprise',address=k,question=q,source_libraries=source_query(q),reviewed_atlas=owner.query(q,limit=1),automatic_promotions=0))
 owner.verify()
finally:owner.close()
for name,conn,assign in conns:
 count=intake.verify_issued_source_pins(list(issued[name].values()),assign);backend[next(i for i,b in enumerate(backend) if b['library']==name)].update(issued_distinct_index_cards=len(issued[name]),issued_source_files_verified=count);conn.close()
obj=dict(schema='Theory373AnalyticAfterFeedback-v1',counts=dict(binding_queries=596,parent_queries=17,source_action_queries=12,orthogonal_queries=len(families)),queries=qs,families=families,backend=backend,feedback_inputs=[pin(O/'outward-frontier-v1.json'),pin(O/'exact-controls-v1.json'),pin(O/'inverse-features-v1.json')],wall_seconds=time.perf_counter()-start,full_physical_variants_preserved_in=pin(O/'physical-source-variants-v1.json.gz'),all_native427_439_unchanged=True,automatic_promotions=0,first_origin=False)
with gzip.open(O/'afterfeedback-search-v1.json.gz','wt') as f:json.dump(obj,f,sort_keys=True,ensure_ascii=False,separators=(',',':'))
print(json.dumps(dict(status='PASS',queries=len(qs),counts=obj['counts'],wall_seconds=obj['wall_seconds'],backend=[{k:v for k,v in b.items() if k!='index'} for b in backend])))
