"""Appenditive audit of current root selection; no source or atlas promotion."""
from pathlib import Path
import hashlib,json,os,subprocess

ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent
PINS={}
def pin(path):
    p=Path(path);p=p if p.is_absolute() else ROOT/p
    raw=p.read_bytes();key=os.path.relpath(p,ROOT)
    result=dict(path=key,bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest())
    PINS[key]=result
    return result
def read(path):
    p=pin(path)
    return json.loads((ROOT/p['path']).read_text())
def ref(path,pointer=''):
    return dict(manifest=pin(path),json_pointer=pointer,full_record_preserved=True)

selected_path='campaign-code/theory399/root/selected-records-input-v2.json'
selected=read(selected_path)
T={r['ordinal']:(r,ref(selected_path,f'/records/{i}')) for i,r in enumerate(selected['records'])}
opening_path='campaign-code/theory399/continuity-opening/source-obligations-v1.json'
opening=read(opening_path)
root_sources=[r for r in opening['additional_sources'] if r['primary_owner']=='root-cantor']
root_ids={r['id'] for r in root_sources}
assert len(root_sources)==11
original_map_path='campaign-code/theory399/continuity-review/source-audit/all-source-consumer-map-v1.json'
original_map=read(original_map_path)
original_rows={(r['source_kind'],str(r['source_id']),r['consumer_test_ordinal']):(i,r) for i,r in enumerate(original_map['rows'])}

addendum_path='campaign-code/theory399/surprise-integral-review/root-addendum/derivations-v1.md'
af_path='campaign-code/theory399/af-source/constructions-and-bounds-v1.md'
addendum=ref(addendum_path)
af=ref(af_path)
for p in ['campaign-code/theory399/root/mathematical-adjudication-v2.md',
          'campaign-code/theory399/af-source/independent-review-v1.md',
          'campaign-code/theory399/surprise-integral-review/root-addendum/probe-output-v1.json',
          'campaign-code/theory399/surprise-integral-review/root-addendum/source-and-geometric-input-pins-v1.json']:
    pin(p)
source_dpp='../poly-assist/sources/arxiv/2609.20556v1/source/conditional_dpp.tex'
pin(source_dpp)

# Current receiver additions are distinct from source theorem transport.
receiver_addenda={
56:('For this six-label Work2 quotient, the coarse Gram is diag(9,18,9,18,9,18); hidden Krylov ranks5,9,9 and an invariant nine-dimensional realization prove minimal finite linear time-invariant memory9. The two extra wrap conductances66/5 and132/5 obstruct identification with the declared seven-edge native graph. The2,2,3 memories and indices4,3,8 belong to other partitions (test75), not this receiver. The separately bounded service rejects this observer under its raw-hidden-dimension6 cap.',
    'Reject calling first-moment rank5 the minimal memory, deleting the wrap edges without changing energy, or treating the raw-hidden service bound as a theorem excluding this nine-memory realization.'),
60:('The current receiver is the175 local linking spheres with integral K/L and16 tether/sign characters. The original global fine Serre diagonal and168/166 characteristic maps remain separate; neither memory nor a source resolution can replace those attaching maps.',
    'Test the literal original characteristic map and fine diagonal on a signed generator; local AW coherence is not a global strict cup retract.'),
61:('The cable retains85 linear observables and realizes the original energy subject to84 independent constraints. Four graph periods have a flux-dependent shift,240 invisible circulations cost positive energy, and length-measure heat has a different low-frequency mass matrix.',
    'Reject equating the unshifted four graph periods with original periods or replacing dynamic mass by the static energy form.'),
63:('The selected current law receiver is the original N3 density with its pulled-back quintic event and D3 compact charged cover. Corrected CDF mass20/81 and horizontal/central scaling9/81 are established inputs; native algebraic inverse compilation, original reset/force/clock and common DGA/bar carrier remain.',
    'Reject reusing the old rational threshold after the density change, or matching both positive horizontal and central generator terms with one scalar clock.'),
66:('For the original single J11(F9), P(t)=t^10+24t^5+243 gives P(1)P(-1)=58960 and5-adic valuation1. The inherited nonzero anti-Frobenius class proves the rational5-primary target is one-dimensional over F5. The actual adjoint3 module has zero coinvariants, so every equivariant linear map into that one-dimensional representation vanishes. This is finite rational-point/Albanese capacity, not an all-Chow, all-field, all-variety or characteristic-zero obstruction.',
    'Reject converting a three-dimensional changed-product source into a single-J11 rational5-torsion injection, or extending this finite rational-point bound to arbitrary Chow kernels or extension fields.'),
71:('The finite heat statement is for the actual AF fibre block generator S: t²H(t) has cluster set[0,4C/e²], C=94275900/529, with heat tails and zeta convergence for Re(s)>2. For I tensor S on L2(boundary,nu) tensor H_phi, every fibre eigenspace has infinite Hilbert multiplicity and heat trace is infinite. Normalized psi is not Hilbert trace; no grouped-spectrum meromorphic continuation or all-time asymptotic peak bound is proved.',
    'Reject using normalized boundary state to make the product Hilbert heat trace finite, borrowing fine-spectrum poles for the separated blocks, or treating the small-time limsup as an all-time upper bound.'),
72:('The mirrored DPP source samples T with reduced Palm kernel Kc and then returns S union T. Thus the full conditional kernel is Kfull=Kc+I_S. Nonempty proper distinct-block selection makes Kc1 nonconstant. For Kfull, selected nonsingleton blocks obstruct the chain square; if every selected block is singleton then Kfull=K. Same-block multiple selection violates Gram invertibility.',
    'Use the singleton-only selected set as a counterexample to any universal full-conditional obstruction. For a nonsingleton selected block calculate BKfull1, retaining deterministic selected sites.'),
73:('The current original31-row Fox and120-section coherent nerve inputs retain unaugmented group-ring data. The15-to-Omega7 projective presentation has kernel8. Original22-generator outer words,31 disk fillers, augmentation/Smith/cup transport and original state/recorder maps remain.',
    'Reject taking a mod5 projective presentation as a complete integral resolution, claiming minimal cover without a radical/top check, or dropping unaugmented defects in an HPL comparison.'),
74:('For B=C(boundary F2) tensor A, psi is faithful normalized and quasi-invariant, not group-invariant. The generator-average T is stationary UCP and nonselfadjoint. RN densities r_s are3 or1/3; the algebra inclusion is equivariant, but its state GNS isometry omits the necessary square-root density. No invariant state or equivariant unital positive PF retraction exists. The changed action is amenable while B remains nonsimple.',
    'Distinguish target pushforward mass3/4 from expectation-after-action1/12 on[a], and pairings5/72 versus1/24. Reject identifying stationarity with invariance or symmetry of generators with selfadjointness.'),
75:('The current multi-pair/triple partitions have finite linear time-invariant minimal memories2,2,3, retained initialization, positive Gram and chosen lattice indices4,3,8. The different six-label quotient has memory9 (test56). Zero-memory exact lumpings can still lose microscopic history; none supplies an original RDIC closed-domain/clock map.',
    'Reject calling zero transfer memory a complete-history inverse, omitting the hidden initial RHS in a Schur resolvent, or using one partition memory bound for every quotient.'),
}

# Exact source-specific additions, including non-root co-consumers of root-owned sources.
S={}
def entry(sid,n,arg,probe,falsifier): S[(sid,n)]=(arg,probe,falsifier)
entry('lang-1998',60,
      'Lang uses compact dyadic-group multiplication and Walsh/Haar lattice data. The175 signed AW spheres supply no such multiplication on the original fine complex; chain homotopy cannot substitute for the source group law.',
      'Construct a marked common subgroup/path map, compare its actual multiplication and integral Walsh index, then evaluate the local K/L through the original fine diagonal.',
      'Reject a rational Walsh inverse treated as integral or an incidence-only identification of the fine cup.')
entry('lang-1998',63,
      'The selected receiver now has a quintic CDF inverse and ternary carry/clock debt. Dyadic XOR has no native ternary carry or automatic pullback of that algebraic event boundary.',
      'Compile the algebraic inverse branch and compare two whole carried words under an explicitly declared dyadic-to-native encoding.',
      'Reject replacing addition with carries by XOR or retaining the old rational event threshold under the new density.')
entry('lang-1998',66,
      'Inverting dyadic Walsh denominators cannot increase the one-dimensional F9 rational5-primary capacity of the original single J11 or remove its nonzero anti-Frobenius class. The changed product adjoint3 has zero coinvariants into that target.',
      'Supply an actual larger eligible target or Chow-kernel construction, then test integral5-primary and Galois action under the proposed dyadic comparison.',
      'Reject inverting2 as a way to kill5-torsion, or treating the finite rational-point bound as an all-Chow obstruction.')
entry('lang-1998',67,
      'The D3 compact cover and Farsi path-space core have ternary/charged operations. A positive expectation does not supply the dyadic compact group and Walsh multiplication needed by Lang.',
      'Compute the actual compact subgroup operation, lattice index and charged transfer under a common source h/metric/state map.',
      'Reject XOR replaced by integer addition or a single clock matching the9/81 anisotropic generator.')
entry('schur-2609.34751',51,
      'Full rational numerical detectors and the retained order-five class are inputs to a section problem. Equality-constrained Schur projection does not enforce integral lattice, positivity or the original metric/state constraints.',
      'Write the original positive/state-constrained section, identify its active inequalities, and verify exact KKT and its action on the order-five Chow kernel.',
      'Reject a negative optimizer entry or numerical zero used as Chow zero.')
entry('schur-2609.34751',53,
      'The group-ring arithmetic nerve has nonabelian section defects, not a positive stochastic reset section on the original initialized recorder.',
      'Construct an endpoint-labelled degree-zero section and test every face, constant and positive entry while retaining the actual recorder word and initialization.',
      'Reject an unconstrained equality optimizer or coherent oblique section called a feasible positive recorder reset.')
entry('schur-2609.34751',56,
      'The six-label weighted Schur elimination now has an explicit minimal nine-state hidden realization, not a completed six-state native process. Its extra wrap couplings and Gram diag(9,18,9,18,9,18) remain part of the eliminated system.',
      'Keep the full frequency-dependent Schur complement and companion initial-hidden RHS; compare the nine-memory realization with an actual native metric/state map accounting for both wrap edges.',
      'Reject first moment rank5 as minimality, static Schur elimination as the whole dynamics, or deleted wrap couplings as an unchanged energy problem.')
entry('schur-2609.34751',61,
      'The cable static Schur form realizes84 independent constraints/85 linear observables, whereas its dynamic DtN response has a different low-frequency mass. Equality-constrained static minimization cannot enforce original boxes or physical clock.',
      'Transport an actual box-feasible original chamber minimizer, preserve shifted periods and compute the mass and next frequency term on that same receiver.',
      'Reject a static Schur complement substituted for a dynamic response or an unconstrained optimizer called positive and box-feasible.')
entry('chambers-2010-relative-gauge',71,
      'The relative compact-group gauge expectation extends fiberwise and commutes with E_nu and block expectations. This is a scoped expectation mechanism; it neither identifies the whole graph algebra/index nor makes the boundary product heat trace finite.',
      'Construct the actual prefix/graph relations and quasi-basis comparison, retaining the106-versus118-dimensional hostile and the infinite boundary multiplicity.',
      'Reject tensor expectation commutation as proof of a whole graph C-star identification, finite index or finite product Hilbert heat.')
entry('conditional-dpp-2609.20556',72,
      'The source Schur complement is the kernel for additional sampled sites T. The full conditional process S union T restores deterministic selected-site coordinates. The root nonconstant-constant-vector argument distinguishes these kernels correctly only after this restoration.',
      'Compute Kc and Kfull=Kc+I_S separately. Use singleton-only S to check Kfull=K, a selected nonsingleton block to check BKfull1 is nonzero, and retain the invertible-Gram hypothesis.',
      'Any universal claim that nonempty proper conditioning obstructs the full kernel fails on singleton-only conditioning; multiple same-block selection is ineligible.')
entry('cantor-af-2610.01460',71,
      'The explicit boundary witness gives an amenable action on the changed nonsimple unital AF tensor algebra. The source simple-AF crossed product additionally needs a free H-minimal locally finite action. The boundary action has fixed rays and no invariant probability; adding the boundary also makes I tensor S heat multiplicity infinite.',
      'Construct the actual source H-minimal/free simple adapter or a different finite-heat boundary generator, retaining the original nine-component algebra and explicit state/RN map.',
      'Reject topological amenability as freeness/simplicity, normalized state as finite Hilbert trace, or boundary tensor inclusion as the source crossed-product realization.')
entry('finite-transfer-2609.27799',73,
      'The original group-ring Fox identities and coherent section are genuine changed inputs, while the15-to-Omega7 presentation is overF5. A source finite HPL application requires an actual SDR and nilpotent perturbation on the same original coefficient complex.',
      'Supply the missing outer-generator words and relation disks, then compute finite HPL resolvents and the second-order differential with integral cup/Bockstein and retained markings.',
      'Reject an augmented or mod5 transfer silently substituted for the unaugmented integral complex, or an oblique retract called orthogonal/positive.')
entry('oai290-modular-spectral-localization',71,
      'Product modular operator I tensor Delta_phi permits fiberwise source localization on its declared domain. Its centralizer contains L-infinity(boundary) tensor1, violating the later scalar ergodic-mean hypothesis. The same boundary also yields infinite Hilbert heat multiplicity.',
      'Retain bounded localization and right-multiplier domain guards; test a nonconstant centralizer element and separately construct the original modular/cellular or finite-heat comparison.',
      'Reject a scalar modular-mean conclusion, state trace substituted for Hilbert trace, or an unbounded right-multiplier equality without its domain.')
entry('oai-conditional-coordinate-memory-2026-09-26',62,
      'Fine PF offdiagonal noise and the changed block core preserve their exact modular weights/domain. The new boundary stationary average is another operator, not the deterministic centered independent coordinate sweep of the source.',
      'Supply actual native centered independent noise and the prescribed sweep on the original PF receiver; test the known1/3 memory mode and operator domain before erasure claims.',
      'Reject smoothing or stationarity as proof of source noise independence or finite-step elimination of E03.')
entry('oai-conditional-coordinate-memory-2026-09-26',71,
      'The boundary average has an explicit surviving cylinder difference4^-k for every finite k. Source fair centered independent signs and a full deterministic coordinate sweep are absent, and the product heat trace is infinite even though psi is normalized.',
      'Produce the literal centered noise/sweep or retain this boundary average as a separate memory receiver; if needed supply a finite-heat boundary generator with compatible domain.',
      'Reject finite-step erasure, reversibility, or finite product heat inferred from stationarity. Persistent finite-time dependence does not exclude asymptotic forgetting or finite Markov order.')
entry('oai-conditional-coordinate-memory-2026-09-26',74,
      'Individual boundary automorphisms change psi through RN density. Their stationary generator-average is nonselfadjoint and retains cylinder information at every finite time. These facts do not implement native fair blocker coins or the source sweep.',
      'Construct the actual noise joint law, centering and native/physical clock; keep the RN factors in the GNS operator and distinguish T from the symmetric average of U_s.',
      'Reject symmetry of the generator list as selfadjointness: the exact pairings are5/72 versus1/24. Reject stationarity as group invariance or a4^-k difference as a no-asymptotic-forgetting theorem.')
entry('gardella-tracial-amenability-2024',62,
      'On the original PF-preserving F2 action, an amenable action plus invariant state would imply group amenability under the source criterion. The changed block form does not alter this obstruction. The boundary extension changes the state hypothesis rather than resolving it on the original receiver.',
      'State explicitly which action/state is proposed and check invariance and traciality before importing the source criterion; preserve fine/block domain distinctions.',
      'Reject PF preservation or a block heat estimate as evidence of amenability of the original action.')
entry('gardella-tracial-amenability-2024',67,
      'A charged cover conditional expectation is not an amenable-action witness and the PF state is nontracial. A boundary-based amenable action has no invariant state, so it cannot be pulled back as an invariant-state claim on the original group/core.',
      'Construct a source-compatible action/state map on the actual source h/core receiver, retaining charged variance and the9/81 generator comparison.',
      'Reject conditional-expectation positivity as amenability or stationary product state as invariant trace.')
entry('gardella-tracial-amenability-2024',74,
      'The central positive-type boundary witness proves amenability for the changed action. No invariant state exists, while psi is faithful quasi-invariant and stationary only for the average. Nonsimplicity and nontracial PF state block simple/tracial crossed-product consequences.',
      'Retain RN density and the no-positive-equivariant-retraction proof; seek a source-simple adapter only after explicitly constructing its changed action/state assumptions.',
      'The four-cylinder equations would sum to2 for an invariant probability of mass1. Reject importing invariant-state or tracial conclusions from stationarity.')
entry('2609.21271v1-block-inversion',75,
      'Exact block inversion is realized on the finite scalar81-state Work2 operator and declared partitions, retaining the coarse Gram and hidden initial RHS. Minimal memories2,2,3 are distinct from the six-label observer memory9 and the service raw-hidden budget.',
      'Compose nested partition realizations, check frequency-dependent Schur and initialized transfer maps, then supply an actual original integral chain/cup and closed physical generator map.',
      'Reject replacing the dynamic Schur complement by its static value, omitting hidden initialization, or conflating service acceptance with existence of a finite memory realization.')
entry('1212.4375-first-order-lumpability',75,
      'Exact zero-memory orbit quotients can preserve finite Markov dynamics while losing microscopic paths. The source distinguishes arbitrary-initial strong lumpability from stationary weak criteria; finite LTI memory minimality alone is neither a stochastic lumpability theorem nor a history inverse.',
      'Check block transition sums for every microstate and the initialized conditional law, retaining the original history map and actual Gram/lattice across nested observations.',
      'Reject stationary conditional mutual information alone as arbitrary-initial strong lumpability or zero linear memory as full retained history.')
assert len(S)==21

rows=[]
for collection in ['literal_source_actions','additional_sources']:
    for inv in opening[collection]:
        for consumer in inv['current_qualified_consumer_refs']:
            n=consumer['test_ordinal'];lane=consumer['owner'];kind=inv['kind'];sid=inv['id']
            if lane!='root-cantor' and not(kind=='supplemental' and sid in root_ids): continue
            oi,old=original_rows[kind,str(sid),n]
            current,current_ref=T[n]
            if kind=='supplemental' and sid in root_ids:
                arg,probe,falsifier=S[sid,n]
            else:
                arg=old['source_receiver_argument']
                probe=old['next_exact_probe']
                falsifier=old['falsifier']
                if not isinstance(falsifier,str):falsifier=' '.join(falsifier)
                # Replace old partition-specific numerical operands rather than
                # carry them into the newly identified six-label receiver.
                if n==56 and sid==9:
                    arg='A full two-term Cartier fibre retains kernel and cokernel with its own coefficient map. The six-label Work2 quotient now has minimal LTI memory9 and two additional wrap couplings; its positive Gram and invariant hidden space do not define a Cartier complex or a coefficient-preserving original native chain lift.'
                elif n==56 and sid==13:
                    arg='The explicit nine-state hidden realization is a finite rational metric construction. It supplies no Ainf-valued original K_n differential, perfect finite Nygaard complex or derived residue comparison. The different partitions with indices4,3,8 must not be substituted for this six-label receiver.'
                elif n==56 and sid==32:
                    arg='The six-label original observation has an explicit nine-memory realization with retained Gram and initial hidden response. An endpoint-relative integral positive/state section still requires actual constants, faces and native metric/clock maps; the extra wrap edges cannot be deleted without changing the problem.'
            addendum_text,addendum_falsifier=receiver_addenda.get(n,('', ''))
            rows.append(dict(source_kind=kind,source_id=sid,consumer_test_ordinal=n,consumer_lane=lane,
                             source_receiver_argument=arg,current_receiver_addition=addendum_text,
                             current_selected_statement=current['statement'],actual_receiver=current['actual_receiver'],
                             actual_missing_input=current['remaining_operand'],next_exact_probe=probe,
                             falsifier=falsifier,current_receiver_falsifier=addendum_falsifier,
                             current_primary_result_ref=current_ref,
                             original_full_source_predicate_ref=old['original_full_source_predicate_ref'],
                             original_source_next_application=old['original_source_next_application'],
                             previous_source_comparison_ref=ref(original_map_path,f'/rows/{oi}'),
                             evidence=[current_ref['manifest'],addendum['manifest'],af['manifest']],
                             authority='Bounded advisory source/receiver comparison; no new experiment or theorem transfer.',
                             root_current_selected_packet_pending=False,independent_execution_credit=0,
                             new_source_implementation_credit=0,native_composition=False,
                             source_obligation_closed=False,automatic_promotions=0))
assert len(rows)==49
assert sum(r['consumer_lane']=='root-cantor' for r in rows)==43
assert sum(r['source_kind']=='supplemental' and r['source_id'] in root_ids for r in rows)==21
assert len({(r['source_kind'],str(r['source_id']),r['consumer_test_ordinal']) for r in rows})==49

special_findings=[
 dict(id='full-conditional-versus-reduced-palm',consumer_test_ordinals=[72],
      selected_v2_status='corrected-and-qualified',comparison=receiver_addenda[72][0],falsifier=receiver_addenda[72][1],
      exact_source_window=dict(manifest=pin(source_dpp),lines=[1,32]),
      affected_pairs=[['supplemental','conditional-dpp-2609.20556',72]]),
 dict(id='six-label-minimal-nine-memory',consumer_test_ordinals=[56,75],
      selected_v2_status='corrected-and-qualified',comparison=receiver_addenda[56][0],falsifier=receiver_addenda[56][1],
      affected_pairs=[['literal',9,56],['literal',13,56],['literal',32,56],['supplemental','schur-2609.34751',56]]),
 dict(id='quasi-invariant-boundary-state',consumer_test_ordinals=[71,74],
      selected_v2_status='corrected-and-qualified',comparison=receiver_addenda[74][0],falsifier=receiver_addenda[74][1]),
 dict(id='fibre-versus-product-hilbert-heat',consumer_test_ordinals=[71,74],
      selected_v2_status='corrected-and-qualified',comparison=receiver_addenda[71][0],falsifier=receiver_addenda[71][1]),
 dict(id='single-J11-finite-rational-capacity',consumer_test_ordinals=[66],
      selected_v2_status='corrected-and-qualified',comparison=receiver_addenda[66][0],falsifier=receiver_addenda[66][1],
      affected_pairs=[['literal',9,66],['literal',13,66],['literal',37,66],['literal',42,66],['supplemental','lang-1998',66],['supplemental','kerz-saito-2015-finitefield-chow-modulus',66]]),
]

packet=dict(schema='Theory399RootSourcesCurrentSelectionReview-v2',
            baseline_commit=subprocess.check_output(['git','rev-parse','HEAD'],cwd=ROOT,text=True).strip(),
            automatic_promotions=0,root_selected_input=pin(selected_path),
            authority='Read-only bounded source semantic audit. Parent root drafts/adjudicates source records separately.',
            root_supplemental_source_ids=sorted(root_ids),
            counts=dict(root_supplemental_sources=11,root_source_expected_consumer_pairs=21,
                        frozen_root_consumer_pairs=43,additional_nonroot_coconsumer_pairs=6,
                        exact_pairs_in_additions=49,new_execution_credit=0),
            findings=special_findings,rows=rows,
            review_result='Current selected-records-input-v2 handles the five principal corrections consistently. Earlier provisional source maps require the per-consumer additions here; no broad source theorem or implementation claim is earned.',
            selected_record_claims_reconstructed=False,all_old_evidence_preserved=True,
            current_root_source_packet_present=False,
            current_source_packet_review_pending=True,
            residual='Await the independently drafted root source packet, then compare exact pair declarations and source-specific guards against this audit. No new experiment or blanket closure.',
            input_pins=list(PINS.values()))
raw=(json.dumps(packet,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode()
target=OUT/'source-review-v2.json'
assert not target.exists() or target.read_bytes()==raw,'append-only review output changed'
target.write_bytes(raw)
print(json.dumps(dict(path=str(target.relative_to(ROOT)),bytes=len(raw),sha256=hashlib.sha256(raw).hexdigest(),counts=packet['counts']),sort_keys=True))
