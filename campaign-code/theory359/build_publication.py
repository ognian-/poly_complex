"""Root-reviewed typed publication specification, followed by append-only serializer."""
import json
from pathlib import Path
from hashlib import sha256
R=Path(__file__).resolve().parents[2]
def pin(p):return dict(path=p,sha256=sha256((R/p).read_bytes()).hexdigest())
def read(p):return json.loads((R/p).read_text())
def write(p,v):
 q=R/p;q.parent.mkdir(parents=True,exist_ok=True);q.write_text(json.dumps(v,sort_keys=True,indent=2)+'\n')
components=[]
def comp(slug,title,proof,debt,parent,authority='root-adjudicated written receiver-local proof with independently reconstructed exact data'):
 components.append(dict(slug=slug,title=title,proof=proof,debt=debt,parent_slug=parent,metadata=dict(authority=authority,receiver_scope=debt)))
W='theory359-work2-adjudication.md';M='theory359-metric-moment.md';P='theory359-period-adjudication.md';F='theory359-field-measure-adjudication.md';D='theory359-descent-adjudication.md';S='theory359-source-adjudication.md';T='theory359-policy-lane.md'
comp('coupled-star','Sharp independent positive-star integral correction',W,'All84 arbitrary coupled phases/orientations and original coefficient/attachment constraints','sharp-flow')
comp('chosen-higher','Actual F14 relation-module and retained higher comparison',W,'General nonabelian groups and arbitrary higher maps; originalC4 stays absent','work2-poly-group')
comp('source-filtration','Integral H-series and augmentation torsion guard',S,'Actual weightedA/Hseries and all source membership maps, not just Koszul','remaining-facets','root-adjudicated elementary torsion counterexample plus source-scoped obligation')
comp('full-log-metric','Actual SNC full Gram, inverse and closed energy domain',M,'Global physical-to-addressed cells/attachment/domain adapter','log-metric-bound')
comp('original-gamma-trace','Actual metric original Gamma sharp Hilbert trace',M,'Normalized diffuse state distinct from Hilbert trace; complete entropy and Linfinity analyticity','ricci-inputs')
comp('original-mellin-strip','Original clock exact negative-moment convergence strip',M,'Positive original-clock FoxH/Gamma-quotient evaluation','thorin-quadrature')
comp('local-moment','Actual exact radius Lagrangian and moment action graph',M,'Global Floer/cyclic/supports/response adapter and changed symplectic-form guard','guarded-geometric')
comp('local-poisson-cover','Local commuting momentum cutoff cover',S,'Closed ambient support receiver, higher continuation and Novikov data','guarded-geometric')
comp('elliptic-tubes','Actual elliptic boundary tube primitive rank40 producers',P,'Remaining16generic+24surface distinct producers with six overlaps','boundary-periods')
comp('period-matrix','Actual44x120 regular-form period matrix and primitive44 lattice',P,'All84 forms and integral weight/deck extensions','singular-comparison')
comp('boundary-cm','Actual characteristic-zero elliptic CM with tube cancellation guard',P,'Rational surface maps, divisor kernels and marked KS tensor normalization','gale-fourfold')
comp('primitive-source-correction','Primitive closure corrects raw norm quotient shortcut',P,'Source-dependent shortcuts must retain full invariant intersection and integral marking','boundary-periods')
comp('hermitian-fourfold','All891 actual geometric planes and rank23 discriminant4 lattice',F,'Possible numerical index2 needs actual cycles; no characteristic0 cast','hermitian-saturation')
comp('gram-thickness','Native integral Gram finite thickness kernels',F,'Actual prism/Nygaard/sheaf/solid receiver absent','remaining-facets')
comp('galois-descent','Actual coefficient-Galois norm and F2 fixed-cycle realization',D,'Full numerical saturation, Chow descent, mark-free cycle selection; supplied proper bases differ','semistable-choices')
comp('milnor-product','Actual nonzero inseparable degree2 Milnor symbol',F,'Source algebraicallyclosed reconstruction and native object observer/descent','remaining-facets')
comp('direct-cube-prior','Actual direct upper-graph metric and dyadic prior',F,'Conditioned Gaussian/Borel kernels and large-dimensional source localization','remaining-facets')
comp('thorin-observer-fibre','Finite Thorin observer does not identify law',F,'Actual original-law cellmass/observer refinement and tail budgets','thorin-quadrature')
comp('derived-wall','Derived torsion wall retains kernel cohomology',F,'Actual semilinear prism and sheaf/global truncation maps','remaining-facets')
comp('recorder-domain-clock','Recorder arbitrary-domain and nonuniform semantic-clock guards',S,'Fulltail globalrouting/universalprocessor/originalforcing observer','forced-recorder','root-adjudicated bounded cost control and selected source-domain guard')
comp('source-observatory','All63 source receiver comparisons and restored origins',S,'Full original scope remains and every accepted parent facet conserved','search-frontier','root manual guard/source-context adjudication; no full source theorem import')
comp('search-visibility','Receiver-aware family retrieval and exact registered source context',T,'Wholecorpus firstorigin/semanticconstruction evaluation; no native input inference','search-frontier','reviewed deterministic software visibility with bounded evaluation')
comp('trajectory','Canonical typed family-aware symbolic trajectory lane',T,'Independent data/holdouts/training gate; no model or automatic promotion','trajectory','bounded equal-budget symbolic evaluation; no learned advantage')
core=list(components)
for r in read('theory359-commitment-adjudication.json')['rows']:
 components.append({'slug':'question-'+r['commitment_id'],'title':r['question'],'proof':'theory359-commitment-adjudication.json','debt':r['remaining_full_question'],'parent_slug':'search-frontier','relation_kind':'root-reviewed-original-question-and-source-guard','metadata':{'authority':r['authority'],'full_original_question':r['question'],'original_completion_test':r['completion_test'],'commitment_id':r['commitment_id'],'original_registered_next_action':r['original_registered_next_action'],'source_ids':r['source_ids'],'accepted_cross_facets':r['accepted_cross_facets'],'native_realization_of_full_question':False}})
links=[]
def link(a,b,m,k='proved-scoped-mechanism-comparison-not-receiver-identification'):links.append(dict(source=a,target=b,meaning=m,authority_kind=k))
link('elliptic-tubes','period-matrix','Actual new tube columns and old primitive tori share the verified native integral marking')
link('period-matrix','boundary-cm','Actual compact CM elliptic form periods retain tube cancellation/branch; no KS target cast')
link('full-log-metric','original-gamma-trace','Actual common compact carrier, fixedvolume form/norm comparison yields sharp originalclock trace threshold')
link('original-gamma-trace','original-mellin-strip','Same exact logarithmic clock controls spectral decay and negative-moment convergence; distinct functionals')
link('full-log-metric','local-moment','Same local carrier but intrinsic chosen symplectic form differs from fullambient metric','explicit-changed-structure-receiver-guard')
link('local-moment','local-poisson-cover','Actual momentum coordinates allow commuting cutoff functions; globalclosedambient remains')
link('chosen-higher','source-filtration','Actual Koszul filtration does not instantiate general Hseries/weightedA','retained-source-receiver-mismatch')
link('hermitian-fourfold','gram-thickness','Actual integral plane Gram supplies native thickness-sensitive coefficient test')
link('hermitian-fourfold','galois-descent','Actual coefficientconjugation extends fullplane lattice to retained integral norm/descent data')
link('galois-descent','primitive-source-correction','Both actual lattices obstruct denominator eigensplitting; no carrier identification')
link('milnor-product','galois-descent','Purelyinseparable graded scalars differ from finiteetale coefficienttrace','explicit-field-variance-receiver-guard')
link('direct-cube-prior','thorin-observer-fibre','Geometric prior and tilted law observations are distinct; exact masks do not identify full law','explicit-law-conditioning-receiver-guard')
link('recorder-domain-clock','original-gamma-trace','Semantic time and original physical heat time require an actual clock map','explicit-clock-domain-receiver-guard')
for r in read('theory359-commitment-adjudication.json')['rows']:
 link('source-observatory','question-'+r['commitment_id'],'Retained original question, original action, selected source identities and explicit receiver-local disposition','root-reviewed-source-question-context')
coords=[]
def coord(slug,kind,carrier,vals,labels,proof,coeff='Z'):
 coords.append(dict(slug=slug,kind=kind,carrier=carrier,coefficient=coeff,values=vals,axes=[dict(labels=labels)],proof=proof,scope='exact declared actualreceiver or bounded evaluation; full guards retained'))
coord('period-producer-ranks','Actual primitive cycle and period ranks','actualSNCboundary', [90,40,30,44,44,120,40],['newtubes','newprimitiverank','oldtori','combinedprimitiverank','formrows','cyclecolumns','remainingdistinctproducers'],P)
coord('compact-elliptic','Compact primitive integral elliptic marking','actualFermatE',[2,8,3],['H1rank','puncturerank','augmentationindex'],P)
coord('star-optimum','Exact sharp coupled positive-star optimum','actualWork2',[ '137/420','137/3360',85],['sumphase','optimum','periodconstraints'],W,'Q')
coord('higher-ranks','Actual retained source relation and sphere modules','chosenWork2',[14,4,13,16,4,81,80,0],['sourcefree','target','relationmodule','resolutiongenerators','highergenerators','nativepi3','retainedquotient','originalC4added'],W)
coord('filtered-koszul','Integral finite filtered Koszul dimensions','EN4',[70,140,90,20,1],['C0','C1','C2','C3','C4completion'],W)
coord('hermitian-lattice','Actual complete geometric plane lattice invariants','HermitianF4',[891,23,4,2],['planes','rank','discriminant','possibleindexupper'],F)
coord('gram-thickness','Actual finite Gram thickness kernel','Gmod8',[3,4,0],['thickness','kernelcardinality','reductionimagecardinalityminuszero'],F)
coord('galois-lattice','Actual fullplane fixture Galois invariants','HermitianF4/F2',[12,11,2048,2,1],['fixedrank','antirank','glueindex','normquotientorder','differencequotientorder'],D)
coord('galois-cycles','Actual invariant cycle generator counts','HermitianbaseF2',[15,6,438,12,24],['F2planes','theirrank','orbitcycles','fixedrank','smallgeneratorcount'],D)
coord('milnor-scalars','Actual nonzero degree2 residue correction','F2st/mod5',[2,4,4,3,2,1],['degree1scalar','degree2scalar','correctinverse','wronginverse','wrongresult','iteratedresidue'],F)
coord('cube-cell','Actual directchart chosen dyadic mass','directcubeJ3',['1/4','-1/4',6,2,'1/64'],['x0','x1','cell0','cell1','mass'],F,'Q')
coord('local-morse','Actual smallgraph integral Morse ranks','localT3',[1,3,3,1],['degree0','degree1','degree2','degree3'],M)
coord('observer-gap','Actual finite tilted-observer ambiguity','atomicThorin',['1','1/2','2/105'],['mass','derivativeat1','gapat2'],F,'Q')
coord('source-coverage','Bounded fresh source observatory counts','opening63',[63,126,39,0],['fullquestions','sourcequeries','primaryfiles','sourcequerynativecalls'],S)
# Explicit literal executor schemas plus nonexecutable written proof routes for core mathematics.
portproof={'star':W,'higher':W,'full_metric':M,'local_moment':M,'gamma_trace':M,'elliptic':P,'hermitian':F,'milnor':F,'cube_prior':F,'galois_norm':D}
# Parse declarations without importing or activating the unfinished service.
import ast
module=ast.parse((R/'apoly/theory359_interfaces.py').read_text());tuples=next(x.value.elts for x in module.body if isinstance(x,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='SPECS' for t in x.targets))
schemas=[]
for t in tuples:
 name,ins,out=[ast.literal_eval(x)for x in t.elts[:3]];fn=t.elts[3].id
 schemas.append(dict(name=name,inputs=[ins],output=out,guards=['explicit supplied literal receiver only','strictzero promotions','computed basis/domain/branch/field invariants; fixture premises separate'],proof=portproof[fn],executor='theory359_services.'+fn))
for c in core:
 schemas.append(dict(name='Written-'+c['slug'],inputs=[],output='Theory359Written-'+c['slug'],guards=['written/sourcepremised/finite authority separated',c['debt']],proof=c['proof'],executor=None))
works=[dict(title=c['title'],proof=c['proof'])for c in core]+[dict(title='Theory359 fullscope integration and conserved successor',proof='theory359-main-integration.md')]
write('theory359-publication-spec.json',dict(title='Actual elliptic periods, common-carrier metric/Gamma and integral descent with complete frontier',main_review=pin('theory359-main-integration.md'),active_search=dict(backend='theory359_live_search_current',entrypoint='apoly/theory359_search.py'),first_work=41651,guards=['automatic_promotions=0','source and actualreceiver authority distinct','retained coefficients/orientation/branch/variance/trace/domain/field/markings','no standing target identification','full parent obligations preserved'],components=components,links=links,coherences=[],coordinates=coords,schemas=schemas,works=works,automatic_promotions=0))
print('prepared',len(components),'components',len(coords),'coordinates',len(schemas),'schemas',len(works),'workaddresses')
