"""Root-reviewed specification; serializer has no promotion authority."""
import json,hashlib,ast
from pathlib import Path
R=Path(__file__).resolve().parents[2]
def read(p):return json.loads((R/p).read_text())
def pin(p):return dict(path=p,sha256=hashlib.sha256((R/p).read_bytes()).hexdigest())
a=read('theory360-commitment-adjudication-v2.json');components=[];links=[];coords=[]
P='theory360-period-adjudication.md';W='theory360-work2-adjudication.md';M='theory360-mellin-support.md';S='theory360-source-adjudication.md';E='theory360-eml-law.md';T='theory360-policy-lane.md'
for f in a['new_parent_attached_facets']:
 slug=f['facet_id'].removeprefix('t360-');proof=P if slug in ['full84-actual-periods','integral-deck-weight-nonsplitting']else W if slug in ['balanced-two-star-sharp-cone','nonabelian-original-hseries','actual-work2-d8-cover','nonmonic-integral-exterior']else M if slug in ['original-clock-two-sided-mellin','complex-entangled-support-wall']else E if slug=='eml-retained-exp-log-macro'else S
 components.append(dict(slug=slug,title=f['result'],proof=proof,debt=f.get('remaining_obligation','Full original affectedparent scope and all unsupplied maps in rootadjudication remain'),parent_slug='source-observatory'if slug.startswith('source-')else 'period-matrix'if proof==P else 'chosen-higher'if proof==W else 'original-gamma-trace'if proof==M else 'source-observatory',metadata=dict(authority=f['authority'],receiver_scope=f.get('receiver_scope','exact local reconstruction or source-scoped premise declared in '+proof),affected_full_parents=f['parents'],source_ids=f.get('source_ids',[]),remaining_parent_obligation=f.get('remaining_obligation','full originalquestion/rootnextaction'),native_realization_of_full_question=False)))
for slug,proof,title,debt in [('source-observatory',S,'All63 fresh source comparisons with preserved original identities','Full theorem/receiver adapter not inferred'),('trajectory',T,'Canonical family-aware typed trajectory and exact search boundaries','Independent labeleddata/firstorigin/learnedholdout/training readiness')]:
 components.append(dict(slug=slug,title=title,proof=proof,debt=debt,parent_slug='source-observatory'if slug=='source-observatory'else 'trajectory',metadata=dict(authority='root-adjudicated bounded source/software authority; no automatic proof',receiver_scope='complete63 originalquestions with source/guard context'if slug=='source-observatory'else 'ten literalactions grouped in fivefamilyupperbound; no fittedmodel',remaining_parent_obligation=debt)))
core=list(components)
for r in a['rows']:
 slug='question-'+r['commitment_id'];components.append(dict(slug=slug,title=r['question'],proof='theory360-commitment-adjudication-v2.json',debt=r['remaining_full_question'],parent_slug='question-'+r['commitment_id'],relation_kind='root-reviewed-fullquestion-source-and-currentlocaldebt',metadata=dict(authority=r['authority'],receiver_scope=r['question'],remaining_parent_obligation=r['remaining_full_question'],full_original_question=r['question'],original_completion_test=r['completion_test'],commitment_id=r['commitment_id'],original_registered_next_action=r['original_registered_next_action'],source_ids=r['source_ids'],accepted_cross_facets=r['accepted_cross_facets'],native_realization_of_full_question=False)))
for f in a['new_parent_attached_facets']:
 for parent in f['parents']:links.append(dict(source=f['facet_id'].removeprefix('t360-'),target='question-'+parent,meaning='Scoped local discovery integrates its parentfacet; originalfullquestion remains pending with guards/nextaction',authority_kind='root-reviewed-parent-facet-integration-not-fullquestion-discharge'))
def link(x,y,m):links.append(dict(source=x,target=y,meaning=m,authority_kind='receiver-local-cross-mechanism-with-explicit-guard'))
link('full84-actual-periods','integral-deck-weight-nonsplitting','Same actualnative marking supports fullrationalperiods and separately measured integraldeck/weight obstruction; producer729 distinctfromsector3^73')
link('nonabelian-original-hseries','actual-work2-d8-cover','ActualD8 multiplication is common while group-ringfiltration and basedcover modules remain different typedreceivers')
link('original-clock-two-sided-mellin','complex-entangled-support-wall','Same actualoriginalclock; infinitefirstmoment and finitegeneratorjumps expose different entropy-domain obligations')
link('source-original-clock-continuous-levy-cbf-and-cyclic-rigidity','original-clock-two-sided-mellin','Independently checked positiveoriginalclock realizes actuallaw; no stable/Gammaquotient replacement')
link('source-both-filtered-projectors-hodge-certificate','integral-deck-weight-nonsplitting','Splitting requires retainedintegral/filteredmaps; rational projectors alone fail differentexplicitguards, no field/carrieridentification')
link('source-eml-exp-plus-log-rational-activation-branch','eml-retained-exp-log-macro','Actualsource-triggered rationalmacro is independently reconstructed with constants/branches and implicitinverse')
link('source-ricci-repeated-eigenspace-basis-versus-fixed-state','complex-entangled-support-wall','Exact spectralinvariance correction retains additionalnoncommutingstate/detector guards; no normalizedtrace cast')
def coord(slug,kind,carrier,values,labels,proof,coeff='Z'):
 coords.append(dict(slug=slug,kind=kind,carrier=carrier,coefficient=coeff,values=values,axes=[dict(labels=labels)],proof=proof,scope='exact declaredreceiver/evaluation; all authority/realization guards in rootproof'))
coord('full-period-ranks','Actual cycle/form rank and integralproducer index','openFermat',[84,160,76,80,4,729],['rank','cyclecolumns','relations','residueforms','logforms','index'],P)
coord('weight-sector','Actual saturated weightstep ranks and puresum index','nativecohomology',[10,40,60,84,3**73],['W3','W4','W5','W6','puresectorindex'],P)
coord('deck-intertwining','Actual integral deck and periodcharacter checks','nativeZ84',[4,336,53760],['generators','translatedcolumns','intertwiningentries'],P)
coord('two-star','Actual balancedcoupled cone and optimum','nativeWork2',[13,14,48,'1/5','1/35',85],['phaseparameters','cutfaces','witnesses','total','optimum','periodconstraints'],W,'Q')
coord('d8-filtration','Actual original group-filtration membership ranks','ZD8',[8,2,1,2,4,5],['grouporder','H2order','H3order','gr1C2rank','gr2C2rank','gr3to8C2rank'],W)
coord('d8-cover','Actual based Work2 finite cover invariants','F14D8',[328,432,105,15],['vertices','edges','freekernel','separatepi2'],W)
coord('mellin-tail','Exact originalclock contour prefactor','clocku4c1T64',['4','1','64','25/384','1/2'],['time','contour','cutoff','tailprefactor','positivemomentendpoint'],M,'Q')
coord('complex-support','Actual complex rankdeficient support invariants','M162C',[2,162,1,81,81,80],['ancilla','dimension','rankrho','ranksigma','ambientzeros','newpositivesupportdirections'],M)
coord('crystalline','Actual crystallinepoint thickness derived reduction','Z2',['2','3','8','8'],['r','s','modulusm','Hminus1H0orderatmod8'],S,'Z')
coord('source-coverage','Fresh actual source/query counts','opening63',[63,126,49,59,81,62,17,137,0],['questions','queries','freshfiles','freshspans','sourceidentities','allphysicalpaths','facets','parentattachments','nativecalls'],S)
module=ast.parse((R/'apoly/theory360_interfaces.py').read_text());tuples=next(x.value.elts for x in module.body if isinstance(x,ast.Assign)and any(isinstance(t,ast.Name)and t.id=='SPECS'for t in x.targets));schemas=[]
proofs=dict(two_star=W,d8_filtration=W,d8_cover=W,triple_period=P,mellin=M,complex_support=M)
for t in tuples:
 name,ins,out=[ast.literal_eval(x)for x in t.elts[:3]];fn=t.elts[3].id
 schemas.append(dict(name=name,inputs=[ins],output=out,guards=['literalactual suppliedreceiver only','strict0promotions/sourcecardrefusal','exactreceiver coefficient/domain/branch/support/marking guards; written realization separate'],proof=proofs[fn],executor='theory360_services.'+fn))
for c in core:schemas.append(dict(name='Written-'+c['slug'],inputs=[],output='Theory360Written-'+c['slug'],guards=['written/sourcepremised/exactcomputational authority distinct',c['debt']],proof=c['proof'],executor=None))
works=[dict(title=c['title'],proof=c['proof'])for c in core]+[dict(title='Theory360 complete-frontier integration',proof='theory360-main-integration.md')]
spec=dict(title='Complete rational Fermat periods, integraldeck obstruction and actual nonabelian/support-domain intermediates',main_review=pin('theory360-main-integration.md'),active_search=dict(backend='theory360_live_search_current',entrypoint='apoly/theory360_search.py'),first_work=41678,guards=['automatic_promotions=0','originalfullparents/facets/actions/sources/guards/dependencies/watches conserved','source/exact/written/Lean authority distinct','coefficient/domain/branch/orientation/grading/variance/trace/marking retained','literalinputs required; no standingtarget cast'],components=components,links=links,coherences=[],coordinates=coords,schemas=schemas,works=works,automatic_promotions=0)
p=R/'theory360-publication-spec.json';assert not p.exists();p.write_text(json.dumps(spec,sort_keys=True,indent=2)+'\n');print('Rootspec',len(core),'core',len(components),'components',len(links),'links',len(coords),'coords',len(schemas),'schemas',len(works),'works')
