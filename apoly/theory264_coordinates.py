"""Individually scoped coordinate source projections for the seventh frame.

No historical experiment or theorem is replayed. Numerical values are checked
against actual source addresses; declarations and approximations stay typed.
"""
from collections import Counter
import argparse
import gzip
import hashlib
import json
import theory264_bulk_selection as selection
selection.configure()
from theory263_bulk_selection import selected, BASELINE, MANIFEST
from theory257_adjudication import ROOT, file_sha, install, json_data, canonical
from theory257_interfaces import json_pointer
from theory257_role_kernels import SnapshotSources, require

# Exact pointers plus scope/debt read from the underlying receiver packet.
CONTRACTS = {
'coord-s8-specht-dimensions': ('/Specht_dimensions', 'Dimensions of the 22 S8 Specht modules in the pinned partition order.', 'Characteristic-zero representation dimensions, not integral torsion data.'),
'coord-ppav-blowup-hodge': ('/Hodge_diamond', 'Hodge diamond of the blowup of a principally polarized abelian threefold in a smooth transverse genus-seven theta-intersection curve.', 'Complex Hodge dimensions do not infer rational Hodge-class ranks.'),
'coord-ppav-ambient-hodge': ('/ambient_hodge', 'Hodge diamond of the ambient complex abelian threefold.', 'Keep ambient and blowup receivers distinct; no rational cycle-rank inference.'),
'coord-k7-support-wall': ('k7', 'Support-word and unsigned-failure counts at contraction parameters -2,-1,0,1,2.', 'Support changes with contraction; signed identities hold but full A-infinity comparison morphisms were not constructed.'),
'coord-t197-k3fiber-euler': (['/comparison/common_euler'], 'Euler characteristic of the common [1,2,1] special-fibre exterior homology profile.', 'Noncanonical graded-k-algebra comparison at k=O_K/(3), not an integral or canonical Hodge equivalence.'),
'coord-t197-rdic-b2-forman': ('/boxes/1/forman_distribution', 'Unweighted Forman curvature/multiplicity pairs on P3 squared.', 'Not Ollivier or Bakry-Emery curvature.'),
'coord-rdic-forman-d5': ('/enumerated_checks/4/distribution', 'Forman curvature/multiplicity pairs on P3 to the fifth power, 810 edges.', 'Restore the missing field axis [curvature,multiplicity]; same d5 family as the Theory199 coordinate, not independent evidence.'),
'coord-rdic-forman-variances': ('/variances', 'Rational edge-weighted Forman variances for P3^d, d=1..8.', 'Finite named graph family; not arbitrary-graph curvature.'),
'coord-rdic-edge-counts': ('/edges', 'Edge counts of P3^d for d=1..8.', 'Integer graph cardinalities, not cohomological dimensions.'),
'coord-t199-rdic-curvature-d5': ('/dimensions/4/formula/distribution', 'Forman curvature/multiplicity distribution for P3^5.', 'Restore missing field axis; repeats the Theory198 d5 family, not independent evidence.'),
'coord-t199-psl2-chain-dim': (['/chain_trace_dimensions/C0','/chain_trace_dimensions/C1'], 'Stabilizer-weighted von Neumann chain dimensions for the Bass-Serre tree of C2*C3.', 'Trace dimensions 5/6 and 1 are not bare quotient chain cardinalities.'),
'coord-t199-finite-groupoid-isotropy': (['/stabilizer_orders/f','/stabilizer_orders/a','/stabilizer_orders/b'], 'Isotropy orders of the three named objects f,a,b in the finite action groupoid.', 'Do not replace the groupoid and six arrows by its coarse orbit set.'),
'coord-t199-fano-automorphisms': (['/type_preserving'], 'Order of the type-preserving automorphism group GL3(F2)=PGL3(F2) of the Fano building.', 'Not type-swapping automorphisms or arbitrary-building globalization.'),
'coord-t199-a2-horn': (['/shared_chambers','/overlap_mismatches'], 'Three shared chambers and three mismatches for the named A2 overlap horn.', 'Local incidence-preserving maps do not glue; this is a hostile nonfiller.'),
'coord-t200-l2-controls': (['/group_control/beta1_free_product','/controls/1/exact','/controls/2/exact','/controls/3/exact'], 'Source-authorized free-product L2 controls C2*C3,A3*A3,A4*A4,Ainf*Ainf.', 'Tube/quasi-regular symmetric-enveloping receiver and source theorem hypotheses retained; not all standard invariants.'),
'coord-t200-observer-cdf': ('capability', 'Declared CDF capability index 1 and determinant/torsion guard flag 0.', 'Publisher enumeration metadata, not a spectral estimate; flag 0 does not remove analytic hypotheses.'),
'coord-t200-observer-heat': ('capability', 'Declared heat capability index 2 and determinant/torsion guard flag 0.', 'Publisher enumeration metadata, not heat-trace convergence; flag 0 does not remove analytic hypotheses.'),
'coord-t201-steinberg': ('steinberg', 'Dimensions q of the GL2(Fq) Steinberg representations for q=2,3,5.', 'Values encode only dimensions, despite the broader observer label mentioning character histograms.'),
'coord-t202-k7-cone': (['/mapping_cone_homology/H0','/mapping_cone_homology/H1','/mapping_cone_homology/H2'], 'Homology dimensions of the finite K7-to-TL graph mapping cone.', 'These dimensions do not assert integral torsion-freeness or a two-face/annular categorical extension.'),
'coord-t202-satake': ('satake', 'Four stored numerical complex samples of normalized spherical eigenvalues.', 'Floating real/imaginary values are approximate, not exact complex scalars; normalization and parameter guards persist.'),
'coord-t229-cy-gram': ('cy', 'One-factor augmentation determinant 8 and four-tensor determinant exponent 1372.', 'Fourfold means four tensor factors on the named octic sixfold, not a geometric fourfold; determinant does not supply full Hodge span.'),
'coord-t229-search': ('search', 'Historical rule and retained-candidate counts plus masked-recovery count.', 'Metadata is neither proof count nor independent mathematical families.'),
'coord-t229-corpus': ('corpus229', 'Historical declared source, wave, reader-report, and role counts [8,4,3,5].', 'Reader count 3 is a pinned publisher declaration, not independently audited report completion; no deep-read count inferred.'),
'coord-t230-db-transgression': ('db230', 'Boundary rank1, Euler detector value2, and degree1 of the even dual-number negative-cyclic transgression.', 'Even normalized square-zero receiver only; no degree-zero lift or full DB chain comparison.'),
'coord-t230-beta-defect': ('beta', 'Formal square-zero raw defect rank1, corrected linear/quadratic ranks0, and seven checked logarithmic cocycle degrees.', 'Formal gamma/beta shadow, not analytic convergence or geometric shrinking.'),
'coord-t231-db-companion': ('db231', 'Even product-closed normalized companion dimensions [1,3,2] and b2/B1 ranks [1,1].', 'Finite six-generator complex, not full arbitrary-parity DB mixed comparison.'),
'coord-t232-schober': ('schober', 'Finite indexed-category counts and D48 sign-cocycle triple/control counts.', 'Finite Vect_Q pseudofunctor coherence does not construct a geometric schober; finite-dimensional bidual guard retained.'),
'coord-t233-search': ('search', 'Historical rule/candidate/masked/hostile counts.', 'Typed proposal and control metadata, not theorem or independent-sample counts.'),
'coord-t234-lean': ('lean', 'Historical recorded declaration/theorem/unexpected-axiom counts.', 'No old build replay; the receipt is not a kernel proof of every geometric receiver claim.'),
'coord-t235-AKS-firewall': ('aks', 'Three composite survivors 341,561,645 of the named single-fold screen below700.', 'Missing AKS order, coprimality, range and perfect-power guards; not counterexamples to AKS.'),
'coord-t235-A1-response': (['/A1VanishingResponse/rank343_block/smooth_rank','/A1VanishingResponse/rank343_block/raw_collision_rank','/A1VanishingResponse/rank343_block/jet_completed_rank','/A1VanishingResponse/monodromy_on_vanishing_line'], 'Ranks of the selected rank343 block with an A1 value/vanishing two-point factor.', 'The total octic-fourfold singularity is not A1; no global Hodge correspondence inferred.'),
'coord-t235-adjudication': ('adjudication', 'Historical source/search candidate and rejection counts.', 'Manual-ledger metadata, not mathematical independence or current admissions.'),
'coord-t236-monoid': ('monoid', '199 finite modulus clients and the four idempotents/two factor witnesses at modulus15.', 'Nontrivial idempotents give factors; their efficient discovery is not supplied.'),
'coord-t236-cdga': ('/exact_pilots/StrictCDGAQuotient/word_length_counts_below_four', 'Word-length counts through degree3 in the strict quotient by fourth-power augmentation ideal.', 'The length4 d-squared obstruction is killed in this quotient; no full native geometric filler follows.'),
'coord-t238-kpi': ('kpi', 'Six finite 3-adic tower stages and rank-one H0,H1,Tor1 special-fibre data.', 'Noetherian principal-ideal WPR algebraic completion; not a solid/condensed completion comparison.'),
'coord-t239-augmentation-monodromy': (['/split_octic_equivariant_descent/triple_lattice_rank','/split_octic_equivariant_descent/triple_invariant_rank_under_S8_cubed','/split_octic_equivariant_descent/scaled_triple_gram_determinant_exponent'], 'Rank343 triple augmentation lattice, zero full-S8^3 invariants, scaled determinant exponent2499.', 'Monodromy is source-scoped; zero invariant sections do not erase the descended algebraic sub-local-system.'),
'coord-t239-corpus': ('corpus239', 'Historical corpus, rejection, method, and composition counts.', 'Metadata, not distinct theorem or deep-read counts.'),
'coord-t240-collision-spectrum': (['/local_singularity/Milnor_number','/vanishing_spectrum/minus_one_eigenspace_dimension','/vanishing_spectrum/minus_one_Jacobian_degree_bands/4','/vanishing_spectrum/minus_one_Jacobian_degree_bands/12','/vanishing_spectrum/minus_one_Jacobian_degree_bands/20','/cycle_monodromy/anti_invariant_rank','/cycle_monodromy/unresolved_minus_one_complement'], 'Same-collision Milnor/spectrum/selected-cycle ranks and degree bands.', 'Rank49 selected algebraic sector is not all rank301 minus-one eigenspace; complement is unresolved, not proved transcendental.'),
'coord-t242-hessian': ('hessian', 'Three selected directions, polarized Hessian rank5, and pure-complement length5.', 'Selected pure-W second response, not the mixed-incidence or full nonlinear Hodge scheme.'),
'coord-t242-sign-fold': ('signfold', 'C8/C4/C2 orders and selected Chow/deck-minus/complement ranks49/301/252.', 'Named nested collision covers only; sign loss and 2-primary information retained; not global ordered-plane cover identification.'),
'coord-t243-period-metric': ('period', 'C8 size, Laplacian rank7, selected rank49, three intersections, and bilinear signature25/24.', 'Hermitian frame Gram differs from Q-bilinear intersection; Q(zeta16) root phase and missing oriented rational ray map remain.'),
'coord-t244-cone-line-gram': (['/cone_intersections/same_line','/cone_intersections/one_shared_root','/cone_intersections/no_shared_root'], 'Three exceptional cone intersections98,-14,2 on the named local receiver.', 'Not a global Chow producer or labelled thimble comparison.'),
'coord-t245-global-join-ranks': (['/known_rational_ranks/selected_old_plane_packet','/known_rational_ranks/line_span','/known_rational_ranks/surface_hodge_divisors','/known_rational_ranks/all_root_augmentation_times_divisors'], 'Named fixed-Fermat smooth split-family join ranks49,127,175,1225.', 'Not general nonsplit transport or a universal rational Hodge spanning statement.'),
'coord-t245-global-join-pairing': ('join', 'Same/different-root plane intersections, three difference intersections, and residual square84.', 'Mixed-intersection law on the named smooth split receiver, not a general-family period comparison.'),
'coord-t245-benchmark': ('benchmark', 'Historical 15 open hard obligations, zero hard discharges, one strict scoped Hodge advance.', 'Historical status at Theory245, not current status or a standing-client discharge.'),
'coord-t246-ivhs': (['/coefficient/integer','/coefficient/eta_power','/check_count'], 'Exact nonzero IVHS witness coefficient256 eta^3 with eta^8=-1, six finite checks.', 'One genuinely mixed octic deformation; not all deformations or all-order persistence.'),
'coord-t249-surface-gram': ('gram', 'Integral presented rank-two Gram entries8,8,-16, determinant-192, Smith8,24.', 'No full Neron-Severi saturation, primitivity, geometric genus, curve smoothness, or universal Hodge claim.'),
}


def run(write=False):
    rows = [r for r in selected() if r['collection'] == 'coordinates']
    require({r['record_id'] for r in rows} == set(CONTRACTS), 'coordinate allocation changed')
    s = SnapshotSources(); output=[]; errors=[]
    for row in rows:
        rid=row['record_id']; p,occ=s.selected_occurrence(row)
        path=p['provenance']['path']; kind,claim,debt=CONTRACTS[rid]
        refs=[]; operands={}
        def at(ptr, filename=path):
            v=json_pointer(s.data(filename),ptr)
            refs.append(s.ref(filename,json_pointer=ptr)); operands[filename+'#'+ptr]=v
            return v
        def anchor(filename,needle):
            text=s.text(filename); require(needle in text,'missing anchor '+needle)
            refs.append(s.ref(filename,line=text[:text.index(needle)].count('\n')+1,
                              exact_text=needle,passage_sha256=hashlib.sha256(needle.encode()).hexdigest()))
        try:
            if isinstance(kind,list): value=[at(x) for x in kind]
            elif kind.startswith('/'): value=at(kind)
            elif kind=='k7': value=[[x['support_words'],x['unsigned_failures']] for x in at('/profiles')]
            elif kind=='capability':
                anchor('apoly/theory200_campaign.py','transform_names = ["Betti", "CDF", "heat", "Novikov-Shubin", "determinant", "torsion"]')
                anchor('apoly/theory200_campaign.py','[index, int(name in ("determinant", "torsion"))]')
                at('/ladder'); value=[1 if rid.endswith('cdf') else 2,0]
            elif kind=='steinberg': value=[x['steinberg_dimension'] for x in at('/rows')]
            elif kind=='satake': value=[x['normalized_spherical_eigenvalue'] for x in at('/clients')]
            elif kind=='cy':
                value=[at('/Calabi_Yau_MF_to_Chow/augmentation_Gram_determinant'),int(at('/Calabi_Yau_MF_to_Chow/fourfold_tensor_Gram_determinant').split('^')[1])]
            elif kind=='search':
                value=[at('/inherited_rule_count'),at('/new_rule_count'),at('/rule_count'),len(at('/retained_candidates')),len(at('/masked_recovery'))]
                if rid.startswith('coord-t233'): value.append(len(at('/hostile_erasure_controls')))
            elif kind=='corpus229':
                value=[len(at('/source_pins')),len(at('/wave31')),3,len(at('/roles'))]
                anchor('apoly/theory229_publication.py','[8, 4, 3, 5]')
            elif kind=='db230':
                require(at('/positive_transgression/class')=='nonzero class [omega_r] in relative HN_1','degree changed')
                value=[at('/dual_number_exact_control/boundary_rank'),at('/dual_number_exact_control/detector_on_omega'),1]
            elif kind=='beta':
                value=[at('/square_zero_control/raw_tensor_Hodge_defect_rank'),at('/square_zero_control/corrected_linear_term_rank'),at('/square_zero_control/corrected_quadratic_term_rank'),len(at('/formal_beta/log_cocycle_degrees'))]
            elif kind=='db231':
                value=[len(at('/EvenProductClosedCompanion/basis/'+d)) for d in ['C0','C1','C2']]
                require(at('/EvenProductClosedCompanion/b2')==[[-1,-1],[1,1],[1,1]],'b2 changed')
                require(at('/EvenProductClosedCompanion/B1')==[[0,1,-1],[0,-1,1]],'B1 changed')
                value += [1,1]
            elif kind=='schober':
                value=[at('/IndexedCategories/'+k) for k in ['category_count','simple_objects_per_category','total_simple_addresses']]
                table=at('/DicyclicProjectiveCoherence/table');require(len(table)==48 and all(len(x)==48 for x in table),'D48 changed')
                value += [48**3,at('/DicyclicProjectiveCoherence/minus_one_entries'),at('/HostileControl/cocycle_failures')]
            elif kind=='lean': value=[at('/declaration_count'),at('/theorem_count'),len(at('/unexpected_axioms'))]
            elif kind=='aks':
                composites=at('/AKSFirewall/passing_composites');value=[len(composites)]+composites
            elif kind=='adjudication': value=[at('/summary/'+k) for k in ['search_candidates','corpus_candidates','admitted_search','blocked_or_proposal_search','false_identifications_rejected']]
            elif kind=='monoid':
                clients=at('/MonoidZeroFactorization/clients');c=next(x for x in clients if x['n']==15)
                value=[len(clients),len(c['idempotents']),len(c['factor_witnesses'])]
            elif kind=='kpi':
                require(at('/WPRDerivedKPi/Tor1_transport')=='identity on the degree-one F3 generator','Tor transport changed')
                value=[len(at('/WPRDerivedKPi/finite_tower')),at('/WPRDerivedKPi/special_fibre_H0'),at('/WPRDerivedKPi/special_fibre_H1'),1]
            elif kind=='corpus239': value=[at('/paper_count')]+[len(at('/'+k)) for k in ['explicit_rejections','strongest_methods','cross_paper_compositions']]
            elif kind=='hessian': value=[len(at('/directions')),at('/polarized_rank'),at('/pure_complement_length')]
            elif kind=='signfold':
                require(at('/nested_cover/kernel_action')=='ker(C8->C2)=C4 acts trivially on selected L','cover changed')
                value=[8,4,2]+[at('/sign_projector_complement/'+k) for k in ['Chow_projector_rank','deck_minus_rank','complement_rank_full']]
            elif kind=='period':
                require('L_C8' in at('/cycle_laplacian_relation'),'cycle changed')
                value=[8,at('/cycle_laplacian_rank'),at('/rank')]+[at('/raw_intersections/'+k) for k in ['same','one_address_equal','neither_equal']]+at('/bilinear_without_conjugation_signature')
            elif kind=='join':
                value=[at('/root_pairing_line/'+k) for k in ['same','different']]+[at('/difference_line_gram/'+k) for k in ['same','one_shared_root','no_shared_root']]+[int(at('/cross_pair_witness/orthogonal_residual_square'))]
            elif kind=='benchmark':
                anchor(path,'zero hard discharges');anchor(path,'one strict scoped advance')
                anchor('apoly/theory245_publication.py','[15, 0, 1]');value=[15,0,1]
            elif kind=='gram':
                value=[at('/intersection_numbers/'+k) for k in ['h_square','h_C_plus','C_plus_square']]+[at('/determinant')]+at('/smith_of_rank_two_presented_gram')
            else: raise AssertionError('unhandled coordinate kind '+kind)
            require(value==p['values'],'native scalar projection mismatch')
            output.append({'schema':'Theory264CoordinateSourceRoleAdvisory-v1','baseline_commit':BASELINE,
                'record_id':rid,'collection':'coordinates','payload_sha256':row['payload_sha256'],
                'selected_payload':p,'source_ref':occ,'support_sources':refs,
                'native_operands':operands,'extracted_values':value,
                'operative_claim':claim,'retained_debt':[debt],
                'kernel_id':'individually-scoped-coordinate-projection',
                'source_role_review_complete':True,'record_role_verified':True,
                'individually_manually_reviewed':True,'mathematical_claim_verified':False,
                'main_adjudication_status':'pending','automatic_promotions':0})
        except (AssertionError,KeyError,ValueError,TypeError) as error:
            errors.append({'record_id':rid,'reason':str(error),'retained_claim':claim,'retained_debt':debt})
    require(all(s.verify_unchanged().values()),'source changed')
    summary={'schema':'Theory264CoordinateSourceRoleAdvisorySummary-v1','allocated':len(rows),'reviewed':len(output),
        'exceptions':errors,'source_pins':s.pins,'baseline_commit':BASELINE,
        'selection_manifest':MANIFEST,'selection_manifest_sha256':file_sha(ROOT/MANIFEST),
        'code_sha256':file_sha(ROOT/'apoly/theory264_coordinates.py'),
        'automatic_promotions':0,'main_adjudication_status':'pending',
        'depth':'47 scalar source/receiver contracts inspected; no replay of historical mathematical experiments, Lean builds, or proofs.'}
    if write:
        out='adjudication/theory264/coordinate-role-decisions-v1.jsonl.gz'
        install(out,gzip.compress(''.join(canonical(x)+'\n' for x in output).encode(),mtime=0))
        summary.update(records=out,records_sha256=file_sha(ROOT/out))
        install('theory264-bulk-coordinate-review.json',json_data(summary))
    print(json.dumps({k:v for k,v in summary.items() if k!='source_pins'},indent=2))
    return output,errors,summary

if __name__=='__main__':
    parser=argparse.ArgumentParser();parser.add_argument('--write',action='store_true')
    run(parser.parse_args().write)
