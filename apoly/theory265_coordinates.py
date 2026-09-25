"""Eighth-frame coordinate source-role contracts, never mathematical admission.

Each exact selected payload is retained. A publisher literal is explicitly a
declaration, not a proof; wrong or unavailable projections are withheld.
"""
import argparse
import ast
from collections import Counter
import gzip
import json
from fractions import Fraction
import theory265_bulk_selection as selection
selection.configure()
from theory263_bulk_selection import selected, BASELINE, MANIFEST
from theory257_adjudication import ROOT, canonical, digest, file_sha, install, json_data
from theory257_interfaces import json_pointer
from theory257_role_kernels import SnapshotSources, require

# id | extraction | source-local meaning | retained debt
CONTRACTS = dict((p[0],p[1:]) for p in (line.split('|') for line in '''
coord-sp4-adjacency-spectrum|/coordinates/1/values|Adjacency eigenvalue/multiplicity pairs (12,1),(2,24),(-4,15) of the 40-vertex Sp4(F3) Lagrangian graph.|Adjacency spectrum is not a Laplacian spectrum or native global building map.
coord-small-diagonal-hodge|/coordinates/2/values|Complex Hodge diamond of the small-diagonal blowup of E cubed.|Complex dimensions do not identify rational algebraic Hodge ranks or full Chow groups.
coord-elliptic-betti|elliptic|Rational singular Betti ranks 1,2,1 of E_tau with Im(tau)>0.|Same numeric profile as a complex of another degree type does not identify carriers.
coord-mbar08-s8-characters|s8|S8 character traces in codimensions0..5 of Mbar_0,8, in the declared22 cycle-type order.|Retain partition order and rational representation receiver; not integral torsion information.
coord-elliptic-three-graph-gram|/three_graph_Gram|Cup-product Gram of Gamma_0,Gamma_1,Gamma_2 in E squared.|Not the H,V,Delta Gram; generic End(E)=Z and the named graph basis remain essential.
coord-mbar08-times-e-betti|/product_coefficients|Kunneth Betti ranks of Mbar_0,8 times an elliptic curve in degrees0..12.|Product cohomology, not a new non-product Hodge realization.
coord-t197-rdic-b1-ollivier|/boxes/0/ollivier_nonlazy_distribution|Nonlazy Ollivier curvature0 on both edges of P3.|Half-lazy curvature is1/2, so laziness cannot be dropped; not Forman curvature.
coord-rdic-forman-means|/means|Mean unweighted Forman edge curvatures for P3^d,d=1..8.|Mean observer does not reconstruct curvature distribution or a conductance-flow law.
coord-open-flow-adapters|literal:apoly/theory198_campaign.py|Publisher-declared count8 of open comparison-layer adapters.|The cited cube lists five models, not eight adapter proofs; retain this as a literal census declaration only.
coord-t199-free-product-grid|free-grid|Von Neumann b1 values1-1/m-1/n for C_m*C_n,m,n=2..8, including the amenable2,2 case0.|Stabilizer-weighted L2 receiver is not bare quotient homology or arbitrary discrete-Lie rigidity.
coord-t199-index-six-cover|index-six|Index6 kernel F2 of C2*C3 to C2xC3, Euler-1,rank2,scaled b1=1.|These are the specified torsion-free finite-index group quantities, not a generic covolume argument.
coord-t199-cartan-standard|/standard/defect|Zero Cartan defect for the identity representation and L=identity.|A zero observer in this named standard case does not prove superrigidity for arbitrary representations.
coord-t199-cartan-contragredient|/contragredient/defect|Zero Cartan defect for contragredient rho with L(a1,a2,a3)=(-a3,-a2,-a1).|The reversed/sign-changed chamber map must be retained; equality of this vector with the standard vector is not carrier equality.
coord-t199-padic-p7|p7|Vertex counts for radius0..4 balls in the valence8 PGL2(Q7) tree.|Z-valued counts are not the local-field coefficients or a measurable boundary map.
coord-t200-observer-novikovshubin|capability|Publisher capability index3 and determinant/torsion flag0 for Novikov-Shubin.|The values are not an NS exponent or removal of analytic small-spectrum hypotheses.
coord-t201-a2-betti|/betti_even|Even etale Betti/Frobenius multiplicities1,2,2,1 of the A2 complete flag variety.|The coordinate axis is codimension; do not treat its four entries as four consecutive cohomological degrees.
coord-t202-ns|ns|NS exponents1/r,r=1..4 for d=(S-1)^r under the doubled-exponent convention.|Spectral distribution exponent is1/(2r), not1/r; arbitrary spectral systems are outside scope.
coord-t202-a2-points|a2points|Exact F_(2^r) point counts of P2 minus the F2-rational lines,r=1..7.|Counts and Frobenius weights do not construct the full GL3 cohomological representation.
coord-t202-soergel|soergel|One rank-one Soergel square summand in each shift-1,+1.|This is the native S2 bimodule relation, not an affine-flag derived sheaf functor.
coord-t228-cyclic-cut|cyclic|Length-four counts53432 initial histories,8770 closed histories,24508 addressed cut states,6190 C4 orbits,15738 new addresses.|Token necklaces lose partition-valued basepoints; no planar trace or cyclic equivariance of rewrite edges follows.
coord-t229-halo|literal:apoly/theory229_publication.py|Historical halo declaration15 open obligations,9 partial witnesses,4 structural attacks,0 discharges.|Four attacks is a publisher declaration, not four independently verified successful constructions; status is historical.
coord-t230-normalizer-groupoid|normalizer|Full32-element normalizer acting on8 objects gives256 arrows and order4 chamber stabilizer.|Do not erase isotropy or identify this finite receiver with parahoric geometry or global rigidity.
coord-t230-cech-perfect|cech|Finite-etale bounded-perfect descent equalizer dimensions2,1,differential rank1,square defect0,H1=0.|Exact Q to Q(sqrt2) finite model; not unbounded completed tensor/limit exchange.
coord-t230-lean|lean|Historical exported Lean declaration/theorem/unexpected-axiom counts59,29,0.|The archived receipt is not a fresh build or proof of all analytic/geometric claims.
coord-t232-Weil-Newton|weil|External base algebra dimension128,tame Weil order8,three Newton labels yield dimension3072 and384 inertia addresses.|External labels are not B(G,mu) and the finite Weil factor is not identified with geometric inertia.
coord-t232-replay|replay|Historical14-module deterministic equality receipt with14 exact comparisons and0 panel failures.|This source-role check does not rerun these modules or turn module count into theorem count.
coord-t233-adjudication|adjud|Historical47 search candidates partitioned35 admitted and12 retained,with18 separate false-identification controls.|The18 controls are a different population; source status does not authorize current admission.
coord-t233-halo|halo233|Historical15 obligations,12 scoped structural advances,0 hard discharges.|Structural advances are not independent benchmark solutions.
coord-t234-corpus|corpus|Archived counts38471 papers,2006 mirrored versions,2019 extractions,36 cards.|Different corpus populations and historical snapshot, not today's coverage or theorem authority.
coord-t234-campaign|campaign|Historical20 phase names,640 work addresses,and0 automatic promotions.|Administrative completeness is not640 independent mathematical families.
coord-t236-power|power|22673 tested modular power-map clients under modulus bound80 and exponent bound8.|All-Z/m tail-period theorem has its own source argument; this is not arbitrary noncommutative monoids or efficient factor discovery.
coord-t236-syndrome|literal:apoly/theory236_publication.py|Publisher profile for size2 quotient kernel,five hidden increments,loss0 versus2/5 bits.|Numerators0 and2 omit denominator5; static fibre size does not determine dynamic information loss.
coord-t236-circulant|circulant|Six integral-circulant orders and168 divisor-subset clients,plus a spectral-radius collision control.|Multiplicity-aware full spectra differ from radius; no graph isomorphism theorem follows.
coord-t237-trajectories|trajectories|Historical export367 records,1312 steps,431 rules,294 environment-valid records.|Raw records and shared families are not independent effective samples; censoring/leakage guards remain.
coord-t237-campaign|campaign|Historical28 phases,896 work addresses,and0 automatic promotions.|Administrative counts, not896 independent discoveries or proofs.
coord-t238-policy|policy|Recovered and checker-call rows for five59-client policies with budget24 per client.|Recoveries include conditional routes; not debt-free mathematical solutions or independent causal evidence.
coord-t238-c2|c2|Finite W(3,3) incidence graph:40 points,40 Lagrangians,160 flags,boundary rank79,H1 rank81,apartment length8,eight transvections.|These finite chain values do not globalize lattice actions or construct a measurable boundary.
coord-t239-search|search239|Historical50 rules,49 candidates,25 grounded,5 conditional,19 holes,and3 macro proposals.|The25+5+19 partition is candidate status, not proof authority; macros remain proposals.
coord-t240-exceptional-gram|gram240|64 signed exceptional generators,15 relations,rank49,intersections2,-14,98,and determinant exponent385.|Selected local semistable/split packet only; exponent385 means2^385,not determinant385 or integral saturation.
coord-t241-projector|literal:apoly/theory241_publication.py|Selected49-dimensional rational Chow summand from64 generators and15 relations,with Casimir coefficient1/128.|Basis-free descent preserves this selected packet; it does not manufacture cycles on unrelated Hodge loci.
coord-t243-mixed|literal:apoly/theory243_publication.py|Declared selected signed-Fermat tangent profile14 plane-motion dimensions,3 normals,5 observers,zero mixed block rank,and19305 monomial checks.|Full higher-order Hodge scheme remains open; one finite response profile is not all-order transport.
coord-t248-relative-regulator|literal:apoly/theory248_publication.py|Historical smooth split-family higher cycle and nonzero decomposable regulator with constant-unit collision boundary0.|This older constant-unit construction is distinct from new R-unit singularity; no retroactive boundary rewrite or indecomposability.
coord-t249-policy|policy249|274 canonical records,4 independent positive families,and0 learned updates.|Four is an effective-sample upper bound,not readiness for training; no model update was made.
coord-t251-w33-overlap|overlap|Named finite W(3,3) overlap slice has14 vertices,16 edges,one component,H1 rank3,and rank(k-I)=1.|Integral action-sensitive subgraph,not all building homology or a trivial kernel action.
coord-t251-weighted-fibre|literal:apoly/theory251_publication.py|Weights2,3 and exact nilpotence order3 of J/I for the named weighted centre fibre.|Same reduced support does not identify Cartesian fibres; retain graded ideals and stack/coarse distinction.
coord-t252-w33-normalizer|w33|Normalizer order32,image8,kernel4,eight apartments;subgraph20 vertices,24 edges,H1 rank5,K-fixed rank3,N-fixed rank0.|Native finite incidence inclusion; not an old-source action transfer or ambient rigidity theorem.
coord-t253-global-index|literal:apoly/theory253_publication.py|Frozen metadata index279787 records,235010 atlas,44315 grammar,462 coordinates,30 contracts,26 families,40 bound operations,202101 atlas rows missing specific carrier and receiver.|Visibility is not executability; missing metadata is not a wildcard and indexed counts do not count proved mechanisms.
'''.strip().splitlines()))


def shape(value):
    return [len(value)]+shape(value[0]) if isinstance(value,list) and value else [0] if isinstance(value,list) else []


def run(write=False):
    rows=[r for r in selected() if r['collection']=='coordinates']
    require({r['record_id'] for r in rows}==set(CONTRACTS),'coordinate allocation changed')
    s=SnapshotSources();out=[]
    for row in rows:
        rid=row['record_id'];p,occ=s.selected_occurrence(row);path=p['provenance']['path']
        kind,claim,debt=CONTRACTS[rid];refs=[];operands={}
        def at(ptr,filename=path):
            v=json_pointer(s.data(filename),ptr);refs.append(s.ref(filename,json_pointer=ptr));operands[filename+'#'+ptr]=v;return v
        def literal(filename):
            text=s.text(filename);tree=ast.parse(text)
            candidates=list(ast.walk(tree))
            matches=[]
            for n in candidates:
                if not isinstance(n,(ast.Call,ast.Tuple,ast.List)):continue
                args=n.args if isinstance(n,ast.Call) else n.elts
                aliases={rid}
                if rid=='coord-t253-global-index':aliases.add('global-index')
                if not any(isinstance(a,ast.Constant) and a.value in aliases for a in args):continue
                vals=[]
                for a in args:
                    try:vals.append(ast.literal_eval(a))
                    except (ValueError,TypeError):pass
                if p['values'] in vals:matches.append(n)
            require(len(matches)==1,'exact native publisher scalar declaration missing or ambiguous')
            n=matches[0];refs.append(s.ref(filename,line=n.lineno,end_line=n.end_lineno));return p['values']
        result={'schema':'Theory265CoordinateSourceRoleAdvisory-v1','record_id':rid,'collection':'coordinates','baseline_commit':BASELINE,'payload_sha256':row['payload_sha256'],'selected_payload':p,'source_ref':occ,'operative_claim':claim,'retained_debt':[debt],'automatic_promotions':0,'mathematical_claim_verified':False,'main_adjudication_status':'pending','individually_manually_reviewed':True,'executable':False}
        try:
            data=s.text(path) if path.endswith('.md') else s.data(path)
            field='source_sha256' if 'source_sha256' in p['provenance'] else 'source_digest'
            pin=p['provenance'][field];pk='raw-byte-sha256' if pin==s.pins[path] else 'embedded-semantic-digest' if isinstance(data,dict) and pin==data.get('digest') else None
            require(pk is not None,'native provenance mismatch')
            require(shape(p['values'])==p['shape'] and digest(p['values'])==p['raw_value_hash'],'shape/value hash mismatch')
            require(p['shape_hash'] in [digest(p['shape']),digest({'type':p['coordinate_type'],'shape':p['shape'],'symmetry':p['symmetry']}),digest({'coordinate_type':p['coordinate_type'],'shape':p['shape'],'symmetry':p['symmetry']})],'unknown historical shape hash')
            if kind.startswith('/'):value=at(kind)
            elif kind.startswith('literal:'):value=literal(kind.split(':',1)[1]);refs.append(s.ref(path))
            elif kind=='capability':
                pub='apoly/theory200_campaign.py';text=s.text(pub)
                require('transform_names = ["Betti", "CDF", "heat", "Novikov-Shubin", "determinant", "torsion"]' in text and '[index, int(name in ("determinant", "torsion"))]' in text,'capability publisher changed')
                refs.append(s.ref(pub,line=855,end_line=861));at('/ladder');value=[3,0]
            elif kind=='elliptic':
                h=at('/Hodge_numbers');value=[sum(x['h'] for x in h if x['p']+x['q']==i) for i in range(3)];require(at('/condition')=='Im(tau)>0','elliptic domain changed')
            elif kind=='s8':value=at('/characters_by_degree')
            elif kind=='free-grid':
                cs=at('/clients');require([x['group'] for x in cs]==[f'C_{m}*C_{n}' for m in range(2,9) for n in range(2,9)],'grid axis changed');value=[[cs[7*i+j]['free_product_betti']['b1'] for j in range(7)] for i in range(7)]
            elif kind=='index-six':value=[at('/'+k) for k in ['index','kernel_euler','kernel_free_rank','l2_scaling']]
            elif kind=='p7':
                cs=[x for x in at('/clients') if x['prime']==7];require([x['radius'] for x in cs]==list(range(5)),'radius order');value=[x['vertices'] for x in cs]
            elif kind=='ns':value=[str(x['alpha']) for x in at('/powers')]
            elif kind=='a2points':value=[x['points'] for x in at('/tower')]
            elif kind=='soergel':
                shifts=at('/graded_summands');require(sorted(shifts)==[-1,1],'shift law changed');value=[shifts.count(i) for i in [-1,1]]
            elif kind=='cyclic':value=[at('/length_four/'+k) for k in ['frozen_initial_histories','closed_frozen_histories','cyclic_address_completion']]+[at('/cyclic_orbits/count'),at('/length_four/new_cut_addresses')]
            elif kind=='normalizer':value=literal('apoly/theory230_publication.py');at('/LinkRestrictionWithNormalizerIsotropy/terminology_guard')
            elif kind=='cech':
                v=at('/bounded_perfect_solid_descent');value=v['degreewise_equalizer_dimensions']+[v['descended_differential_rank'],v['cech_chain_square_defect_rank'],v['descended_homology_dimensions'][1]]
            elif kind=='lean':value=[at('/declaration_count'),at('/theorem_count'),len(at('/unexpected_axioms'))]
            elif kind=='weil':value=[at('/EquivariantSheafCategory/algebra_dimension'),at('/WeilNewtonExtension/tame_Weil_order'),len(at('/WeilNewtonExtension/Newton_labels')),at('/WeilNewtonExtension/extended_algebra_dimension'),at('/WeilNewtonExtension/extended_inertia_addresses')]
            elif kind=='replay':
                ms=at('/modules');value=[len(ms),sum(x['result_equal'] and x['panel_equal'] for x in ms),sum(x['panel_failures'] for x in ms)]
            elif kind=='adjud':value=[at('/summary/'+k) for k in ['search_candidates','admitted','blocked_or_proposal','false_identifications_rejected']]
            elif kind=='halo233':value=[at('/summary/'+k) for k in ['hard_obligations','structural_advances','hard_discharges']]
            elif kind=='corpus':value=[at('/corpus_index/'+k) for k in ['papers','mirrored_versions','extractions','candidate_cards']]
            elif kind=='campaign':
                wr=at('/work_range');value=[len(at('/phase_names')),wr[1]-wr[0]+1,at('/automatic_promotions')]
            elif kind=='power':value=[at('/MonoidPowerMapTheorem/'+k) for k in ['clients','modulus_bound','exponent_bound']]
            elif kind=='circulant':value=literal('apoly/theory236_publication.py');at('/exact_pilots/IntegralCirculantSpectrum/guard')
            elif kind=='trajectories':value=[at('/statistics/'+k) for k in ['records','steps','rules','environment_valid']]
            elif kind=='policy':
                cs=at('/equal_budget_policy_comparison');require([x['policy'] for x in cs]==['flat','theory237-hierarchy','profuse-relaxation','learned-postcheck-triage','adaptive-hop-feedback'],'policy order changed');value=[[x[k] for x in cs] for k in ['recovered','checker_calls']]
            elif kind=='c2':value=[at('/FiniteC2Residue/'+k) for k in ['point_vertices','Lagrangian_line_vertices','flags','boundary_rank_over_Q','H1_dimension','chordless_apartment_length','symplectic_transvections_checked']]
            elif kind=='search239':value=[at('/rule_count'),at('/candidate_count')]+[at('/status_counts/'+k) for k in ['grounded-route','conditional-route','abductive-hole']]+[len(at('/macro_rule_candidates'))]
            elif kind=='gram240':
                require(at('/generators')=='D_bc=[Q_plus,b,c]-[Q_minus,b,c], 0<=b,c<8','generator grid changed');value=[64,at('/complete_intersection_relations/independent_relation_count'),at('/augmentation_Gram/rank')]+[at('/raw_intersections/'+k) for k in ['no_shared_root','one_shared_root','same_pair']]+[int(at('/augmentation_Gram/determinant').split('^')[1])]
            elif kind=='policy249':
                require(at('/model_update') is False,'model update state changed');value=[at('/canonical_records'),at('/independent_positive_families'),0]
            elif kind=='overlap':value=[at('/exact/slice/'+k) for k in ['vertices','edges','components','H1_rank','rank_k_minus_identity']]
            elif kind=='w33':value=[at('/exact/'+k) for k in ['normalizer_order','normalizer_image_order','pointwise_kernel_order','orbit_apartments']]+[at('/exact/subgraph/'+k) for k in ['vertices','edges','H1_rank','H1_K_invariants_over_Q','H1_N_invariants_over_Q']]
            else:raise ValueError('unhandled contract')
            require(value==p['values'],'source scalar projection differs')
            result.update(advisory_decision='supported-source-role',kernel_id='individually-scoped-coordinate-projection',support_sources=refs,native_operands=operands,extracted_values=value,record_role_verified=True,source_role_review_complete=True,provenance_field=field,pin_kind=pk,shape_and_value_hash_verified=True)
        except (ValueError,KeyError,TypeError,IndexError,AssertionError) as error:
            result.update(advisory_decision='withheld',reason=str(error),support_sources=refs,native_operands=operands,source_role_review_complete=False)
        out.append(result)
    require(all(s.verify_unchanged().values()),'source changed')
    packet={'schema':'Theory265CoordinateSourceRoleAdvisorySummary-v1','baseline_commit':BASELINE,'allocated':len(rows),'counts':dict(Counter(r['advisory_decision'] for r in out)),'records':out,'source_pins':s.pins,'selection_manifest':MANIFEST,'selection_manifest_sha256':file_sha(ROOT/MANIFEST),'code_sha256':file_sha(ROOT/'apoly/theory265_coordinates.py'),'main_adjudication_status':'pending','automatic_promotions':0,'mathematical_claims_verified':0}
    if write:
        path='adjudication/theory265/coordinate-role-decisions-v1.jsonl.gz';install(path,gzip.compress((''.join(canonical(r)+'\n' for r in out)).encode(),mtime=0));packet.update(records_path=path,records_sha256=file_sha(ROOT/path));install('theory265-bulk-coordinate-review.json',json_data(packet))
    print(json.dumps({'allocated':len(rows),'counts':packet['counts'],'withheld':[{'record_id':r['record_id'],'reason':r['reason']} for r in out if r['advisory_decision']=='withheld']},indent=2))
    return packet


if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--write',action='store_true');run(parser.parse_args().write)
