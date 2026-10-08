from pathlib import Path
from hashlib import sha256
import json
R=Path(__file__).resolve().parents[3]
def pin(p):return dict(path=p,sha256=sha256((R/p).read_bytes()).hexdigest())
def write(p,d):q=R/p;q.parent.mkdir(parents=True,exist_ok=True);q.write_text(json.dumps(d,indent=2,sort_keys=True)+'\n')
p='theory358-affine-phase.md';w='theory358-work2-flow.md';g='theory358-geometric-adjudication.md';e='theory358-eml-fold-adjudication.md';a='theory358-analytic-adjudication.md';t='theory358-thorin-quadrature.md';m='theory358-main-integration.md';per='theory358-period-adjudication.md'
rows=[
 ('affine-realization','Actual integral marked Kummer-affine realization',p,'affine-periods','chosen inverse/refinedphysicaldecomposition and integralweight/period refinements'),
 ('singular-comparison','Literal cubical singular comparison on all84classes',p,'affine-periods','chosenphysical inverse cell images and full84 periodforms'),
 ('log-metric-bound','Actual one-way logarithmic metric distortion bound',p,'affine-log-metric','inverse metric, addressed G, energy/operator/trace domain'),
 ('boundary-periods','Actual SNC boundary torus cycles and exact periods',per,'affine-periods','remainingweight3–5period producers, all84matrix and integralweight extensions'),
 ('sharp-flow','Sharp all-period nonuniform integral correction family',w,'work2-correction','arbitraryrank84modular norm optimum'),
 ('work2-poly-group','Chosen actual Work2 graph to poly group comparison','theory358-work2-group.md','work2-group','canonical chord choice, other sourcegroups and all-degree comparisons'),
 ('cosine-guard','Principal cosine inverse generator obstruction',e,'generator-laws','bounded multiplication/otherbranches/constants and generating classification'),
 ('odd-guard','Global odd primitive syntax obstruction',e,'generator-laws','other constants/primitive pairs and generating classification'),
 ('elliptic-operand','Elliptic derivative and sheet are retained law operands',e,'abelian-shear','actual elliptic/native allarity law adapter'),
 ('chebyshev-heat','Actual cosine metric, Gamma moments and Chebyshev heat',e,'full-metric','originalpoly/diffuse law metric trace domain adapter'),
 ('reviewed-roles','Nine common EML/Fold proposal probe feedback paths',e,'reviewed-contracts','newreceiver roles and missing original producer operands'),
 ('forced-recorder','Actual146branch730pulse normalized forcing construction',e,'routing','universal table, full observer avoidance and original chain functor'),
 ('finite-ancilla','Allfinite native sparse ancillary Gamma clock',a,'gamma-ancilla','nativecomplexGram/supportlogs/infinite amplification'),
 ('entropy-orbit','Actual original-clock entangled orbit entropy',a,'gamma-ancilla','optimal complete entropy constant'),
 ('thorin-quadrature','Certified actual Thorin clock and tilted multiplier data',t,'gamma-observer','actualmu lawcell masses and coercive chart inverse'),
 ('nonhilbert-regularity','Finite allp derivative difference and endpoint comparison',a,'gamma-regularity','uniform infinite nonHilbert Campanato/domain bridge'),
 ('ricci-inputs','Integral cycles with distinct Ricci and normalized trace guards',a,'ricci-trace','simultaneous metric/complex convergence and RDIC trace map'),
 ('cubic-obstruction','Complete pinned cubic Q2 plane obstruction',g,'cubic-planes','extensionplanes/traces/otherindependent surfaces and target'),
 ('gale-fourfold','Actual K3product degree192 quadric cycle producer',g,'gale','standing cubic/octic/KS marked target adapter'),
 ('nonconstant-rees','Actual nonconstant conic line biRees family',g,'geometric-adapters','sourcegeodesic guard and actual cycle specialization'),
 ('semistable-choices','Actual ramified semistable retained ruling choices',g,'global-choice','originalbase descent and marked cycles'),
 ('hermitian-saturation','Actual Hermitian cubic integral numerical saturation',g,'integral-source-guards','generalq/r and finitecover descent'),
 ('higher-thimbles','Actual integral5and7 total-family thimbles and seams',g,'higher-expansion','prescribedgeneral ruling/ambient boundaries on intendedreceiver'),
 ('guarded-geometric','Actual CM Jacobian definable Floer building prismatic guards',g,'geometric-adapters','universal operations/maps and source exacthypotheses'),
 ('remaining-facets','New coefficient splitting filtration field and measure controls',m,'integral-exterior','fullnative adapters with nonunit/saturation/branch guards'),
 ('search-frontier','Complete prospective question search and persistent discovery frontier',m,'search-federation','wholecorpus semantic/firstorigin discovery and residualproducers'),
 ('trajectory','Fresh equal-budget typed trajectory evaluation','theory358-policy-lane.md','reviewed-contracts','independent temporal/lineage data and closed training readiness')]
components=[dict(slug=x,title=title,proof=proof,parent_slug=parent,debt=debt)for x,title,proof,parent,debt in rows]
ports=[
 ('AffinePhase','Theory358AffinePhaseInput','Theory358AffinePhaseConstruction','phase',p),
 ('SharpFlow','Theory358NativeFlowInput','Theory358NativeFlowConstruction','flow',w),
 ('Geometry','Theory358GeometricReceiverInput','Theory358GeometricReceiverConstruction','geometry',g),
 ('FiniteTableForcing','ActualFiniteTableSide6SmoothForcingInput358','ActualFiniteTableSide6SmoothForcingOutput358','forcing',e),
 ('Thorin','Theory358ThorinQuadratureInput','Theory358ThorinQuadratureConstruction','thorin',t),
 ('SparseAncilla','Theory358SparseAncillaInput','Theory358SparseAncillaConstruction','sparse',a),
 ('PrincipalCosine','Theory358StrictCosinePrimitiveInput','Theory358StrictCosinePrimitiveConstruction','cosine',e),
 ('OddInverse','Theory358OddInversePrimitiveInput','Theory358OddInversePrimitiveConstruction','odd',e),
 ('Chebyshev','Theory358ChebyshevMetricReceiverInput','Theory358ChebyshevMetricReceiverConstruction','chebyshev',e),
 ('SNCPeriods','ActualSNCTripleTorusInput358','ActualSNCTripleTorusConstruction358','periods',per)]
# Period port names are checked against the producer before publication.
schemas=[dict(name=name,inputs=[ins],output=out,executor='theory358_services.'+fn,proof=proof,guards=['literal actualinput required','exactdeclaredoutputsort; no sourcecards or benchmarkcasts','strictinteger automatic_promotions0'])for name,ins,out,fn,proof in ports]
for x,title,proof,parent,debt in rows:schemas.append(dict(name='Written-'+x,inputs=[],output='Theory358Written-'+x,executor=None,proof=proof,guards=['sourcepremised/written/finite authority separated',debt]))
def coord(slug,values,labels,carrier,kind,proof,coefficient='Z'):
 return dict(slug=slug,values=values,axes=[dict(labels=labels)],carrier=carrier,coefficient=coefficient,kind=kind,scope='declaredactualreceiver; guards and residuals retained',proof=proof)
coords=[
 coord('integral-comparison',[84,1134,0],['topclasses','positiveboundarycolumns','originalC4added'],'actualmarkedaffine/grid3skeleton','integral chain comparison counts',p),
 coord('phase-lipschitz',[4],['oneway_logarithmic_bound'],'actualXphase/map','one-way length bound; no inverse',p),
 coord('snc-boundary-lattice',[30,24,1],['actualtori','integralrank','saturationindex'],'actualSNCtripleboundarycycles','primitive exact native lattice',per),
 coord('coordinate-tori',[12,4,81],['tori','deckorbits','normdifferenceindex'],'actualcoordinateSNCtori','no integral eigensplitting',per),
 coord('sharp-flow',['1/10','1/80',82,126,85],['phase','optimum','unitflownonzeros','primitivecoefficients','periodconstraints'],'actualnativeoneedgephasefamily','sharp exact correction family',w,'Q'),
 coord('work2-quotient',[41,54,14,4,16],['vertices','edges','sourcefreerank','targetrank','addedsource2cells'],'actualWork2graph/chosenpolycomparison','separate source quotient counts','theory358-work2-group.md'),
 coord('recipe-roles',[49,56,9,7],['previouscontracts','currentcontracts','repairedstates','newrecipefamilies'],'frozenreviewedtypedstates','actual service role repair',e),
 coord('recorder-force',[146,730,41,0],['branches','pulses','rules','originalC4added'],'actualnewleftmovingfinite-tableflow','literal pulse construction sizes',e),
 coord('ancilla-blocks',[81,5,15,324],['orbitterms','Fourierblocks','squareblocks','expectedsparseentries'],'actualM81tensorMnGamma','n-independent compressed count; companionfamily',a),
 coord('thorin-mass',['1/2'],['totalmass'],'actualfiniteThorinmeasure','Thorin mass; not law mass',t,'Q'),
 coord('thorin-a1',['0.593836066846','1.106959468932','0.264031316667','0.318164627621'],['Psi_lower','Psi_upper','Psiprime_lower','Psiprime_upper'],'actuala1Thorin64cells','certified rational enclosures',t,'Q'),
 coord('nonfixed-projectors',['64/27','112/27','128/27','256/81','1168/81'],['s1','s2','s3','s4','sum'],'actualnativeGammafouriershells','exact l1 projector norm bounds',a,'Q'),
 coord('cubic-lifts',[6,8,7,2,0],['mod2','mod4','mod8','mod16','mod32'],'literal329cubicGrassmannian','complete contained-plane counts',g),
 coord('gale-degree',[192,32,2],['mapdegree','graphpushdegree','middlebasisrank'],'actualK3productquadricfourfold','full native middle cycle producer',g),
 coord('hermitian-lattice',[27,7,1],['lines','rank','Gramdeterminant'],'actualHermitiancubicF4','sourcepremised rank and exact saturation',g),
 coord('higher-fillers',[32,128],['fiveball_simplices','sevenball_simplices'],'actualtotalquadricfamilies','integral oriented thimble chains',g),
 coord('CM7-balance',[1296,90,0],['physicalfourtuples','balanced','unpaired'],'Jacobian y2=x7-1','bounded primitive-field divisor-pair census',g),
 coord('trajectory',[42,21,10,7],['receipts','canonicalactions','mathfamilies','dependencygroups'],'freshnativeportfolio','dependent family counts; no training', 'theory358-policy-lane.md')]
links=[
 ['affine-realization','boundary-periods','actual marked topology enables literal geometric period-class comparison; does not supply all84 evaluations'],
 ['affine-realization','work2-poly-group','marked torus group receives chosen actual Work2 surjection with changed-source relation disks'],
 ['singular-comparison','log-metric-bound','same actual phase map supports integral chains and one-way logarithmic geometry; no metric inverse'],
 ['sharp-flow','work2-poly-group','integral top-period correction and ordered group relation map retain different degrees and source changes'],
 ['cosine-guard','chebyshev-heat','principal inverse branch supplies an actual metric/Gamma heat chart despite unrestricted generator obstruction'],
 ['elliptic-operand','chebyshev-heat','retained inverse/sheet data govern actual law and metric adapters; not a carrier identification'],
 ['forced-recorder','finite-ancilla','actual smooth local viscosity and Gamma subordinated clock provide distinct normalized operator inputs'],
 ['finite-ancilla','entropy-orbit','exact actual-clock sparse matrices support literal entangled entropy witness'],
 ['thorin-quadrature','entropy-orbit','actual clock multiplier enclosures retain source positive law; do not replace it by law atoms'],
 ['finite-ancilla','nonhilbert-regularity','actual finite Fourier shell projections extend norm comparison to every finite ancillary size'],
 ['boundary-periods','ricci-inputs','actual integral cycles are new scale-test inputs; convergence and trace maps remain required'],
 ['gale-fourfold','cubic-obstruction','actual new higher cycle producer and pinned-target rational-plane obstruction remain distinct receivers'],
 ['nonconstant-rees','semistable-choices','nonconstant degeneration retains split central cycles and noncanonical choice descent'],
 ['reviewed-roles','search-frontier','new guarded recipe applicability feeds the actual current search with literal outputs required']]
spec=dict(schema='Theory358RootPublicationSpec-v1',title='Actual integral affine comparisons, higher cycle producers and complete discovery frontier',automatic_promotions=0,main_review=pin(m),components=components,schemas=schemas,coordinates=coords,links=links,coherences=[],guards=['freeze evidence not ontology','actualreceiver coefficients/domain/branch/orientation/degree/variance/trace guards retained','sourcepremised/written/exact/independent/formal authorities separate','nativeactualinputs required; no automaticpromotions or benchmarkcast','missingproducer survives in complete successor'],active_search=dict(backend='theory358_live_search_current',entrypoint='apoly/theory358_search.py'),first_work=41620,works=[dict(title=c['title'],proof=c['proof'])for c in components]+[dict(title='Theory358 fullscope integration and complete residual successor',proof=m)])
write('theory358-publication-spec.json',spec);print('spec',len(components),len(schemas),len(coords),len(spec['works']))
