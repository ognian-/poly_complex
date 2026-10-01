"""Root-reviewed Theory343 publication specification and source audits.

Serializes stated mathematics; the serializer does not adjudicate or promote.
"""
from copy import deepcopy
from hashlib import sha256
import json
import theory343_uniform as uniform
import theory343_pole as pole
import theory343_cross as cross
from theory257_adjudication import ROOT, file_sha, install, json_data

TAG='theory343'
TITLE='Integral four-dimensional coherence, native section transport and joint Schur-Fox wall'

def pin(p): return {'path':p,'sha256':file_sha(ROOT/p)}
def read(p): return json.loads((ROOT/p).read_text())
def axes(name,labels): return {'name':name,'labels':labels}
def coordinate(slug,kind,carrier,coefficient,values,labels,proof,scope):
    return dict(slug=slug,kind=kind,carrier=carrier,coefficient=coefficient,
        values=values,axes=labels,proof=proof,scope=scope)

def build():
    specs=[
        dict(slug='overlap',parent_slug='overlap',title='Native integral 4D pentagon attachment and lossless indexed proof forest',
            proof=TAG+'-overlap.md',module=TAG+'_overlap',executor='four-dimensional-cover-comparison',
            input_sort='NativeFourDimensionalCoverInput',output_sort='NativeFourDimensionalCoverComparison',
            modes=['graded-transfer','quaternary-comparison','fold-fibres'],coefficient='Z',
            missing_producer='ActualFourDimensionalSignedFullLiftCarrierAndChosenComparisons',
            debt='Arbitrary-dimension hierarchy, general covers, global map-fibre equality and a projective Chow/period receiver remain; local product contraction is not global acyclicity.'),
        dict(slug='uniform',parent_slug='uniform',title='Actual finite module and pointed square-zero transport with all-sections obstruction',
            proof=TAG+'-uniform.md',module=TAG+'_uniform',executor='principal-part-module-transport',
            input_sort=uniform.INPUT_SORT,output_sort=uniform.OUTPUT_SORT,modes=list(uniform.MODES),
            coefficient='R_B=F_ell[x]/(x^B)',missing_producer='ActualCoefficientCompatibleCommutingModuleIsomorphismSquare',
            debt='Nonisomorphic arrows, compatible infinite/continuous/solid realization and more restricted equivariant selectors remain; reduction is nonflat and historical record binding is not supplied.'),
        dict(slug='pole',parent_slug='pole',title='Uniform joint Schur wall, fractional diagonal exponents and Fox-Mellin scaling kernel',
            proof=TAG+'-pole.md',module=TAG+'_pole',executor='joint-Schur-Mellin-wall',
            input_sort=pole.INPUT_SORT,output_sort=pole.OUTPUT_SORT,modes=list(pole.MODES),
            coefficient='C',missing_producer='ActualFixedAbelDomainHeatRemaindersAndInvertibleJointForceFamily',
            debt='Effective cutoff constants, actual full Mellin transform, nonisometric metric deformation and any trace/FK or cycle-class receiver remain; the leading Fox kernel is not an exact full spectral fit.'),
        dict(slug='cross',parent_slug='theory',title='Source-prompted congruence chain embedding and coefficient/spectral separators',
            proof=TAG+'-cross.md',module=TAG+'_cross',executor='cross-lineage-exact-probe',
            input_sort=cross.INPUT_SORT,output_sort=cross.OUTPUT_SORT,modes=list(cross.MODES),
            coefficient='Z;Q;F3 separately typed',missing_producer='ActualFiniteTranslationGraphOrGuardedProjectorOrPositiveAtomPacket',
            debt='Finite graph embedding is not a homology equivalence,affine-flag or global lattice receiver;source-prompted finite separators do not identify actual Abel/tracial spectra.'),
        dict(slug='exploration',parent_slug='theory',title='Frozen diverse cross-lineage exploration with root-adjudicated partial contacts',
            proof=TAG+'-exploration-adjudication.md',
            debt='Source-supported contact and a guarded construction plan are not a native map; preserve exact missing producer sorts, role-ranking failures and bounded abstention. No automatic rule promotion.')]
    coords=[
        coordinate('four-dimensional-face-vector','NativeSignedSimplicialFaceVector',
            'actual periodic Freudenthal base(3,3,3,3) and source(6,6,6,6)','Z',
            [[81,1215,4050,4860,1944],[1296,19440,64800,77760,31104]],
            [axes('carrier',['base','source']),axes('chain degree',['q0','q1','q2','q3','q4'])],
            TAG+'-overlap.md','Actual constructed cell counts; not Betti ranks or trace dimensions'),
        coordinate('indexed-carrier-cost','NativeIndexedOccurrenceCarrierCost',
            'four ordered independent-axis doublings of actual 4D tori','Z',[376650,194400,31],
            [axes('count',['all occurrence cells','final cells','checked simplex closure columns'])],
            TAG+'-overlap.md','Full carrier reconstructed,31 addressed Hom columns checked; not global Hom exhaustion'),
        coordinate('pentagon-native-support','NativePentagonAttachmentSupport',
            'default base top119 and retained full signed lift','Z',[1,10,5,5],
            [axes('count',['S tensor terms','Pi tensor terms','retained AST routes','distinct slice values'])],
            TAG+'-overlap.md','Slice distinction proves different full maps; slice equality never identifies full maps'),
        coordinate('nonclosed-quaternary-response','NativeNonclosedCochainResponse',
            'default degree(3,4) indexed delta cochains at top119','Z',[-1,-1,0,0],
            [axes('response',['Pi','S(delta a,b)','S(a,delta b)','delta S(a,b)'])],
            TAG+'-overlap.md','Exact required input differential; no closed-input shortcut'),
        coordinate('module-section-shift','NativeModuleSectionTranslation',
            'D=[1,0],F3[x]/x^2,h(1)=(0,x)','F3',[9,0,1],
            [axes('observer',['image sections','fixed sections under T_H','nonzero kernel direction'])],
            TAG+'-uniform.md','Image-section torsor only; off-image ambient extensions not counted'),
        coordinate('nonflat-truncation','NativeTruncationSectionSeparator',
            'D=[x],F3[x]/x^2 reduced to F3','F3',[[1,0],[0,1]],
            [axes('ring',['R2','R1']),axes('observer',['image F3 dimension','module section exists'])],
            TAG+'-uniform.md','Reduction is not an isomorphism or a kernel/image base-change theorem'),
        coordinate('joint-diagonal-exponents','NativeJointSchurDiagonalExponent',
            'same operator,B_epsilon=epsilon B+Q,Q_epsilon=B,epsilon=c*t^r','Q',
            ['3','7/2','4','4'],[axes('r',['0','1/4','1/2','1'])],TAG+'-pole.md',
            'Changing-force diagonal-family integral thresholds, not one fixed spectral measure'),
        coordinate('fixed-limit-separator','NativeSchurNonuniformLimitRatio',
            'diagnostic b0=2,q0=3,epsilon^2=t','Q',['2/5'],
            [axes('ratio',['uniform leading model / fixed-epsilon approximation'])],TAG+'-pole.md',
            'Exact rational model; b0,q0 are not extracted Abel cutoff coefficients'),
        coordinate('congruence-embedding','NativeCongruenceGraphEmbeddingProfile',
            'historical (Z3)^4 translation graph into actual Freudenthal4D base','Z',[81,324,1215,108,26244],
            [axes('observer',['vertices','embedded direction edges','all target edges','unsigned bad seam edges','signed deck edge squares'])],
            TAG+'-cross.md','Injective chain map through degree1 only;not homology equivalence or building globalization'),
        coordinate('positive-moment-separator','FinitePositiveMomentCollision',
            'two explicitly supplied positive atomic control packets','Q',[['1/6','5/6','7/3'],['1/6','5/6','5/3']],
            [axes('packet',['A','B']),axes('observer',['zero mass','positive mass','first moment'])],
            TAG+'-cross.md','Finite control atoms,not actual Abel or PSL2Z spectral realization')]
    schemas=[]
    for c in specs:
        if 'module' in c:
            schemas.append(dict(name=c['executor'],inputs=[c['input_sort']],output=c['output_sort'],
                proof=c['proof'],executor=c['executor'],guards=['explicit supplied literal; every receiver guard remains',c['debt']]))
    written=[
        ('native-quaternary-minimum-bracket',['ActualSignedFourDimensionalCoverTower','ChosenCanonicalAWComparisons'],'IntegralPentagonAttachment',TAG+'-overlap.md','All four blocks,actual outer actions and input faces; carrier support and full lift signs retained'),
        ('proof-forest-pentagon',['IndexedStageOccurrenceForest','NativeRotationEdgeMaps','IntegralPentagonAttachment'],'RetainedHigherProofFibres',TAG+'-overlap.md','Slice equality is not global map equality; every AST and gauge retained'),
        ('indexed-cochain-reconstruction',['NativeIndexedCellRecipe','FullOrderedIntegralCoefficientRecipe'],'ExactNativeCochain',TAG+'-overlap.md','No digest-only admission; list/byte limits unchanged; explicit complete recipe'),
        ('module-square-transport',['ActualRBCommutingIsomorphismSquare','ChosenImageSection'],'TransportedImageSection',TAG+'-uniform.md','Explicit two-sided inverses and coefficient-linear square; image not ambient target'),
        ('kernel-translation-obstruction',['SplitRBPresentation','NonzeroImageToKernelDirection'],'NoAutomorphismInvariantImageSection',TAG+'-uniform.md','Actual I+HD and all-sections equation; no rejection of more restricted categories'),
        ('pointed-square-zero-lift',['ActualRBCommutingIsomorphismSquare','PointedBaseAndAugmentation'],'NativePointedSquareZeroSquare',TAG+'-uniform.md','Over and under R; ordinary coefficient category; no historical ID-to-port cast'),
        ('joint-uniform-wall',['FixedDomainHeatRemainders','InvertibleJointForceFamily'],'UniformSchurCrossover',TAG+'-pole.md','Uniform relative estimate and positive heat coefficients; no metric deformation inferred'),
        ('Fox-scaling-kernel',['PositiveRealCrossoverVariable','GammaStripAndVerticalContour'],'LeadingFoxMellinScalingKernel',TAG+'-pole.md','0<Re(w)<1;actual full Schur is not the Fox model'),
        ('cross-lineage-contact',['PinnedSourceRoleContact','CompatibleExposedInterfaces'],'ConditionalMissingProducerQuestion',TAG+'-exploration-adjudication.md','Non-executable; exact missing map,coefficient,variance and native-realization debt retained')]
    schemas.extend(dict(name=n,inputs=i,output=o,proof=p,guards=[g]) for n,i,o,p,g in written)
    works=[('Actual four-dimensional Freudenthal carrier','overlap'),('Signed full lifts and integral transfer','overlap'),
        ('Recursive Q through fourth chain degree','overlap'),('Canonical pentagon and native S attachment','overlap'),
        ('Nonclosed quaternary response','overlap'),('Indexed proof forest and slice/full-map separation','overlap'),
        ('Lossless indexed coefficient input','overlap'),('Intrinsic module isomorphism transport','uniform'),
        ('Native kernel translation and no invariant section','uniform'),('Nonflat truncation separator','uniform'),
        ('Source-prompted pointed square-zero adapter','uniform'),('Uniform Schur force-basis wall','pole'),
        ('Fractional diagonal exponents with changing force','pole'),('Fox-Mellin leading crossover kernel','pole'),
        ('Source-prompted congruence graph chain embedding','cross'),('Coefficient and positive-moment cross-lineage separators','cross'),
        ('Prospective cross-lineage search and manual adjudication','exploration'),('Source challenges and selective formal kernels','main-integration'),
        ('Grouped trajectories and unchanged benchmark clients','main-integration'),('Validated synthesis and successor frontier','main-integration')]
    old=read('theory342-publication-spec.json')['benchmark_deltas']
    changes={
      'classical-hodge':'Native4D integral cup/proof data enrich the compiler, but actual real tori and pointed finite algebras supply no same-object projective Chow/period producer.',
      'categorical-kahler':'Uniform same-domain Schur crossover and its Fox leading kernel do not provide conjecture-specific full response or geometric arrows.',
      'condensed-perfectoid':'Native finite R_B and pointed square-zero transport sharpen exact choice debt; no continuous,solid or infinite-tail receiver square is supplied.',
      'discrete-lie':'Search-prompted native embedding of the finite congruence graph into the signed4D torus supplies a new finite equivariant chain arrow;no action globalization,building compatibility or ambient extension is supplied.'}
    benchmark={k:{'class':'unchanged','delta':changes[k],'remaining':old[k]['remaining']} for k in old}
    dispositions={
      'Q1':'Associahedron and receipt contacts are not a native4D covering producer.',
      'Q2':'Indexed proof/address contacts are useful history; no full-map quotient or native pentagon supplied.',
      'Q3':'Source-prompted pointed square-zero adapter proved locally; old grammar IDs not implicitly bound to new ports.',
      'Q4':'Historical integral torsor is not an R_B matrix input; new native translation proved independently.',
      'Q5':'Inherited actual basis-wall coordinate admitted; joint-nerve lexical collision rejected as heat data.',
      'Q6':'Both unrestricted-Hodge declarations are open requests with missing algebraic-cycle input, not proofs.'}
    spec=dict(title=TITLE,automatic_promotions=0,main_review=pin(TAG+'-main-integration.md'),
        active_search=TAG+'_live_search_current',blind_packet=TAG+'-blind-halo.json',
        guards=['automatic_promotions=0;sole root receiver-local adjudication',
            'Actual coefficient,domain,branch,orientation,variance,grading and native-realization data retained',
            'Written proof,finite computation,source-scoped challenge and selective Lean authorities remain distinct'],
        components=specs,coordinates=coords,schemas=schemas,first_work=41043,
        works=[dict(title=t,proof=TAG+'-'+s+'.md' if s!='exploration' else TAG+'-exploration-adjudication.md') for t,s in works],
        source_dispositions=dispositions,benchmark_deltas=benchmark,
        corpus_packets=[TAG+'-corpus-reader.md',TAG+'-corpus-reader.json',TAG+'-source-audit.json'],
        role_disclosures=['Fresh blind sentinel then post-blind corpus reader reused one instance: one origin,not independent votes',
            'Fresh native geometry author,fresh prospective explorer,fresh skeptical reviewer; root read proofs,code and admitted exact passages'],
        links=[['uniform','exploration','Constructed pointed square-zero functor realizes the source-prompted module/ETP contact; not historical automatic binding'],
            ['pole','exploration','Gamma product gives the actual leading crossover kernel; historical confluence remains missing-map research'],
            ['cross','overlap','Constructed signed deck-equivariant chain injection of the actual finite translation graph into the native4D torus throughdegree1']],
        coherences=[dict(incidence=['t343-overlap','t343-uniform','t343-pole','t343-cross','t343-exploration'],
            meaning='Retained native comparison,choice and analytic-limit residuals;not a commuting cross-category square or a universal theorem')])
    install(TAG+'-publication-spec.json',json_data(spec))
    for family,module in [('uniform',uniform),('pole',pole),('cross',cross)]:
        install(TAG+'-'+family+'-evidence.json',json_data(module.certificate()))
    cfg=deepcopy(read('search-current.json'))
    cfg.update(backend=TAG+'_live_search_current',entrypoint='apoly/'+TAG+'_search.py',
        data={**cfg['data'],'atlas':'atlas-deltas/'+TAG+'/atlas/manifest.json',
            'grammar':'atlas-deltas/'+TAG+'/grammar-manifest.json','coordinates':TAG+'-coordinate-delta.json'},
        status='Native4D pentagon attachments and indexed cochains;actual finite module/pointed-algebra transport;uniform joint Schur-Fox wall;prospective cross-lineage contacts remain manually adjudicated')
    install(TAG+'-current-config.json',json_data(cfg))
    # Mutable maintained search-current is changed by an explicit root patch,
    # not the append-only artifact installer.
    print('PASS root specification',len(schemas),'schemas',len(coords),'coordinates',len(works),'works')

def sources():
    packet=read(TAG+'-corpus-reader.json');verified=[];passages=[]
    for s in packet['sources']:
        for key in ('source','archive','metadata'):
            row=s[key];assert file_sha(ROOT/row['path'])==row['sha256'];verified.append(row)
        for p in s['passages']:
            a,b=p['lines'];lines=(ROOT/p['file']).read_text().splitlines(keepends=True)
            assert sha256(''.join(lines[a-1:b]).encode()).hexdigest()==p['sha256']
            passages.append({**p,'root_genuinely_read':True,'authority':'passage-scoped mechanism,not whole-paper endorsement'})
    assert len(passages)==15
    install(TAG+'-source-audit.json',json_data(dict(schema='Theory343RootSourceAudit-v1',
        files=verified,passages=passages,reader=pin(TAG+'-corpus-reader.json'),
        mirror_read_only=True,mirror_modified=False,redownloaded=False,
        Barwick_version='mirror directory v2;official version binding unverified',
        source_corrections=['Wei formal Hom variance overrides reversed explanatory prose',
            'Barwick typed i_! q* mate overrides unlabelled f_! typo;keep span g_!f*',
            'Selberg uniform absolute error cannot prove critical t=c/log(Y) crossover'],
        whole_paper_endorsements=0,automatic_promotions=0)))
    print('PASS root source audit',len(verified),'files',len(passages),'passages')

if __name__=='__main__':
    import sys
    if len(sys.argv)>1 and sys.argv[1]=='sources':sources()
    else:build()
