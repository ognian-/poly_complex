"""Serialize the main-written Theory335 decisions; no theorem promotion."""
import json
from theory257_adjudication import ROOT, file_sha, install, json_data
import theory335_overlap as geometry
import theory335_pole as metric
import theory335_uniform as coefficient

def pin(path):return {'path':path,'sha256':file_sha(ROOT/path)}

def build():
    install('theory335-uniform.json',json_data(coefficient.certificate()))
    components=[
      dict(slug='overlap',parent_slug='overlap',title='Actual geometric torus maps and native cup/filler transport',
        proof='theory335-overlap.md',module='theory335_overlap',modes=list(geometry.MODES),
        executor='native-integral-torus-map',input_sort='NativeIntegralTorusMapInput',
        output_sort='NativeIntegralTorusMap',missing_producer='ActualLiftedTorusMapWithNativeSquareFillings',coefficient='Z',
        debt='Arbitrary subdivisions, cover transfer, all-arity coherent gauges and algebraic-cycle transport remain.'),
      dict(slug='pole',parent_slug='pole',title='Same-S_a Abel metric and actual high-order polar variational inverse',
        proof='theory335-pole.md',module='theory335_pole',modes=['admission','variational','old-poisson-hostile'],
        extra_fixtures=[dict(mode='variational',label='R-m4',updates={'current':'R_Q','m':4}),
          dict(mode='admission',label='ordinary-m3',updates={'current':'ordinary-divisor','m':3}),
          dict(mode='admission',label='H-borderline',updates={'m':4})],
        executor='variable-polar-metric',input_sort='VariablePolarMetricInput',output_sort='NativeVariablePolarMetric',
        missing_producer='SameSurfaceMetricChartAndActualLocalizedCurrent',coefficient='C',
        debt='Effective radius, intrinsic spectral domain, variable heat, fractional scale and global cycle/regulator realization remain.'),
      dict(slug='uniform',parent_slug='uniform',title='Exact compact comparison image and nonzero common-factor lift',
        proof='theory335-uniform.md',module='theory335_uniform',
        modes=['shared-factor-lift','representative-change','independent-obstruction'],
        executor='support-approximation-lift',input_sort='SupportApproximationInput',output_sort='NativeSupportApproximation',
        missing_producer='ActualEventualSupportBoundsOrCommonCompactFactor',coefficient='F_ell',
        debt='Unknown family approximation data, solid section/product realization and unbounded perfectoid comparison remain.')]
    schemas=[dict(name=c['executor'],inputs=[c['input_sort']],output=c['output_sort'],
      proof=c['proof'],executor=c['executor'],guards=[c['debt'],'strict native literal only; no historical record cast']) for c in components]
    written=[
      ('GeometricIntegralTorusPushPull',['ActualIntegralTorusMap','LiftedEdgeAndTriangleIncidence'],'NativeChainPushforwardAndCochainPullback','overlap','integer matrix; actual PL representative and geometric homotopy, not period matrix alone'),
      ('NativeBinaryCupDefectPrimitive',['NativeTorusPullback','ClosedIntegralOneCocycles'],'IntegerCupNaturalityPrimitive','overlap','zero fundamental period and dual-tree construction; not strict AW or full A-infinity map'),
      ('CorrectedGeometricLawFillerTransport',['ActualTargetLawFiller','NativeCupPrimitive','TopGeneratorPrimitive'],'ActualSourceLawFillerWithPeriods','overlap','P(H)-Q+kT; nonzero H1 residual not a zero-cochain boundary'),
      ('NativeMapCompositionComparison',['TwoActualTorusMaps','LiftedCompositionEdgeLoops'],'NativeChainHomotopyAndCupFillerResidual','overlap','plane compact-support two-cycle vanishing; retain gauge-specific periods'),
      ('CompactEventualSupportImage',['CompactOrdinaryParameter','WeakRows','ActualPointwiseEventualSupportBounds'],'ActualUniformLiftAndWeakResidual','uniform','written all-compact iff; necessity uses compact finite images; not generic continuity checker'),
      ('WeakDiagonalTruncationAbsorption',['WeakContinuousDiagonal','ActualFiniteInnerProjections'],'ActualLiftWithKernelDifference','uniform','P_r c plus pointwise outer-finite residual; preimages not identified'),
      ('CommonCompactFactorUniformLift',['OneCommonCountableCompactFactor','ActualWeakRows','CountableEnumerationProducer'],'NonzeroOrdinaryImageFamily','uniform','all rows share one factor; nonzero witness separately retained; independent factors insufficient'),
      ('SameSurfaceAbelMetric',['ActualPolarPsiChart','EllipticAbelDifferentials','CompactCoefficientBounds'],'PositiveSameCarrierMetric','pole','actual branch-point cancellation; nonuniform a-dependent chart existence, not finite-probe uniformity'),
      ('IntegerPolarVariationalInverse',['ActualLocalizedCurrent','FullFormDerivativeEnergy','StrictIntegerJetAdmission'],'UniqueHighOrderH0mSolution','pole','m>J+1; explicit test-star and full divergence; new operator and higher zero traces'),
      ('InvertibleMetricJetTransport',['ActualCurrentNormalJets','SmoothInvertibleFormDensity'],'TransportedJetsWithUnchangedTopOrder','pole','retain lower delta terms and metric-L2 forcing variance; not identical norm or variable heat')]
    for name,ins,out,family,guard in written:
        schemas.append(dict(name=name,inputs=ins,output=out,proof=f'theory335-{family}.md',executor=None,guards=[guard]))
    def coordinate(slug,carrier,coef,kind,values,labels,proof,scope):
        return dict(slug=slug,carrier=carrier,coefficient=coef,kind=kind,values=values,
          axes=[{'name':'receiver-marked-coordinate','labels':labels}],proof=proof,scope=scope)
    coordinates=[
      coordinate('map-degree-cup','N4-oriented-integral-torus;A=((2,1),(0,1))','Z','NativeMapDegreeAndCupProfile',
        [2,7,14],['signed-degree','target-cup','source-cup'],'theory335-overlap.md','actual entered map and closed cocycles; not a generic target'),
      coordinate('transported-filler-periods','default-target-two-fillers-under-actual-A','Z','IntegralFillerDifferencePeriods',
        [16,2],['horizontal','vertical'],'theory335-overlap.md','chosen tree and DGA routes; native coboundary iff both zero'),
      coordinate('composition-filler-periods','N4;A=((2,1),(0,1));B=((1,0),(1,1))','Z','NativeCompositionGaugeResidual',
        [3,9],['horizontal','vertical'],'theory335-overlap.md','iterated-minus-direct-corrected binary filler; not all-gauge impossibility'),
      coordinate('shared-support-bounds','T=(omega+1)^omega;shared pi;representative-change default','F_3','NativeApproximationSupportProfile',
        [2,4],['original-point-outer-bound','absorbed-point-outer-bound'],'theory335-uniform.md','point companion at pi=3,c-inner=5; entire formulas and nonzero kernel proof retained'),
      coordinate('metric-eigen-bounds','same-S_a actual normalized Abel Psi subchart','R','UniformMetricAndDensityBounds',
        ['2/9','9/2','1/4','4'],['G-and-inverse-lower','G-and-inverse-upper','density-lower','density-upper'],
        'theory335-pole.md','all chosen compact chart satisfying coefficient inequalities; not effective radius'),
      coordinate('polar-inverse-bounds','same-S_a;R_q1_m4,H_q2_m5;H0m-zero-traces','R','NativeVariationalInverseBounds',
        ['59049/8','4782969/32'],['R-m4','H-m5'],'theory335-pole.md','coordinate derivative energy with full form weights; not old Poisson or global operator')]
    works=[
      ('Actual marked torus homomorphism and equivariant PL representative','overlap'),
      ('Lifted square winding supplies native integral chain pushforward','overlap'),
      ('Integral cochain pullback and corrected binary cup naturality','overlap'),
      ('Law fillers transport with exact nonkillable period differences','overlap'),
      ('Native composition chain homotopy and selected gauge residual','overlap'),
      ('Exact compact eventual-support image criterion','uniform'),
      ('Actual weak diagonal absorption retains nonzero kernel information','uniform'),
      ('Nonzero common-factor lift on the uncountable compact parameter','uniform'),
      ('Independent-coordinate obstruction and noncompact necessity control','uniform'),
      ('Reject cross-carrier metric cast; construct actual Abel metric','pole'),
      ('Uniform shear metric and exterior-form density bounds','pole'),
      ('Full high-order divergence and strict integer current admission','pole'),
      ('Riesz constructors for actual R and H with inverse bounds','pole'),
      ('Metric density and cutoff transport preserve lower normal jets','pole'),
      ('Primary-source mechanism intake and receiver non-adapters','main-integration'),
      ('Prospective declarations and constructive search feedback','main-integration'),
      ('Fresh benchmark review and selective algebraic formalization','main-integration'),
      ('Coherent synthesis and result-driven successor','main-integration')]
    roles=[
      {'agent':'t335_blind_halo','roles':['fresh blind four-client sentinel','post-freeze uniform exact-source reader','orthogonal skeptical reconstruction'],
       'independent_sample_count':1,'blind_packet':'theory335-blind-sentinel.json','review':'theory335-independent-review.json'},
      {'agent':'t335_geometric_maps','roles':['fresh native geometric attacker','post-freeze supported-proper-variance reader'],'independent_sample_count':1},
      {'agent':'t335_metric_transport','roles':['fresh native metric attacker','post-freeze operator-domain and positive-Mellin reader'],'independent_sample_count':1}]
    spec=dict(schema='Theory335PublicationSpec-v1',title='Natural geometric transport, exact compact image and same-surface metric',
      main_review=pin('theory335-main-integration.md'),guards=[
       'automatic_promotions=0; root receiver-local mathematical adjudication',
       'carrier, coefficient, topology, domain, branch, orientation, grading and native realization retained',
       'source contacts are not record bindings; written, computational, source-scoped and formal authority distinct'],
      components=components,schemas=schemas,coordinates=coordinates,works=[{'title':t,'proof':f'theory335-{f}.md'} for t,f in works],
      first_work=40913,links=[],coherences=[],active_search='theory335_live_search_current',
      blind_packet='theory335-blind-sentinel.json',corpus_packets=[f'theory335-corpus-{f}.json' for f in ('overlap','pole','uniform')],
      role_disclosures=roles,source_dispositions={
       'Q1':'Actual integral period/cylinder cup declarations are useful scoped inputs; neither supplies general geometric f_A chains, Q or corrected filler transport. Root constructs these natively, no declaration binding.',
       'Q2':'Organizational residual coherences do not kill the actual torus H1 difference or provide J. New native composition and period comparison preserve the missing higher-gauge obligation.',
       'Q3':'Compact selection kernel and independent escape remain necessary inputs. Exact image criterion and diagonal absorption are new native proof, not the returned kernel output.',
       'Q4':'Countable compact lift pulls back only with one actual common factor for all rows. Newton-wall contact is unrelated; no producer or category cast supplied.',
       'Q5':'Open surface energy jet and normal-current separator do not supply the actual metric. Different-Kummer A1 cast rejected; actual S_a Abel construction is manual-origin.',
       'Q6':'Shear chart and pressure cross-term contacts do not supply a selfadjoint variable heat receiver. New integer energy is not old Bessel or covariant Laplacian power; fractional/heat debt remains.'},
      benchmark_deltas={
       'classical-hodge':{'class':'scoped local construction','delta':'Native integral law transport and same-surface polar inverse strengthen tools; no new arbitrary algebraic-cycle producer.','remaining':'All existing Hodge gates and global source/regulator production remain open.'},
       'categorical-kahler':{'class':'scoped analytic receiver','delta':'Actual Abel metric and integer high-order local Riesz constructors; no general conjecture discharge.','remaining':'Global regulator, intrinsic spectral and categorical realization remain open.'},
       'discrete-lie':{'class':'unchanged','delta':'Fresh blind sentinel only; no synthetic Lie adapter asserted.','remaining':'All inherited ambient extension, global coherence and quantitative realization gates remain open.'},
       'condensed-perfectoid':{'class':'scoped ordinary comparison','delta':'Exact compact ordinary image criterion and common-factor nonzero native lift.','remaining':'Solid section/product realization and unbounded perfectoid comparison remain open.'}},
      automatic_promotions=0)
    # Exact client IDs come from the frozen standing registry, not guessed names.
    old=json.loads((ROOT/'theory334-conditioned-halo.json').read_text())['clients']
    if len(old)!=4 or {c['client_id'] for c in old}!=set(spec['benchmark_deltas']):
        raise ValueError('standing four-client inventory changed')
    install('theory335-publication-spec.json',json_data(spec))
    config={'schema':'AtlasSearchCurrent-v1','backend':'theory335_live_search_current',
      'data':{'atlas':'atlas-deltas/theory335/atlas/manifest.json','grammar':'atlas-deltas/theory335/grammar-manifest.json',
       'coordinates':'theory335-coordinate-delta.json','registry':'adjudication/theory267/operational-records-v1.jsonl.gz'},
      'entrypoint':'apoly/theory335_search.py','manual':'search-manual.md','automatic_promotions':0,
      'status':'current Theory335 actual map/cup/filler transport, exact ordinary compact image and same-surface Abel metric integer inverse; supplied literals only'}
    install('theory335-current-config.json',json_data(config))
    print('PASS main-written specification, three families,13 schemas,6 coordinates,18 works',flush=True)

if __name__=='__main__':build()
