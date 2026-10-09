"""Root reviewed typed publication specification; no automatic promotion."""
import json,hashlib,ast
from pathlib import Path
R=Path(__file__).resolve().parents[2]
def read(p):return json.loads((R/p).read_text())
def pin(p):return dict(path=p,sha256=hashlib.sha256((R/p).read_bytes()).hexdigest())
a=read('theory361-commitment-adjudication.json');components=[];links=[];coords=[]
for f in a['new_parent_attached_facets']:
 slug=f['facet_id'].removeprefix('t361-');proof=f['proof']['path'];components.append(dict(slug=slug,title=f['result'],proof=proof,debt=f['remaining_obligation'],parent_slug='question-'+f['parents'][0],metadata=dict(authority=f['authority'],status=f['status'],receiver_scope=f['guards'],affected_full_parents=f['parents'],source_ids=f.get('source_ids',[]),remaining_parent_obligation=f['remaining_obligation'],native_realization_of_full_question=False)))
for slug,proof,title,debt in [('source-observatory','theory361-source-adjudication.md','All63 fresh physical source/receiver comparisons and repaired active guards','Full source proofs and every unsupplied receiver map remain guarded'),('trajectory','theory361-policy-lane.md','Family-aware deterministic execution and trajectory readiness boundaries','Independent labels/holdouts/learned readiness remain absent')]:components.append(dict(slug=slug,title=title,proof=proof,debt=debt,parent_slug=slug,metadata=dict(authority='bounded source/software lane authority; no learned proof')))
core=list(components)
for r in a['rows']:
 slug='question-'+r['commitment_id'];components.append(dict(slug=slug,title=r['question'],proof='theory361-commitment-adjudication.json',debt=r['remaining_full_question'],parent_slug=slug,relation_kind='root-reviewed-full-question-source-and-current-local-debt',metadata=dict(authority=r['authority'],receiver_scope=r['question'],commitment_id=r['commitment_id'],full_original_question=r['question'],original_completion_test=r['completion_test'],original_registered_next_action=r['original_registered_next_action'],source_ids=r['source_ids'],retained_guards=r['retained_guards'],retained_facets=r['retained_facets'],native_realization_of_full_question=False)))
for f in a['new_parent_attached_facets']:
 for p in f['parents']:links.append(dict(source=f['facet_id'].removeprefix('t361-'),target='question-'+p,meaning='Scoped discovery or guarded prospective remains attached to full original question with all residuals; no fullparent closure.',authority_kind='root-reviewed-parent-facet-with-explicit-authority'))
def link(x,y,m):links.append(dict(source=x,target=y,meaning=m,authority_kind='root-reviewed-cross-line-relation-with-actual-receiver-guards'))
link('full-rootcurve-product-family-obstruction','producer-compact-boundary-defect-extension','Full mapped H3 family obstruction separates into compact and boundary defects through a nonsplit integral extension.')
link('integral-compactification-primitive-image','elliptic-cone-compact-cycle-correspondence','Primitive compact jstar image makes an actual elliptic ruled-surface correspondence a concrete successor, but no native cycle marking is supplied yet.')
link('integral-compactification-primitive-image','cm-elliptic-cube-map-resolution','Actual characteristic-zero target matches the elliptic cube rational formula; base locus, degree9 and field guards prevent primitive or Q-descent casts.')
link('full2540-retained-complement-fibre','noncritical-auxiliary-polynomial-graph-compiler','Both retain genuine choice/chart certificates; integral deck equivariance and analytic inverse noncriticality are separate, explicit obligations.')
link('actual-deck-crossed-carrier-seams','source-poisson-channel-primitivity','Actual81-dimensional deck fixed algebra rejects the scalar-primitivity premise of the faithful source theorem.')
link('actual-deck-crossed-carrier-seams','original-clock-actual-law-cell','Same original exponent has real probability-cell certificates and strict joint-generator nonadditivity; no clock substitution.')
link('heis-original-hseries-pbw','heis-native-filtered-comparisons','Actual central phi2 survives integrally but dies in the ordinary Nygaard point comparison; product graded directions and group graded directions stay distinct.')
link('chordless-ordered-central','coupled-central-polynomial-stokes','Actual ordered Heisenberg quotient retains a central defect visible to normalized bar Stokes, not ordinary graph cohomology.')
link('algebraic-eml-actual-operations','noncritical-auxiliary-polynomial-graph-compiler','Nonsingular auxiliary graphs supply operation-stable algebraicity with denominator and Schur-Jacobian guards; pilot is not a general parser.')
def coord(slug,carrier,values,labels,proof,coeff='Z'):
 coords.append(dict(slug=slug,kind='Exact scoped '+slug,carrier=carrier,coefficient=coeff,values=values,axes=[dict(labels=labels)],proof=proof,scope='Exact declared receiver only; authority, foundation and native-realization guards remain in rootadjudication.'))
P='theory361-period-adjudication.md';W='theory361-work2-adjudication.md';S='theory361-source-adjudication.md'
coord('full-graph-family','actualYcube-placement',[1000,120,120000,43831,84,729,56],['tensorbasis','placements','maps','distinctcolumns','spanrank','index','identitychartrank'],P)
coord('retained-complement','nativeH3Z84',[2540,27,9,9,27,3**9,3**34,3**73],['integerparameters','P3den','P4den','P5den','P6den','W4pureindex','W5pureindex','W6pureindex'],P)
coord('compact-boundary','actualFermatpair',[10,75,6,74,243,3,9],['compactH3','boundaryH2','boundaryH3','jpushkernel','compactdefectindex','boundarydefectindex','nonsplitexponent'],P)
coord('work2-unbalanced','actual32448685',[2,12,37,12,'1/70','1/80'],['uniformparameters','mixedparameters','goodatoms','otheratoms','hostile','falsebound'],W,'Q')
coord('heis-higher','actualintegralHeis',[2,4,0,2,2,1],['gr1rank','gr2ringrank','phi2kernel','nilH1','nilH2','nilH3'],W)
coord('exterior','integralE3degree2',[13,5,2,14],['kernelrank','cokerfreerank','torsionorder','mod2kernel'],W)
coord('crossed-domain','actualthreebranchK',[81,243,81,243,3,6561,531441],['matrixdimension','geometrickernel','jointkernel','constantmatrixH1','diagonalH1','unitidentities','productchecks'],'campaign-code/theory361/root-crossed-carrier-proof.md')
coord('clock-cell','actualS1',['64996560523/500000000000','479142532573/500000000000','1/20','19/20',64,512],['problower','probupper','Yleft','Yright','highestmoment','quadraturebudget'],'campaign-code/theory361/root-clock-cells-proof.md','Q')
coord('source-coverage','all63questions',[63,126,58,5,86,13,32,140,0],['questions','queries','freshspans','newidentities','identityunion','controlfamilies','facets','attachments','promotions'],S)
p=R/'campaign-code/theory361/search-prep/templates/apoly/theory361_interfaces.py';module=ast.parse(p.read_text());tuples=next(x.value.elts for x in module.body if isinstance(x,ast.Assign) and any(isinstance(t,ast.Name)and t.id=='SPECS'for t in x.targets));schemas=[]
proofs=dict(graph=P,complement=P,changed_work2=W,heisenberg=W,crossed='campaign-code/theory361/root-crossed-carrier-proof.md',clock_cells='campaign-code/theory361/root-clock-cells-proof.md',algebraic_eml=S,schwartz_stein=S)
for t in tuples:
 name,ins,out=[ast.literal_eval(x)for x in t.elts[:3]];fn=t.elts[3].id;schemas.append(dict(name=name,inputs=[ins],output=out,guards=['literal actual supplied receiver only','strict sourcecard rejection, automatic_promotions=0','domain/field/coefficient/orientation/branch/variance/state and native-realization guards retained'],proof=proofs[fn],executor='theory361_services.'+fn))
for c in core:schemas.append(dict(name='Written-'+c['slug'],inputs=[],output='Theory361Written-'+c['slug'],guards=['written/source-premised/prospective authority distinct',c['debt']],proof=c['proof'],executor=None))
works=[dict(title=c['title'],proof=c['proof'])for c in core]+[dict(title='Theory361 complete-frontier integration',proof='theory361-main-integration.md')]
spec=dict(title='Complete root-product obstruction, primitive compactification and actual central/algebra-state-domain maps',main_review=pin('theory361-main-integration.md'),active_search=dict(backend='theory361_live_search_current',entrypoint='apoly/theory361_search.py'),first_work=41698,guards=['automatic_promotions=0','originalfullparents/facets/actions/sources/guards/dependencies/watches conserved','candidate/source/exact/written/independent/Lean authority distinct','coefficient/domain/branch/orientation/grading/variance/trace/marking retained','literal inputs required; no implicit standingtarget cast'],components=components,links=links,coherences=[],coordinates=coords,schemas=schemas,works=works,automatic_promotions=0)
p=R/'theory361-publication-spec.json';assert not p.exists();p.write_text(json.dumps(spec,sort_keys=True,indent=2)+'\n');print('Root spec:',len(core),'core',len(components),'components',len(links),'links',len(coords),'coordinates',len(schemas),'schemas',len(works),'works')
