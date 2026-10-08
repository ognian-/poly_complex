"""Named receiver cases, never arbitrary source-card-to-object casts."""
INPUT_SORT='Theory357NamedCaseInput'
OUTPUT_SORT='Theory357NamedCaseConstruction'
PROFILES={
    'gale':('geometry','elliptic product to Fermat quadric','Q Chow/Betti; Q(i) equations'),
    'cm-switch':('geometry','four biquadratic CM abelian surfaces','Q Chow/Betti; Q(i,sqrt(2)) tensor coordinates'),
    'primitive-cm':('primitive-cm','Jacobian of y squared equals x fifth minus one, four retained CM actions','Q Chow/Betti; Q(zeta5) tensor; actual marking retained'),
    'cutoff-spectral-mellin':('cutoff-spectral','actual Theory348 diffuse commutator, positive gap and retained fixed sector','normalized diffuse probability trace; positive spectral branch'),
    'elementary-expansion':('geometry','oriented path and composite triangle','Z'),
    'integral-thimble':('geometry','stored sphere in unramified total quadric family','Z; complex ambient'),
    'cubic-plane-family':('geometry','actual Theory329 cubic and directrix','Z intersections; Q equations'),
    'ordered-group':('poly-work2','actual41-route54-face graph','ordered free-group words; Z chains'),
    'native-deck':('poly-work2','original81-vertex integral complex and addressed metric','Z chains; Q metric/periods'),
    'affine-log-metric':('poly-work2','actual affine cubic cover on nonzero coordinates','complex tangent; real logarithmic metric'),
    'snc-compactification':('poly-work2','Fermat cubic threefold minus coordinate divisors','Q weight filtration; integral comparison pending'),
    'abelian-shear':('poly-work2','named square abelian surface E squared','Q group points; C Fourier; Haar probability trace'),
    'prefix-prism':('poly-work2','actual retained finite-prefix box and swept affine prism','Z chains; Q coordinates and side periods'),
    'exterior-syzygy':('poly-work2','actual retained integral cubical cochains','Z; general field Schreyer transfer pending'),
    'retained-choices':('poly-work2','actual1215-cell incidence with retained diagonal splitting','F2[epsilon]/epsilon squared; splitting choice retained')}

def fixture(case='gale'):
    family,receiver,coefficient=PROFILES[case]
    return dict(schema='Theory357NamedCaseInput-v1',case=case,family=family,receiver=receiver,
                coefficient=coefficient,native_realization='exact named case only',automatic_promotions=0)

def receive_packet(packet):
    if type(packet) is not dict or type(packet.get('case')) is not str or packet['case'] not in PROFILES:
        raise ValueError('explicit named receiver case')
    expected=fixture(packet['case'])
    if set(packet)!=set(expected) or any(packet[k]!=expected[k] for k in expected):
        raise ValueError('changed named receiver, coefficient or realization')
    if type(packet['automatic_promotions']) is not int:raise ValueError('literal zero promotion')
    case=packet['case']
    if packet['family']=='geometry':
        import theory357_geometry as module
        names={'gale':'gale_certificate','cm-switch':'cm_certificate',
               'elementary-expansion':'expansion_certificate','integral-thimble':'thimble_certificate',
               'cubic-plane-family':'cubic_plane_certificate'}
        value=getattr(module,names[case])()
        proof='campaign-code/theory357/geometry/early-derivations.md'
    elif packet['family']=='primitive-cm':
        from theory357_primitive_cm import certificate
        value=certificate();proof='campaign-code/theory357/primitive-cm/proof.md'
    elif packet['family']=='cutoff-spectral':
        from theory357_cutoff_spectral import certificate
        value=certificate();proof='theory357-discovery-followups.md'
    else:
        import theory357_poly_work2 as module
        names={'ordered-group':'group_probe','native-deck':'native_deck_probe',
               'affine-log-metric':'affine_metric_probe','snc-compactification':'compactification_probe',
               'abelian-shear':'abelian_metric_bridge_probe','prefix-prism':'prefix_probe',
               'exterior-syzygy':'exterior_probe','retained-choices':'retained_choices_probe'}
        value=module.serial(getattr(module,names[case])())
        proof='campaign-code/theory357/poly-work2/receiver-results.md'
    return dict(accepted=True,automatic_promotions=0,analysis=dict(result=dict(
        output_sort=OUTPUT_SORT,case=case,receiver=expected['receiver'],coefficient=expected['coefficient'],
        construction=value,proof=proof,automatic_promotions=0,
        authority='named finite exact constructor; receiver-local written realization and infinite analysis separate',
        generic_source_cast=False,universal_benchmark_discharge=False)))
