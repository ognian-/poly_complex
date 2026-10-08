"""Root publication specification: coherent receiver families, exact guards."""
from pathlib import Path
from hashlib import sha256
import json,subprocess
R=Path(__file__).resolve().parents[2]
def pin(p):return dict(path=p,sha256=sha256((R/p).read_bytes()).hexdigest())
def write(p,v):
 q=R/p;q.parent.mkdir(parents=True,exist_ok=True);q.write_text(json.dumps(v,indent=2,sort_keys=True)+'\n')
opening=json.loads((R/'campaign-code/theory357/baseline.json').read_text());data=json.loads((R/'theory356-publication.json').read_text())['current']
for name in ('search-manual.md','search-current.json'):
 raw=subprocess.check_output(['git','show',opening['commit']+':'+name],cwd=R);(R/('theory357-baseline-'+name)).write_bytes(raw)
write('theory357-baseline.json',dict(**opening,data=data,current={k:pin(v) for k,v in data.items()},starting_work=41578,baseline_policies={k:pin('theory357-baseline-'+k) for k in ('search-manual.md','search-current.json')}))
g='theory357-geometric-adjudication.md';p='theory357-poly-adjudication.md';c='theory357-computation-adjudication.md';a='theory357-analytic-adjudication.md';f='theory357-discovery-followups.md';s='theory357-search-phase.md';m='theory357-primitive-cm-adjudication.md'
rows=[
 ('search-federation','Prospective multi-mechanism September/October and original-slot retrieval',s,'backlog','unread slot proof producers and future intake-version join'),
 ('reviewed-contracts','Actual typed reviewed mechanism proposal/probe/feedback service',s,'source-ports','new typed receiver roles and portable mechanisms remain to review'),
 ('affine-log-metric','Actual affine cube logarithmic metric and Euclidean distortion',p,'marked-affine-cover','native meridian-marked integral cellular metric adapter'),
 ('affine-periods','Four actual geometric tori with primitive integral meridian periods',p,'marked-affine-cover','other80periods and all84-class original cellular comparison'),
 ('affine-snc','Explicit SNC Fermat compactification and rational weight filtration',p,'marked-affine-cover','integral weight lattices, extensions and marked period map'),
 ('work2-group','Ordered17circuits and actual14-generator free group presentation',p,'work2','OMG/BBG/RAAG inverse and broader group interpretation remain distinct'),
 ('work2-filtration','Class-two free-group Magnus witness and deck augmentation contrast',p,'work2','all-degree or geometric filtration comparison'),
 ('work2-correction','Actual integral deck chain transport and dense nonuniform feasible correction',p,'work2','optimal nonuniform radius and retained norm attainment'),
 ('integral-exterior','Actual signed integral seam exterior products and completion-period obstruction',p,'poly','general field Schreyer producer and integral descent'),
 ('full-metric','Full native cell metric/projector and attachment-response transport',p,'rdic','geometric cellular metric and normalized diffuse adapters'),
 ('retained-choice','Entire diagonal dual-number choice fibre with parallel obstruction',p,'object','nonlocal splitting fibre and all coherent object laws'),
 ('abelian-shear','Actual abelian surface law, metric and Gamma/RDIC transport',p,'object','original native all-arity cellular and weighted diffuse comparison'),
 ('prefix-prism','Whole-box nonlinear prefix homotopy, signed prism and retained preimage histories',p,'poly','native original C4 remains0; full all-box cellular comparison'),
 ('raw-eml','Executed234-node primitive values, Jacobian and Hessian',c,'eml','other certified native domains and numerical-conditioning analysis'),
 ('activation','Actual413-node branch-aware exp/log activation reconstruction',c,'eml','complex inverse/branch continuation and other generating pairs'),
 ('recorder','Parameterized literal seven-row recorder with complete independent tails',c,'fold','universal machine instantiation and native source flow/observer comparison'),
 ('routing','Actual125-branch625-slot simultaneous Hamiltonian route',c,'compiler','native chain, full forcing and observer avoidance'),
 ('cutoff','Separately typed flat smooth primitive with effective all-order jets',c,'eml','full force/source compiler and native chain adapter'),
 ('dispatch','Literal dispatch-to-retained-recorder analytic cell conjugacy',c,'object','floor seam global geometric compiler adapter'),
 ('generator-laws','Transported object laws and actual nongenerating syntax invariant',c,'eml','classification of generating primitive/inverse pairs'),
 ('polynomial-fibre','Positive polynomial/exponential Fold receiver and uniqueness',c,'fold','original Fold adapter and unital uniqueness import'),
 ('gamma-observer','Actual infinite-mean law tilted Stein observer and bounded kernel',a,'entropy','additional effective discrepancy/coercive receiver algorithms'),
 ('gamma-coercive','Actual fractional-moment coercive tightness guard',f,'entropy','quantitative useful distributions and response measurements'),
 ('gamma-ancilla','Literal M81 finite-ancilla expectation and faithful entropy bound',a,'entropy','all native ancillary sizes, optimum and infinite/solid amplification'),
 ('gamma-regularity','Actual Hilbert derivative/difference regularity and corrected coefficients',a,'entropy','non-Hilbert Campanato and full source-domain equivalence'),
 ('diffuse-gamma','Actual original A_a commutator Gamma channel and maximal domain',a,'rdic','weighted multiplier heat and geometric nonlinear RDIC comparison'),
 ('cutoff-mellin','Actual diffuse fixed-sector flat cutoff and operator Gamma Mellin identity',f,'rdic','gapless strong domains, unbounded ports and positive-heat Fox-H producer'),
 ('ricci-trace','Infinite normalized spectral probability observer and collapse',a,'rdic','geometric/zeta trace and retained period/heat bridge'),
 ('positive-heat','Actual positive-a matrix heat Mellin strip',a,'rdic','inner Mellin integral Gamma quotient/Fox-H formula'),
 ('thimble','Literal integral stored sphere bounds in unramified total family',g,'geometry','fiberwise Hodge/semistable/global higher filler comparison'),
 ('global-choice','Global projective kernel/cokernel resolutions with deck-exchanged choices',g,'geometry','retained-choice semistable descent on one native carrier'),
 ('gale','Literal Gale graph and complete rational H2 Chow action',g,'geometry','higher-target actual correspondence and new independent cubic producer'),
 ('cm-switch','Four actual non-permutation biquadratic CM maps and divisor kernels',g,'geometry','primitive general CM fields and Kuga-Satake targets'),
 ('primitive-cm','Actual primitive quartic CM surface/divisor switch with alternate proof',m,'geometry','general primitive CM types and numeric Betti/theta marking'),
 ('higher-expansion','Literal triangle collapse and retraction-preserved old boundary guard',g,'geometry','native general5/7 attaching maps and higher-cell seams'),
 ('geometric-adapters','Actual toric biRees, compact-type Jacobian and definable graph instances',g,'geometry','nontrivial degeneration, universal Jacobian and effective algebraization'),
 ('cubic-planes','Exact cubic directrix exclusion and independent-span criterion',g,'residual-scroll','planes away from directrix or other independent cycle producer'),
 ('integral-source-guards','Actual coefficient/valuation and measure observers with integral saturation control',g,'source-ports','Hermitian saturation, broader graded fields and adaptive likelihood'),
 ('building','Actual rational SL3 building and full flag boundary maps',g,'geometry','standing covolume/arithmeticity globalization'),
 ('prismatic','Actual point prismatic source-premised finite filtered complex',g,'geometry','general integral prismatic and solid tensor/limit bridge'),
 ('moment','Actual moment correspondence local primitive comparison',g,'geometry','categorical Floer chain and response receiver')]
components=[dict(slug=x,title=t,proof=pr,parent_slug=pa,debt=d) for x,t,pr,pa,d in rows]
schemas=[]
ports=[('GammaObserverAncilla','Theory357GammaReceiverInput','Theory357GammaReceiverConstruction','theory357_services.gamma',a),('DiffuseCommutatorGamma','Theory357DiffuseGammaInput','Theory357DiffuseGammaConstruction','theory357_services.diffuse',a),('NamedCrossLineage','Theory357NamedCaseInput','Theory357NamedCaseConstruction','theory357_services.cases','theory357-main-integration.md'),('EMLFoldRecorder','Theory357EMLFoldInput','Theory357EMLFoldConstruction','theory357_services.computation',c)]
for name,ins,out,fn,pr in ports:schemas.append(dict(name=name,inputs=[ins],output=out,executor=fn,proof=pr,guards=['supplied literal parameters and native receiver only','frozen dependencies; strict integer automatic_promotions=0','no source-card hydration or universal benchmark output']))
for slug,title,pr,pa,d in rows:schemas.append(dict(name='Written-'+slug,inputs=[],output='Theory357Written-'+slug,executor=None,proof=pr,guards=['written receiver-local construction with imported premises explicit','native finite companions do not promote deeper geometry/analysis',d]))
def coord(slug,values,labels,carrier,coeff,kind,proof):return dict(slug=slug,values=values,axes=[dict(labels=labels)],carrier=carrier,coefficient=coeff,kind=kind,scope='exact named receiver and guard; no carrier identification',proof=proof)
coordinates=[
 coord('snc-weights',[10,30,20,24],['W3','W4','W5','W6'],'actual affine Fermat cube cover','Q','rational weight-graded H3 ranks',p),
 coord('snc-strata',[5,10,30,0],['surfaces','elliptics','triplepoints','quadruplepoints'],'Fermat cubic3SNCboundary','Z','actual coordinate strata counts',p),
 coord('filtered-period-target',[4,20,60],['log_weight6_subobject','remaining_weight6_quotient','lower_weights'],'actual rational affine H3','Q','pure log subobject and remaining weight targets; no native weight assignment',p),
 coord('group-separator',[40,14],['source_edge_presentation','native_graph'],'two declared Work2 group presentations','Z','abelianization ranks prohibit isomorphism',p),
 coord('group-ranks',[41,54,17,14,3],['vertices','edges','circuits','squares','hexagons'],'actualWork2routefacegraph','Z','exact graph inventory',p),
 coord('affine-log',[9,3,729],['metric','length','volume'],'complex3dim affine cube tangent','R','logarithmic metric scale',p),
 coord('metric-energy',['17/16','1'],['before','fixed-metric-after'],'actual addressed324cell diagonal metric','Q','determinant-only energy hostile',p),
 coord('recorder',[8,13,41,125,625],['symbols','states','rules','branches','slots'],'actual supplied finite recorder','Z','table and full-box schedule sizes',c),
 coord('raw-jets',[234,230,0],['nodes','E_calls','macro_derivative_substitutions'],'actual Theory356 DAG','Z','actual executed primitive jet counts',c),
 coord('activation',[413,411,1024],['nodes','E_calls','bits'],'strictpositiveactivation','Z','actual certified interval execution',c),
 coord('gale-push-eta',[0,4],['alpha_target','beta_target'],'literalGaleellipticproductquadric','Q','corrected fullH2push of primitive eta',g),
 coord('gale-index',[16,8,-2],['map_degree','graph_degree','eta_square'],'literalGalegraph','Z','actualdegreeandpairing',g),
 coord('cm-codim',[6,4,8,2,6],['surface','divisorkernels','pushedfactor','divisoroutput','graphhostileoutput'],'primitivequarticCMfourfactors','Z','proper push grading',m),
 coord('entropy-witness',['249/500','749/500','751/1000'],['epsilon','first_eigen','other_eigen'],'actualM81density','Q','faithful improved entropy upper witness',a),
 coord('prism',[3,1,0],['singular_prism_simplices','boundary_identity','original_C4_added'],'routed2simplex singular receiver','Z','actual singular prism guard',f),
 coord('mellin-fibre',['17','1/17','1/289','2/4913','6/83521'],['h','sminus1','sminus2','sminus3','sminus4'],'actualA_a a1 x2 offcommutant','Q','Gamma Mellin fibre moments',f)]
links=[['affine-log-metric','full-metric','full metric must transport; determinant and carrier rank do not provide native comparison'],['abelian-shear','diffuse-gamma','two explicit normalized Gamma receivers with carrier/domain guard retained'],['raw-eml','routing','analytic affine kernel composes with separately typed smooth Hamiltonian pulses'],['recorder','dispatch','actual retained state/tail branch conjugacy on analytic cells'],['cutoff','cutoff-mellin','flat profile produces actual shifted-Gamma functional calculus with positive gap'],['generator-laws','polynomial-fibre','syntax invariants prevent law or quotient casts into generating completeness'],['affine-periods','affine-snc','integral meridian periods and rational weights retain distinct comparison debt'],['work2-group','work2-filtration','ordered native loops produce actual degree-two group information'],['global-choice','retained-choice','chosen complements retained as fibres; deck transport does not select canonical splitting'],['gale','cm-switch','actual divisor/graph cycle producers replace complex-period-only suggestions'],['cm-switch','primitive-cm','primitive quartic receiver with separate divisor-product alternate route'],['routing','prefix-prism','actual singular homotopy produces signed prism; no original C4 cast'],['higher-expansion','work2-correction','retraction guard preserves old nonboundaries under controlled extension']]
works=[dict(title=c['title'],proof=c['proof']) for c in components]+[dict(title='Theory357 full-scope adjudication, executable search and persistent successor',proof='theory357-main-integration.md')]
spec=dict(schema='Theory357RootPublicationSpec-v1',title='Actual retained cross-lineage constructors and full-scope discovery frontier',automatic_promotions=0,main_review=pin('theory357-main-integration.md'),components=components,schemas=schemas,coordinates=coordinates,links=links,coherences=[],guards=['receiver-local actual construction or explicitly source-premised schema','coefficient/domain/branch/orientation/variance/grading/native realization retained','independent reconstruction, finite computation, written proof and Lean kernel authority separate','automatic_promotions=0','missing producer remains a guarded question'],active_search=dict(backend='theory357_live_search_current',entrypoint='apoly/theory357_search.py'),first_work=41578,works=works)
write('theory357-publication-spec.json',spec)
print('spec',len(components),len(schemas),len(coordinates),len(works))
