"""Exact source-role review of the final 44 historical coordinates.

Interpretations are individually authored against this frame's source fields.
This does not execute old mathematics or promote coordinate declarations.
"""
import argparse
import ast
from collections import Counter
import gzip
import json

import theory267_bulk_selection as selection
selection.configure()
from theory263_bulk_selection import selected, BASELINE, MANIFEST
from theory257_adjudication import ROOT, canonical, digest, file_sha, install, json_data
from theory257_interfaces import json_pointer
from theory257_role_kernels import SnapshotSources, require


# ID | source extraction | interpretation | retained debt | authority family
CONTRACTS = dict((p[0], p[1:]) for p in (line.split('|') for line in '''
coord-k7-rankone-lower|/coordinates/2/values|Lower bound one on rank-one local-system classes for the sampled K7 groupoid.|This is a lower bound on the sampled groupoid, not the complete representation census or the Sp4 stabilizer result.|mathematical-field
coord-perfect-rank-coneidentity|/coordinates/1/values|Two term ranks one and one of the identity cone in cohomological degrees zero and one.|Acyclicity is not a consequence of the rank vector alone; the identity differential matters.|mathematical-field
coord-perfect-cohomology-k3|/coordinates/5/values|Nonzero-cohomology support flags zero,one for the two-term K3 complex, whose H1 is O_K/3.|These are support flags, not Betti dimensions or free ranks; the torsion coefficient receiver cannot be erased.|mathematical-field
coord-t197-blowup-genus-euler-response|scalar:/euler_response_per_genus|Euler characteristic changes by minus two per unit genus of the smooth codimension-two curve center in an abelian-threefold blowup.|An affine response formula does not identify blowups with different centers or retain their full Hodge structure.|mathematical-field
coord-t197-rdic-b1-forman|/boxes/0/forman_distribution|Unweighted Forman edge curvature one occurs twice on the path-product divisor box B1.|Not the nonlazy or half-lazy Ollivier observer, and not a curvature-flow convergence certificate.|mathematical-field
coord-t197-rdic-b2-cd-three-halves|cdintervals|Three rational isolating intervals for the least Bakry-Emery K_(3/2) roots on the declared B2 vertex orbits.|Intervals with archived Sturm counts, not exact root values or K_infinity; preserve vertex-orbit ordering and operator normalization.|mathematical-field
coord-t197-gm-characteristic-polynomial|/characteristic_polynomial_original|Descending coefficients of the common monic degree-seven adjacency characteristic polynomial of the GM switching pair.|The same polynomial survives a change in connectedness and degree profile; it does not identify graphs.|mathematical-field
coord-t197-formal-cube-signature|formal-cubes|Distinct-label counts of formal C_n and D_n cube generators at n=1 through 6.|Label incidence is not a native Kan filler or proof that an RDIC cell complex is a fibrant concrete cubespace.|mathematical-field
coord-rdic-forman-d2|/enumerated_checks/1/distribution|Forman curvature/multiplicity pairs minus-three/four and minus-one/eight for B2=P3 squared.|Uniform unweighted graph required; published second-axis label omits the curvature field although both fields are stored.|mathematical-field
coord-c6-conductance-spectrum|/clients/0/spectrum_approx|Six floating eigenvalue diagnostics of the conductance-curvature linearization on C6 with fixed graph metric.|The near-zero float is not an exact zero certificate; the separate scale-kernel argument and fixed-metric guard remain.|numerical-diagnostic
coord-affine-cubes-rank1|/clients/0/cube_counts_n0_to_n4|Counts 3^(n+1) of all affine n-cubes in Z/3 for n=0 through 4.|Degenerate directions count; adding affine cubes changes path incidence and is not an identity of complexes.|mathematical-field
coord-weight-semantic-markov-conductance|conductance-tag|One-hot semantic tag for MarkovConductance in the ordered length,conductance,Forman type basis.|This is a type tag, not numerical edge weights; no implicit length/conductance/Forman conversion is licensed.|semantic-tag
coord-t3-ball-r4|/balls/3/degree_distribution|Degree/multiplicity pairs one/24 and three/22 in the radius-four trivalent-tree ball.|The 24 degree-one boundary vertices prevent inheritance of the infinite regular-tree curvature law without boundary estimates.|mathematical-field
coord-flow-comparison-models|count:/rows|Five declared flow-model rows separated by carrier,variable,curvature,distance,normalization,hypotheses and convergence mode.|A comparison-table census is not five equivalent flows or five proved convergence theorems.|administrative-receipt
coord-t199-rdic-curvature-d2|/dimensions/1/formula/distribution|The all-dimensional RDIC formula specializes at d=2 to curvature/multiplicity pairs minus-three/four and minus-one/eight.|The source formula retains unweighted product-graph hypotheses; the one-axis published metadata omits the stored two-field axis.|mathematical-field
coord-t200-cyclic-cdf-n128|cyclic128|C128 sampled-CDF error, maximum over the listed heat-time errors, and normalized log pseudodeterminant.|Floating diagnostics are not exact real certificates; the largest listed heat error is at t=0.1, not t=5 or a uniform-time bound.|numerical-diagnostic
coord-t200-tl-counts|tlcounts|Noncrossing Temperley-Lieb basis counts 1,2,5,14,42,132 for box degrees one through six.|These exact Catalan counts do not fix loop parameter, trace positivity, or completion of a planar algebra.|mathematical-field
coord-t201-tree-det|treedet|Stored numerical evaluations of the root-trace Laplacian determinant on (p+1)-regular trees for p=2,3,5.|The closed formula is separate; these floats are not exact algebraic values or L2 torsion without a declared acyclic complex.|numerical-diagnostic
coord-t201-gauss|gausstarget|Exact target magnitudes-squared p for the named quadratic additive-character Gauss sums at primes 3,5,7,11.|The source also stores floating sum checks; these integers are law targets, not rounded phases or incidence counts.|mathematical-field
coord-t202-mahler|mahler|Named Laurent-polynomial Mahler/FK determinant values for t-2,t^2-3t+1,(t-1)(t-2),t-1.|The golden value is stored approximately; unit-circle roots allow integrable log singularities but prevent bounded inverse.|numerical-diagnostic
coord-t229-mf343|mf343|512 root-labelled MF generators map to the rank-343 augmentation tensor with relation dimension169 in the very-general split octic fourfold client.|MF/Hochschild production and source-scoped existence do not supply the missing same-object Chow cycles and filtered period square.|mathematical-field
coord-t229-lean|lean|Archived Lean receipt counts 89 declarations,29 theorems,and zero unexpected axioms.|This review verifies the archived receipt binding, not a fresh build or the deeper geometric source claims.|archived-formal-receipt
coord-t230-smith|smith|The trace-nine involution defect has rank36 over Q,F2,F3,F5 in the declared integral normalizer-action receiver.|These are ranks, not the list of Smith factors; coefficient-stable observer obstruction does not give global Hecke realization.|mathematical-field
coord-t230-mf343|mutation|512 generators,343 augmentation rank,169 relation budget,two exceptional components and three missing native data kinds for the general-type octic client.|Missing Euler rows,exceptional Gram and projected Chern/cycle matrix remain inputs; scalar counts do not construct mutation.|mathematical-field
coord-t230-contragredient|contragredient|130 tested F3 Grassmannian objects and390 generator arrows with zero composition,involution,target failures under inverse-transpose duality.|A finite tested action groupoid is not schober braid pseudonaturality or an arbitrary-group action theorem.|mathematical-field
coord-t230-radon|radon|Rank-two Radon retract has idempotence defect zero with the categorical sign and one after erasing it.|The (-1)^(n-1) adjunction normalization and source microlocal receiver remain; a finite matrix is not the whole categorical comparison.|mathematical-field
coord-t231-hecke|hecke|Full,minimal,bare finite convolution module ranks256,128,64 with two-element full-to-minimal arrow fibres.|Base Z[1/3] does not invert2; averaging needs that extra localization,and minimal-to-bare loses an observer-visible summand.|mathematical-field
coord-t231-search|search|Archived bounded-search census215 inherited rules,41 new,256 total,35 candidates,six masks and eight hostile controls.|Rule and proposal counts neither prove constructions nor discharge remaining typed native inputs.|administrative-receipt
coord-t231-halo|halo231|Archived halo counts15 hard obligations,eight structural advances,and zero hard discharges.|Structural advances are not solved benchmarks and this old status is not silently reassigned to the current campaign.|administrative-receipt
coord-t231-corpus|literal:231|Publisher-declared source inventory seven pins,five marker families,four Wave31 markers and2002 mirrored versions.|This is historical source/marker inventory,not seven fresh exact-source reviews or2002 admitted mathematical mechanisms.|administrative-receipt
coord-t233-split-cycles|splitcycles|Ordered smooth split-octic family has512 plane addresses,rank343 signed primitive lattice,117649 Gram pairings and determinant2^2499.|2499 is the exponent; smooth squarefree split coefficients and labelled-cover descent guards remain,not arbitrary octic transport.|mathematical-field
coord-t233-boundary-bulk|boundarybulk|Degree-eight binary factors give augmentation rank7,tensor rank343,and normalized boundary-bulk Gram4096 times the geometric Gram.|The factor4096 is a normalization ratio,not an equality of pairings or convention-free objectwise Orlov identification.|mathematical-field
coord-t233-spherical|spherical|The elliptic skyscraper has Ext0=Ext1=1 and numerical twist power24 has lower-left entry24.|The value24 is a nonzero unipotent residual,not an order or an Ext dimension; full periodic schober coherence remains absent.|mathematical-field
coord-t233-solid|literal:233|The perfect almost-solid Koszul object K(pi) has two finite-free terms and one differential.|Object dualizability is the exchange guard; the profile does not license all nuclear objects or identify ordinary completion with E-locality.|mathematical-field
coord-t233-campaign|campaign|Archived Theory233 ledger has20 phases,640 work addresses and zero automatic promotions.|Work addresses and phases are administrative recovery units,not640 independent proved mathematical claims.|administrative-receipt
coord-t234-adjudication|adjudication|Archived44 candidates split34 admissions and10 retained/proposal statuses,with22 separately rejected false identifications.|The22 are not an additional disjoint candidate bucket and historical admission does not authorize current automatic promotion.|administrative-receipt
coord-t235-search|search|Archived407 inherited rules,72 new,479 total,63 candidates,nine masks and15 hostile controls.|Bounded proposal coverage is not semantic executability or receiver-local proof; all old guard debt remains.|administrative-receipt
coord-t236-tangent|tangent|The named centered hostile vector has squared normal residual2 while the supplied valid tangent has residual0 on the four-coordinate equality chart.|Centering and normalization alone do not imply tangent membership; these are finite supplied vectors,not general policy accuracy.|mathematical-field
coord-t238-reservoirs|reservoirs|Historical review portfolio has10 Pareto,six novelty,six uncertainty,five separator,five random-tail entries,total32.|These are allocated review reservoirs,not independent mathematical families,model accuracy or theorem production.|administrative-receipt
coord-t240-search|search240|Bounded wall-search census42 rules,41 candidates,22 grounded routes,four conditional routes and15 holes.|Grounded-route status remains a scoped construction proposal; named native realization and filtered comparison gates remain.|administrative-receipt
coord-t240-halo|halo240|Four-client historical halo records three strict Hodge gains,two selected input interfaces filled and zero hard discharges.|The two selected interfaces are RelativeChowSpecialization and SameCollisionLMHSInstantiation,not a general Hodge solution.|administrative-receipt
coord-t242-relative-projector|literal:242|On ordered distinct line-sharing plane incidence,alpha squared98 gives a rank-one rational Chow correspondence and the ordering cover has degree2.|The correspondence descends rationally,while its generator has sign monodromy; not the rank49 projector or integral indivisibility.|mathematical-field
coord-t242-search|search242|The frozen depth-four adapter slice has16 rules,14 routes,seven checked selected routes and seven conditional routes.|No-path is bounded by that slice and budget; checked local routes do not remove arbitrary-Hodge or filtered-comparison debt.|administrative-receipt
coord-t253-hpl-transfer|hpl|Coefficients through t^6 of t-(t^2+t^4-t^5)/(1+t-t^3) for the supplied coupled two-term transfer modulo t^7.|This exact rational-jet differential belongs to the named two-term retract,not a universal longer-chain HPL or native ETP filtration.|mathematical-field
'''.strip().splitlines()))


def shape(v):
    if not isinstance(v, list): return []
    if not v: return [0]
    shapes = [shape(x) for x in v]
    require(all(x == shapes[0] for x in shapes), 'ragged coordinate')
    return [len(v)] + shapes[0]


def run(write=False):
    rows = [r for r in selected() if r['collection'] == 'coordinates']
    require(len(rows) == 44 and {r['record_id'] for r in rows} == set(CONTRACTS), 'allocation changed')
    s = SnapshotSources(); out = []
    for row in rows:
        rid = row['record_id']; p, occurrence = s.selected_occurrence(row)
        path = p['provenance']['path']; mode, claim, debt, role = CONTRACTS[rid]
        refs = []; operands = {}
        def at(pointer, filename=path):
            value = json_pointer(s.data(filename), pointer)
            refs.append(s.ref(filename, json_pointer=pointer))
            operands[filename+'#'+pointer] = value
            return value
        def literal(theory):
            filename = f'apoly/theory{theory}_publication.py'
            hits=[]
            for node in ast.walk(ast.parse(s.text(filename))):
                if not isinstance(node, ast.Call): continue
                if not any(isinstance(a,ast.Constant) and a.value == rid for a in node.args): continue
                vals=[]
                for a in node.args:
                    try: vals.append(ast.literal_eval(a))
                    except (ValueError,TypeError): pass
                if p['values'] in vals: hits.append(node)
            require(len(hits)==1,'exact publisher literal absent or nonunique')
            n=hits[0]; refs.append(s.ref(filename,line=n.lineno,end_line=n.end_lineno)); refs.append(s.ref(path))
            return p['values']
        result = {'schema':'Theory267CoordinateSourceRoleAdvisory-v1',
            'record_id':rid,'collection':'coordinates','baseline_commit':BASELINE,
            'payload_sha256':row['payload_sha256'],'selected_payload':p,'source_ref':occurrence,
            'operative_claim':claim,'argument':claim,'retained_debt':[debt],
            'source_role_family':role,'mathematical_claim_verified':False,
            'main_adjudication_status':'pending','automatic_promotions':0,
            'individually_manually_reviewed':True,'executable':False,
            'source_role_only':True,'old_evidence_rewritten':False}
        try:
            d=s.text(path) if path.endswith('.md') else s.data(path)
            field='source_sha256' if 'source_sha256' in p['provenance'] else 'source_digest'
            pin=p['provenance'][field]
            pin_kind='raw-byte-sha256' if pin==s.pins[path] else 'embedded-semantic-digest' if isinstance(d,dict) and pin==d.get('digest') else None
            require(pin_kind is not None,'native provenance mismatch')
            require(shape(p['values'])==p['shape'] and digest(p['values'])==p['raw_value_hash'],'shape/value mismatch')
            require(p['shape_hash'] in [digest(p['shape']),digest({'type':p['coordinate_type'],'shape':p['shape'],'symmetry':p['symmetry']}),digest({'coordinate_type':p['coordinate_type'],'shape':p['shape'],'symmetry':p['symmetry']})],'unknown shape hash')
            if mode.startswith('/'): value=at(mode)
            elif mode.startswith('scalar:'): value=[at(mode[7:])]
            elif mode.startswith('count:'): value=[len(at(mode[6:]))]
            elif mode.startswith('literal:'):
                value=literal(mode.split(':')[1]);result['binding_strength']='publisher literal plus source interpretation, not new mathematical extraction'
            elif mode=='cdintervals': value=[x['CD_three_halves']['isolating_interval'] for x in at('/boxes/1/bakry_emery_vertex_orbits')]
            elif mode=='formal-cubes': value=[[x['C_distinct_labels'],x['D_distinct_labels']] for x in at('/native_low_rank_check')]
            elif mode=='conductance-tag':
                require([x['type'] for x in at('/types')]==['MetricLength','MarkovConductance','FormanCellWeight'],'semantic type order changed');value=[0,1,0]
            elif mode=='cyclic128':
                r=at('/rows/4');require(r['n']==128,'wrong cyclic cover');value=[r['cdf_sup_grid_error'],max(x['error'] for x in r['heat']),r['normalized_log_pseudodeterminant']]
                result['maximum_heat_error_time']=max(r['heat'],key=lambda x:x['error'])['t']
            elif mode=='tlcounts': value=[x['basis_count'] for x in at('/basis_counts')]
            elif mode=='treedet': value=[at('/controls/'+str(k)) for k in (2,3,5)]
            elif mode=='gausstarget':
                require(at('/law')=='|sum_x psi(x^2)|^2=p for odd prime p','Gauss law changed');value=[x['p'] for x in at('/rows')]
                refs.append(s.ref('apoly/theory201_campaign.py',line=915));result['binding_strength']='exact target law, not floating computed sum'
            elif mode=='mahler':
                value=[at('/fk_determinant','theory202-laurent-'+tag+'.json') for tag in ('linear-two','golden-reciprocal','mixed-unit','cyclotomic-one')]
                refs.append(s.ref('apoly/theory202_math.py',line=116,end_line=138));refs.append(s.ref(path))
            elif mode=='mf343': value=[at('/primitive_MF_passage/'+k) for k in ('root_labelled_factorizations','target_augmentation_tensor_rank','relation_kernel_dimension')]
            elif mode=='lean': value=[at('/declaration_count'),at('/theorem_count'),len(at('/unexpected_axioms'))]
            elif mode=='smith':
                root='/LinkRestrictionWithNormalizerIsotropy/action_groupoid/'
                value=[at(root+'trace9_defect_rank')]+[at(root+'trace9_modular_ranks/'+str(k)) for k in (2,3,5)]
            elif mode=='mutation':
                r=at('/Orlov_Euler_projection/rank343_client');value=[r['input_generators'],r['augmentation_rank'],r['input_generators']-r['augmentation_rank'],r['exceptional_components'],len(r['missing_native_data'])]
            elif mode=='contragredient': value=[at('/contragredient_action_groupoid/'+k) for k in ('objects','arrows_tested','composition_failures','involution_failures','target_failures')]
            elif mode=='radon': value=[at('/AdjunctionRetractProjector/n2_exact_control/'+k) for k in ('idempotence_defect_rank','sign_erased_idempotence_defect_rank')]
            elif mode=='hecke': value=[at('/FullToMinimalConvolution/full/arrows'),at('/FullToMinimalConvolution/minimal/arrows'),at('/MinimalToBareResidual/bare/arrows'),at('/FullToMinimalConvolution/kernel/arrow_fibre_sizes')[0]]
            elif mode=='search': value=[at('/'+k) for k in ('inherited_rule_count','new_rule_count','rule_count','retained_candidate_count')]+[len(at('/masked_recovery')),len(at('/hostile_erasure_controls'))]
            elif mode=='halo231': value=[at('/summary/'+k) for k in ('hard_obligations','structural_advances','hard_discharges')]
            elif mode=='splitcycles':
                dist=at('/FlatPrimitiveLocalSystem/geometric_Gram_distribution');det=at('/FlatPrimitiveLocalSystem/determinant');require(det=='2^2499=8^833','determinant convention changed')
                value=[at('/OrderedRootSplitFamily/plane_families'),at('/FlatPrimitiveLocalSystem/rank'),sum(dist.values()),2499]
            elif mode=='boundarybulk':
                r=at('/BinaryBoundaryBulk');value=[len(r['normalized_evaluation_matrix']),r['rank'],at('/TensorBoundaryBulk/rank'),at('/TensorBoundaryBulk/geometric_to_boundary_bulk_ratio')]
            elif mode=='spherical': value=[at('/EllipticSphericalClient/Ext_dimensions/0'),at('/EllipticSphericalClient/Ext_dimensions/1'),at('/SchoberAttachmentVerdict/periodicity_test/T_power_24/1/0')]
            elif mode=='campaign':
                a,b=at('/work_range');value=[len(at('/phase_names')),b-a+1,at('/automatic_promotions')]
            elif mode=='adjudication': value=[at('/summary/'+k) for k in ('search_candidates','admitted','blocked_or_proposal','false_identifications_rejected')]
            elif mode=='tangent': value=[at('/exact_pilots/PolicyTangentGate/centered_non_tangent/squared_normal_residual'),at('/exact_pilots/PolicyTangentGate/valid_tangent/constraint_residual')]
            elif mode=='reservoirs': value=[at('/reservoir_counts/'+k) for k in ('pareto','novelty','uncertainty','separator','random-tail')]+[len(at('/retained_reservoirs'))]
            elif mode=='search240': value=[at('/rule_count'),at('/candidate_count')]+[at('/status_counts/'+k) for k in ('grounded-route','conditional-route','abductive-hole')]
            elif mode=='halo240':
                delta=at('/decisive_input_delta');filled=[k for k,v in delta.items() if v.startswith('filled')]
                require(set(filled)=={'RelativeChowSpecialization','SameCollisionLMHSInstantiation'},'selected filled interfaces changed')
                value=[len(at('/clients')),at('/strict_Hodge_gains'),len(filled),at('/hard_discharges')]
            elif mode=='search242':
                routes=at('/routes');counts=Counter(x['status'] for x in routes);value=[at('/rule_count'),len(routes),counts['checked-route'],counts['conditional-candidate']]
            elif mode=='hpl':
                require('D_H=t−(t²+t⁴−t⁵)/(1+t−t³)' in d,'named transferred differential changed')
                # Expanding the named source rational differential:
                # t(1+t-t^3) - (t^2+t^4-t^5) = t-2t^4+t^5.
                rhs=[0,1,0,0,-2,1,0];value=[]
                for j in range(7): value.append(rhs[j]-(value[j-1] if j>=1 else 0)+(value[j-3] if j>=3 else 0))
                refs.append(s.ref(path,line=35,end_line=55));result['binding_strength']='exact coefficient recurrence of the named source rational differential'
            else: raise ValueError('unimplemented source contract')
            require(value==p['values'],'source scalar projection differs')
            if role=='numerical-diagnostic': result['authority_clamp']='stored floating diagnostics; not exact real or uniform analytic certification'
            if rid in ('coord-rdic-forman-d2','coord-t199-rdic-curvature-d2'):
                result['axis_metadata_warning']='published axes omit one stored field; operative pairs explicitly mean curvature,multiplicity'
                result['operative_field_axis']=['curvature','multiplicity']
            result.update(advisory_decision='supported-source-role',kernel_id='individually-scoped-coordinate-projection',support_sources=refs,native_operands=operands,extracted_values=value,record_role_verified=True,source_role_review_complete=True,provenance_field=field,pin_kind=pin_kind,shape_and_value_hash_verified=True)
        except (ValueError,KeyError,TypeError,IndexError,AssertionError) as error:
            result.update(advisory_decision='withheld',reason=str(error),support_sources=refs,native_operands=operands,source_role_review_complete=False)
        out.append(result)
    require(all(s.verify_unchanged().values()),'source changed during review')
    packet={'schema':'Theory267CoordinateSourceRoleAdvisorySummary-v1','baseline_commit':BASELINE,
        'allocated':len(rows),'counts':dict(Counter(r['advisory_decision'] for r in out)),
        'role_counts':dict(Counter(r['source_role_family'] for r in out)),
        'records':out,'source_pins':s.pins,'selection_manifest':MANIFEST,
        'selection_manifest_sha256':file_sha(ROOT/MANIFEST),
        'code_sha256':file_sha(ROOT/'apoly/theory267_bulk_review_coordinates.py'),
        'main_adjudication_status':'pending','automatic_promotions':0,'mathematical_claims_verified':0,
        'source_role_only':True,'recomputed_historical_mathematics':False}
    if write:
        path='adjudication/theory267/coordinate-role-decisions-v1.jsonl.gz'
        install(path,gzip.compress(''.join(canonical(r)+'\n' for r in out).encode(),mtime=0))
        packet.update(records_path=path,records_sha256=file_sha(ROOT/path))
        install('theory267-bulk-coordinate-review.json',json_data(packet))
    print(json.dumps({'allocated':len(rows),'counts':packet['counts'],'roles':packet['role_counts'],
        'withheld':[{'record_id':r['record_id'],'reason':r['reason']} for r in out if r['advisory_decision']=='withheld']},indent=2))
    return packet


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--write',action='store_true')
    run(parser.parse_args().write)
