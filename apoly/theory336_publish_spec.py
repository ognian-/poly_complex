"""Serialize root-written, receiver-local Theory336 decisions."""
import json
from theory257_adjudication import ROOT,file_sha,install,json_data
import theory336_uniform as coefficient

def pin(p):return dict(path=p,sha256=file_sha(ROOT/p))

def build():
    import theory336_overlap as geometry
    import theory336_pole as spectral
    install('theory336-uniform.json',json_data(coefficient.certificate()))
    install('theory336-overlap.json',json_data(geometry.certificate()))
    install('theory336-pole.json',json_data(spectral.certificate()))
    components=[
      dict(slug='overlap',parent_slug='overlap',title='Geometric cup gauge and strict native triple comparisons',
        proof='theory336-overlap.md',module='theory336_overlap',modes=list(geometry.MODES),
        executor='coherent-torus-gauge',input_sort='NativeCoherentTorusGaugeInput',output_sort='NativeCoherentTorusGauge',
        missing_producer='ActualLiftedAWPathIntegralAndPlaneSquareFillings',coefficient='Z',
        debt='Arbitrary subdivision, transfer, all-arity functor and algebraic cycle realization remain.'),
      dict(slug='pole',parent_slug='pole',title='Actual Abel Dirichlet operator and fractional polar spectral inverse',
        proof='theory336-pole.md',module='theory336_pole',modes=['admission','spectral-inverse','old-poisson-hostile'],
        extra_fixtures=[dict(mode='spectral-inverse',label='R-seven-halves',updates=dict(current='R_Q',s='7/2')),
          dict(mode='admission',label='H-endpoint',updates=dict(s='4'))],
        executor='abel-spectral-realization',input_sort='AbelSpectralRealizationInput',output_sort='NativeAbelSpectralRealization',
        missing_producer='ActualAbelRectangleAndPushedCurrentTestFunctional',coefficient='C',
        debt='Effective radius, computed sine coefficients, heat asymptotics, global cycles and regulators remain.'),
      dict(slug='uniform',parent_slug='uniform',title='Weighted finite-factor approximation and distinct native producer fibres',
        proof='theory336-uniform.md',module='theory336_uniform',modes=list(coefficient.MODES),
        executor='finite-factor-producer',input_sort='FiniteFactorProducerInput',output_sort='NativeFiniteFactorProducer',
        missing_producer='ActualFiniteMarkedFactorAndProperWeightedSupportSchema',coefficient='F_ell',
        debt='Unknown support bounds, faithful arbitrary pullback, solid section and unbounded comparisons remain.')]
    schemas=[dict(name=c['executor'],inputs=[c['input_sort']],output=c['output_sort'],proof=c['proof'],
      executor=c['executor'],guards=[c['debt'],'supplied native literal only; no record cast']) for c in components]
    written=[
      ('LiftedGeometricCupPrimitive',['ActualTorusMap','ClosedIntegralCocycles'],'StrictGeometricBinaryCupGauge','overlap','lifted potential path integral; all signed AW endpoints and occurrences'),
      ('PeriodNormalizedComparison',['GeometricCupGauge','ActualIntegralPeriodProjection'],'HarmonicResidualAndNativePotential','overlap','normalization does not erase the pair residual; full cochains retained'),
      ('NativeTripleComparison',['ThreeActualTorusMaps','UniqueLiftedPlaneFillings'],'StrictTripleChainComparison','overlap','compact-support plane uniqueness; not all-arity A-infinity'),
      ('ComparisonGaugeCocycle',['NormalizedBinaryComparisons','NativeHarmonicPullbackPotential'],'CoherentTripleResidualAndPotential','overlap','base vertex fixed; period transformation and exact remainder retained'),
      ('WeightedFiniteFactorLift',['MarkedFiniteCompactFactor','PositiveWeightedPoleSupport'],'TwoNativeUniformLifts','uniform','same finite factor for all rows; all-point formulas not finite continuity inference'),
      ('ProducerSupportKernel',['TwoNativeApproximationProducers','PointwiseEventualAgreement'],'NonzeroSupportKernelDifference','uniform','specified two-coordinate unit factor only; varying witness point for each row'),
      ('MarkedProducerPullback',['ActualContinuousCompactMap','NativeApproximationPacket'],'PulledBackProducerAndKernelData','uniform','constant maps can kill kernel; surjective map preserves nonzero-row witness'),
      ('SameSurfaceAbelSpectralOperator',['ActualAbelMetricChart','InteriorEuclideanRectangle'],'PositiveSelfadjointDirichletRealization','pole','form closure H0^1; connection Laplacian not implicit Hodge boundary condition'),
      ('ActualCurrentSpectralAdmission',['PushedActualPolarCurrent','InteriorCutoffAndFullTestAdapter'],'StrictAllRealLocalSpectralThreshold','pole','s>J+1; preserve lower jets and inherited PV; no global H0^s identification'),
      ('FractionalPolarInverse',['AdmittedActualCurrent','PositiveAbelSpectralScale'],'NativeLocalFractionalSolution','pole','actual spectral coefficients as distributional pairings; not evaluated PDE/global regulator')]
    written.append(('PositiveSpectralMellinBoundary',['ActualAbelSelfadjointOperator','SameActualCurrentTestForce','PositiveRealExponent'],'ExtendedPositiveHeatMellinIdentity','pole','Tonelli positive identity; finite iff s>J+1; no heat leading constant or Mellin residue'))
    for name,ins,out,family,guard in written:schemas.append(dict(name=name,inputs=ins,output=out,proof=f'theory336-{family}.md',executor=None,guards=[guard]))
    def coord(slug,carrier,coef,kind,values,labels,family,scope):
        return dict(slug=slug,carrier=carrier,coefficient=coef,kind=kind,values=values,axes=[dict(name='marked-native-coordinate',labels=labels)],proof=f'theory336-{family}.md',scope=scope)
    coords=[
      coord('geometric-cup-periods','N4;A=((2,1),(0,1));entered closed a,b','Z','GeometricCupGaugePeriods',[-2,2],['horizontal','vertical'],'overlap','actual path primitive; nonclosed primitive cycle evaluations, not H1 class'),
      coord('normalized-pair-periods','N4;A=((2,1),(0,1));B=((1,0),(1,1))','Z','NormalizedCupComparisonResidual',[-1,-1],['horizontal','vertical'],'overlap','normalized gauge only; geometric gauge gives strict binary equality'),
      coord('strict-triple-comparison','N4;default three actual torus maps','Z','StrictNativeTripleResidual',[0,0],['J-associator-nonzero-entry-count','potential-comparison-nonzero-entry-count'],'overlap','actual full chain and potential arrays, not universal higher category'),
      coord('two-producer-witness','T=(omega+1)^omega;w=(1,1);r=1;point=(2,0)','F_3','SupportKernelProducerWitness',[1,3,3],['outer','inner','projection-bound'],'uniform','box zero,projection nonzero; y in Y/Wu; no generic multi-factor nonzero cast'),
      coord('fractional-polar-regularities','same-S_a actual Abel rectangle;R-degree1,H-degree2','R','NativeSpectralInverseRegularities',['7/2','9/2'],['R','H'],'pole','actual local spectral Hilbert scale; not same as H0^s or old marked energy'),
      coord('dirichlet-mode-coefficient','same-S_a Abel cube;indices=(1,2,1,2)','Q','ExactSpectralModeCoefficient',['5/2'],['pi-squared-over-L-squared-coefficient'],'pole','lambda=1+(5/2)pi^2/L(a)^2; radius existence selected, not numeric eigenvalue')]
    works=[
      ('Lifted AW potentials construct a native geometric cup gauge','overlap'),
      ('Strict binary cup composition repairs the selected old comparison','overlap'),
      ('Period normalization retains a harmonic defect and actual potential','overlap'),
      ('Lifted planar uniqueness supplies strict triple chain coherence','overlap'),
      ('Normalized comparison periods and potentials satisfy a triple law','overlap'),
      ('Finite marked factors produce weighted weak-continuous families','uniform'),
      ('Box and projection producers give two actual lifts of one nonzero class','uniform'),
      ('Multi-factor interaction creates a nonzero support-kernel difference','uniform'),
      ('Actual compact pullback transports producers with a faithful guard','uniform'),
      ('Same-surface Abel frame supplies a covariant Dirichlet operator','pole'),
      ('All-real interior spectral admission retains the inherited polar current','pole'),
      ('Fractional spectral inverses transport full current test jets','pole'),
      ('Primary sources stress domains and categorical non-adapters','main-integration'),
      ('Prospective source declarations and native construction feedback','main-integration'),
      ('Fresh benchmark and selective algebraic formalization','main-integration'),
      ('Synthesis and lossless validation capture with a result-driven successor','main-integration')]
    roles=[dict(agent='t336_blind',roles=['fresh blind four-client sentinel','post-freeze corpus uniform reader','independent skeptical and orthogonal review'],independent_sample_count=1),
      dict(agent='t336_geometry',roles=['fresh native geometric attacker','post-blind exact-source reader'],independent_sample_count=1),
      dict(agent='t336_spectral',roles=['fresh native spectral attacker','post-blind exact-source reader'],independent_sample_count=1)]
    spec=dict(schema='Theory336PublicationSpec-v1',title='Coherent native gauges, producer fibres and Abel spectral realization',
      main_review=pin('theory336-main-integration.md'),guards=['automatic_promotions=0; root receiver-local adjudication',
       'carrier, coefficient, topology, domain, branch, orientation, grading and native realization retained',
       'source contact, written proof, exact companion and formal kernel remain distinct'],
      components=components,schemas=schemas,coordinates=coords,works=[dict(title=t,proof=f'theory336-{f}.md') for t,f in works],
      first_work=40931,links=[],coherences=[],active_search='theory336_live_search_current',blind_packet='theory336-blind-halo.json',
      corpus_packets=[f'theory336-corpus-{f}.json' for f in ('overlap','pole','uniform')],role_disclosures=roles,
      source_dispositions={
       'Q1':'P45388 supplies the scoped torus cup receiver and P45405 a written chain-comparison schema, not the new path-integral gauge. Native construction is manual-origin.',
       'Q2':'P141 and the higher gate lack the entered torus chain maps and potential. Rank/associator vocabulary is not a native triple filler.',
       'Q3':'P45401 is the actual prior approximation input; historical kernel-translates-lift cell does not construct the two-factor support-kernel difference. No record binding.',
       'Q4':'Least-factor and compact-resolvent no-go contacts have unrelated carriers. Actual finite-coordinate producer/pullback is independently proved.',
       'Q5':'Current-root receipt and P45177 trace-domain receiver do not specify this actual Abel domain or current adapter. No cross-carrier spectral cast.',
       'Q6':'Covariant jet and non-atomic circle Mellin contacts do not supply actual current transport or rectangle heat. New spectral realization is manual, heat/global debts retained.'},
      benchmark_deltas={
       'classical-hodge':dict(**{'class':'scoped constructive and analytic tools'},delta='Actual native cup comparisons and same-S_a fractional current inverse; no universal algebraic cycle producer.',remaining='All existing cycle, algebraicity and global period/regulator gates open.'),
       'categorical-kahler':dict(**{'class':'scoped coherent and spectral receiver'},delta='Actual triple comparisons and operator-defined local scale; no general categorical realization.',remaining='All inherited global/categorical conjecture gates open.'),
       'discrete-lie':dict(**{'class':'unchanged'},delta='Fresh blind sentinel only; no manufactured Lie adapter.',remaining='All inherited ambient extension and globalization gates open.'),
       'condensed-perfectoid':dict(**{'class':'scoped ordinary producer comparison'},delta='Two genuine finite-factor lifts with nonzero support-kernel difference and guarded pullback.',remaining='Solid section/product adapter and unbounded comparison remain open.')},automatic_promotions=0)
    install('theory336-publication-spec.json',json_data(spec))
    install('theory336-current-config.json',json_data(dict(schema='AtlasSearchCurrent-v1',backend='theory336_live_search_current',
      data=dict(atlas='atlas-deltas/theory336/atlas/manifest.json',grammar='atlas-deltas/theory336/grammar-manifest.json',
        coordinates='theory336-coordinate-delta.json',registry='adjudication/theory267/operational-records-v1.jsonl.gz'),
      entrypoint='apoly/theory336_search.py',manual='search-manual.md',automatic_promotions=0,
      status='actual native cup gauges/triple comparisons, finite-factor producer kernel and same-Abel Dirichlet spectral inverse; strict supplied literals')))
    print('PASS root-written Theory336 specification',len(schemas),len(coords),len(works),flush=True)

if __name__=='__main__':build()
