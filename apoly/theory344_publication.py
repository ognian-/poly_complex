"""Serialize root-reviewed mathematics and exact primary-source passage audit.

No theorem promotion is delegated to this serializer.
"""
from copy import deepcopy
from hashlib import sha256
import json
import theory344_uniform as uniform
import theory344_pole as pole
import theory344_cross as cross
import theory344_overlap as overlap
from theory257_adjudication import ROOT,file_sha,install,json_data

TAG='theory344'
TITLE='Native square fillings, all-dimensional comparison and metric-displaced Schur walls'
def pin(p):return dict(path=p,sha256=file_sha(ROOT/p))
def read(p):return json.loads((ROOT/p).read_text())
def axis(name,labels):return dict(name=name,labels=labels)
def coord(slug,kind,carrier,coefficient,values,axes,proof,scope):
    return dict(slug=slug,kind=kind,carrier=carrier,coefficient=coefficient,values=values,axes=axes,proof=proof,scope=scope)


def sources():
    reader=read(TAG+'-corpus-reader.json');files=[];passages=[]
    for s in reader['source_pins_and_exact_passages']:
        for row in [s['source'],s['archive'],s['readme']]+s['metadata']:
            assert file_sha(ROOT/row['path'])==row['sha256'];files.append(row)
        for p in s['passages']:
            lines=(ROOT/p['source_path']).read_bytes().splitlines(keepends=True)
            raw=b''.join(lines[p['line_start']-1:p['line_end']])
            assert raw.decode()==p['raw_text'] and sha256(raw).hexdigest()==p['raw_text_sha256']
            passages.append(dict(paper=s['paper_id'],passage=p['passage_id'],
                path=p['source_path'],lines=[p['line_start'],p['line_end']],sha256=p['raw_text_sha256'],
                root_genuinely_read=True,authority='passage-scoped mechanism;not whole-paper endorsement'))
    assert len(passages)==15
    install(TAG+'-source-audit.json',json_data(dict(schema='Theory344RootSourceAudit-v1',files=files,passages=passages,
        reader=pin(TAG+'-corpus-reader.json'),same_blind_and_corpus_origin=True,
        mirror_read_only=True,mirror_modified=False,redownloaded=False,whole_paper_endorsements=0,
        corrections=['DG finite-EI/characteristic-zero guards prevent direct Fp/integral target cast',
            'Ricci-shrinker scalar kernel is not the native degree2 mixed-boundary heat receiver',
            'Karzanov raw xi/psi and endpoint-index debt retained;no mirror repair or route-lattice cast',
            'Inherited3426D rotation port has no native4D Abel binding;actual degree1/2 adapters rebuilt'],automatic_promotions=0)))
    print('PASS root source audit',len(files),'files',len(passages),'passages',flush=True)


def build():
    specs=[]
    data=[('overlap','Native signed square completion and all-finite Hom hierarchy',overlap,'signed-native-attachment',overlap.SCHEMA,overlap.OUTPUT_INTERFACE,'Z',
           'ActualIntegralSquareCarrierOrIndexedSignedCoverHierarchy',
           'Arbitrary-cover families,global-map equality,full5D Hom exhaustion and projective Chow receiver remain;local carrier contraction is not global acyclicity.'),
          ('uniform','Noninvertible intrinsic module maps and finite section obstruction',uniform,'noninvertible-module-diagram',uniform.INPUT_SORT,uniform.OUTPUT_SORT,'R_B=F_ell[x]/x^B',
           'ActualFixedCoefficientCommutingNoninvertibleSquareAndAllArrowOccurrences',
           'Infinite/continuous/solid realization,compatible inverse-limit descent and historical record binding remain;ordinary finite diagrams do not solve them.'),
          ('pole','Actual4D metric/current transport and displaced Schur wall',pole,'actual-metric-current-heat',pole.INPUT_SORT,pole.OUTPUT_SORT,'C',
           'ActualFourDimensionalMetricFormDomainAndDegreeDependentCurrentAdapters',
           'Variable metrics,collapsing homothety, effective cutoff coefficients and any fullFox/trace/FK or cycle receiver remain;3426D native chart binding is withheld.'),
          ('cross','Actual finite Hodge spectrum and integral cochain fold',cross,'filled-finite-Hodge-diagnostic',cross.INPUT_SORT,cross.OUTPUT_SORT,'Z chains;Q/R spectra;F3 reduction separate',
           'ActualSignedCubicalIncidenceAndExplicitUnitCellInnerProducts',
           'This finitecellHilbert operator is neither globalatlasLap,Abelheat,groupvonNeumann norbuilding;integerfoldcokernels remain.')]
    for slug,title,mod,exe,ins,outs,coef,missing,debt in data:
        specs.append(dict(slug=slug,parent_slug=slug,title=title,proof=TAG+'-'+slug+'.md',module=TAG+'_'+slug,
            executor=exe,input_sort=ins,output_sort=outs,coefficient=coef,missing_producer=missing,debt=debt,modes=list(mod.MODES)))
    specs.append(dict(slug='exploration',parent_slug='exploration',title='Prospective role-sensitive exploration and root-adjudicated missing producers',
        proof=TAG+'-exploration-adjudication.md',debt='Bounded contacts/plans are not native maps;retain misses,role failures,changed receivers and exact missing producer sorts.'))
    coords=[
        coord('square-face-vector','ActualCubicalAndSimplicialFaceVector','3^4 coordinate square completion','Z',[[81,324,486],[81,810,972]],
            [axis('carrier',['CW','triangulated']),axis('degree',['0','1','2'])],TAG+'-overlap.md','Actual cell counts;not full torus2-skeleton'),
        coord('graph-filling-homology','NativeIntegralFillingHomology','graph and attached2-skeleton','Z',[[1,244,0],[1,4,246]],
            [axis('carrier',['graph','filled']),axis('Betti degree',['0','1','2'])],TAG+'-overlap.md','Both free;no3cells adjoined;H2not6'),
        coord('fold-H1','NativeIntegralFoldInvariantFactors','completedH1 to honestdeckquotientH1','Z',[3]*4,
            [axis('cyclic cokernel',['0','1','2','3'])],TAG+'-overlap.md','3I;Qrank4,F3rank0;cokernel not source torsion'),
        coord('fold-H2','NativeIntegralFoldInvariantFactors','completedH2 to honestdeckquotientH2','Z',[9]*6,
            [axis('cyclic cokernel',['01','02','03','12','13','23'])],TAG+'-overlap.md','Image9Z6;sourceH2free246,kernel240'),
        coord('finite-Hodge-spectrum','ActualFiniteUnitMetricHodgeSpectrum','actualcoordinatecircleproduct2-skeleton','Q/R',[[244,8,24,32,16],[4,32,96,128,64]],
            [axis('operator',['graphL1','filledL1']),axis('eigenvalue',['0','3','6','9','12'])],TAG+'-cross.md','Explicit unit metric;no atlas/tracial spectrum'),
        coord('five-dimensional-face-vector','NativeIndexedSimplicialFaceVector','actual(6,6,6,6,6) indexedtorus','Z',list(overlap.cell_counts((6,)*5)),
            [axis('ordinary degree',['0','1','2','3','4','5'])],TAG+'-overlap.md','Lossless allcellrecipe;globalmeshnotmaterialized'),
        coord('nonclosed-fivefold-response','NativeNonclosedCochainResponse','actualH5witness','Z',[[1,1,0,0],[-1,0,1,0]],
            [axis('cochain degrees',['4,5','5,4']),axis('response',['boundary','K_da_b','K_a_db','dK'])],TAG+'-overlap.md','RequiredKoszulsigns;notclosedinputsentinel'),
        coord('noninvertible-sections','NativeFiniteDiagramSectionCounts','F3[x]/x²retractiondiagrams','F3',[9,1,1,0,9],
            [axis('diagram',['forwardedge','loop0','loopx','bothloops','forwardtower'])],TAG+'-uniform.md','Genuineimagechoices;phantomoffimageextensions excluded'),
        coord('metric-density','ActualFormDensityHomothety','actual4Dcube,g_c=4g','Q',['16','4','1','1/4','1/16'],
            [axis('formdegree',['0','1','2','3','4'])],TAG+'-pole.md','Differentdegreeadapters;actual2formHilbertnormunchanged'),
        coord('metric-wall','NativeMetricInducedSchurWall','c=2 two distinctcurrentconventions','Q',['-3','0'],
            [axis('convention',['fixed-marked-functional','fixed-covariant-two-form'])],TAG+'-pole.md','Wallcentres,notmerefixedoperatorGL2law'),
        coord('shifted-wall-exponents','NativeJointSchurDiagonalExponent','epsilon=1-c²+d*t^r,dnonzero','Q',['3','7/2','4','4'],
            [axis('r',['0','1/4','1/2','1'])],TAG+'-pole.md','Fixedcompactc;changingforcefamilynotonepositiveSchurmeasure')]
    schemas=[dict(name=c['executor'],inputs=[c['input_sort']],output=c['output_sort'],proof=c['proof'],executor=c['executor'],
        guards=['explicit supplied literal;all receiver guards',c['debt']]) for c in specs if 'module' in c]
    written=[
        ('primitive-square-fillers',['ActualIntegralGraphCycle','ZeroWindingProof'],'NativeSignedSquareFiller','overlap','Actual addressed four-edge loops and signed native triangles;not observer-only filling'),
        ('all-finite-Hom-hierarchy',['ActualOrdinaryDimensionalSignedCoverTower','ChosenSheetLocalAWCarrierContraction'],'SignedBarHomComparisonFamily','overlap','All input faces,outeractions,degreeandstageoccurrences;not arbitraryA_infinity'),
        ('minimum-bracket-component',['SignedBarHomComparisonFamily','ActualFullLiftAndTransportedMinima'],'FullRightDegreeComparisonComponent','overlap','Whole attachment onlywhenHomdegree=inputdegree;gauge retained'),
        ('noninvertible-section-defect',['ActualFixedRingCommutingSquare','ChosenImageSections'],'KernelValuedSectionDefect','uniform','No inverse;image-not-ambient;compositioncocycle'),
        ('finite-choice-obstruction',['ActualFiniteArrowDiagram','AllImageSectionTorsors'],'AffineDiagramObstructionAndChoiceFibre','uniform','Paralleloccurrences+offimageHE=H;finite-not-infinite'),
        ('pointed-noninvertible-lift',['ActualFixedRingLinearModuleMap','PointedBaseAndAugmentation'],'NativePointedSquareZeroAlgebraMap','uniform','Overandunderonebase;nohistIDbinding'),
        ('metric-current-adapter',['ActualFourDimensionalFormDomain','ConstantPositiveMetricHomothety','ExplicitCurrentConvention'],'NativeDegreeDependentCurrentTransport','pole','Samebeta;mass1;F_Rdegree1vsF_Hdegree2;no3426Dcast'),
        ('metric-displaced-wall',['NativeDegreeDependentCurrentTransport','CompactPositiveMetricWindow','FullFixedDomainHeatRemainders'],'UniformMetricDisplacedSchurWall','pole','Leadingmodel/fullfunctionseparate;walldependscurrentconvention'),
        ('native-finite-Hodge',['ActualSignedCubicalIncidence','ExplicitPositiveCellInnerProducts'],'ActualFiniteHodgeSpectrum','cross','Noatlas-to-Hilbertcast;coefficientandreceiver retained')]
    schemas.extend(dict(name=a,inputs=b,output=c,proof=TAG+'-'+d+'.md',guards=[e]) for a,b,c,d,e in written)
    topics=[('Actual signed coordinate square attachments','overlap'),('Primitive integral graph-cycle fillers','overlap'),
        ('Native H2 cubes and retained plane classes','overlap'),('Bouquet obstruction and honest deck quotient','overlap'),
        ('Allfinite lossless ordinary-dimensional carrier','overlap'),('Signed arbitrary-stage Hom hierarchy','overlap'),
        ('Five-dimensional transported-minimum witness','overlap'),('Nonclosed jets and alternate gauges','overlap'),
        ('Noninvertible intrinsic module actions','uniform'),('Section-defect cocycle and gauge transport','uniform'),
        ('Finite simultaneous-choice obstruction','uniform'),('Pointed noninvertible algebra realization','uniform'),
        ('Actual4D form-domain homothety','pole'),('Degree-dependent current normalization','pole'),
        ('Metric-shifted uniform Schur wall','pole'),('Mass-tilted Mellin and exterior pushforward','pole'),
        ('Filled finite Hodge spectrum','cross'),('Integral cochain descent and fold cokernel','cross'),
        ('Prospective multiscale role-channel search','exploration'),('Manual missing-producer adjudication','exploration'),
        ('Exact-source corrections and fresh skeptical reconstruction','main-integration'),('Selective reusable Lean kernels','main-integration'),
        ('Grouped trajectories and unchanged benchmark gates','main-integration'),('Validated synthesis and successor frontier','main-integration')]
    old=read('theory343-publication-spec.json')['benchmark_deltas']
    deltas={'classical-hodge':'Integral native fillings andcochains enrich constructivecompiler;no same-object projective Chow/filteredperiod producer supplied.',
        'categorical-kahler':'Actualmetricwalldisplacement sharpens responsegeometry;no conjecture-specific categoricalmaps/fullresponse supplied.',
        'condensed-perfectoid':'Alllocal splits may failfinite simultaneouschoice;ordinary finitepointedalgebras supplyno continuous/solidlimit.',
        'discrete-lie':'Nativefiniteequivariantsquarecompletion separatesbouquethomotopyandintegral3/9foldcokernels;no globalbuilding/ambientextension supplied.'}
    dispositions={'Q1':'Congruence coordinate is an actual bounded graph profile;E-graph andHodgefold metadata are not native square producers.',
        'Q2':'Chosen gradient path/ClaimReceipt preserve history but supplyno arbitrarydimensional signedHommap;newfamily constructedmanually.',
        'Q3':'Pointedsquarezerodeclaration andnaturalsection debt are relevant conditionalcontacts;newnoninvertible realization requiresactualfixedRmaps.',
        'Q4':'P45488 namesactualdiagram/sections;oldF2torsor andChow fibre are not finiteR_B arrowinputs;newfullaffinesystemprovedlocally.',
        'Q5':'FiniteHodgerequest andnegativeLapboundary requireactualmetric/domain;new4D formdomain/currentmap suppliesone,separatelyfromhistoricalIDs.',
        'Q6':'OpenreverseHodgeproducer andconditionalcycleclasscomparison donotsupplyalgebraiccycles;bothspandebtsremain.'}
    spec=dict(title=TITLE,main_review=pin(TAG+'-main-integration.md'),active_search=TAG+'_live_search_current',
        blind_packet=TAG+'-blind-halo.json',automatic_promotions=0,
        guards=['automatic_promotions=0;root receiver-local adjudication',
            'Actual coefficient,domain,branch,orientation,variance,grading,effectivityandnative realization retained',
            'Writtenproof,computational,independentlyreconstructed,source-scopedandLean authorities distinct'],
        components=specs,coordinates=coords,schemas=schemas,first_work=41063,
        works=[dict(title=t,proof=TAG+'-'+s+'.md' if s!='exploration' else TAG+'-exploration-adjudication.md') for t,s in topics],
        source_dispositions=dispositions,benchmark_deltas={k:dict(**{'class':'unchanged'},delta=deltas[k],remaining=v['remaining']) for k,v in old.items()},
        corpus_packets=[TAG+'-corpus-reader.md',TAG+'-corpus-reader.json',TAG+'-source-audit.json'],
        role_disclosures=['Freshblindthenpostblindcorpusreader reusedoneinstance;oneoriginnotindependentvotes',
            'Freshnativegeometryauthor,prospectiveunexposedexplorer,skepticalreviewer;rootreadfullnewproofs/codeand15primarypassages'],
        links=[['cross','overlap','Actualsignedsquarecompletion suppliesexplicitunit-metricfiniteHodgeoperator andnativecochainrelations'],
            ['uniform','exploration','Noninvertibledefectcocycle andfinitechoiceobstruction realizeadjudicatedrolecontacts;nohistoricalIDcasts'],
            ['pole','exploration','Degree-awareactualmetrictransport suppliesconditionalheatcomparison;scalarRicci-sourceorFoxleadingkernelnotfullreceiver']],
        coherences=[dict(incidence=['t344-overlap','t344-uniform','t344-pole','t344-cross','t344-exploration'],
            meaning='Retainednativefilling,choiceandmetrictransportresiduals;notacross-categorycommutingmaporuniversaltheorem')])
    install(TAG+'-publication-spec.json',json_data(spec))
    for family,module in [('uniform',uniform),('pole',pole),('cross',cross)]:install(TAG+'-'+family+'-evidence.json',json_data(module.certificate()))
    cfg=deepcopy(read('search-current.json'));cfg.update(backend=TAG+'_live_search_current',entrypoint='apoly/'+TAG+'_search.py',
        data={**cfg['data'],'atlas':'atlas-deltas/'+TAG+'/atlas/manifest.json','grammar':'atlas-deltas/'+TAG+'/grammar-manifest.json','coordinates':TAG+'-coordinate-delta.json'},
        status='Native signed square fillings and5D hierarchy;noninvertible finitechoice;actual4D metric/current displacedwall;specifiedfiniteHodge diagnostics;prospectivecontactsroot-adjudicated')
    install(TAG+'-current-config.json',json_data(cfg))
    print('PASS root specification',len(schemas),'schemas',len(coords),'coordinates',len(topics),'works',flush=True)


if __name__=='__main__':
    import sys
    sources() if len(sys.argv)>1 and sys.argv[1]=='sources' else build()
