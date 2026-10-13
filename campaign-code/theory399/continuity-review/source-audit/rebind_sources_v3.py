"""Bind the bounded source audit to selected v3 and explicit producer questions."""
from pathlib import Path
import hashlib,json
ROOT=Path(__file__).resolve().parents[4]
OUT=Path(__file__).resolve().parent
def pin(p):
 b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
oldpath='campaign-code/theory399/continuity-review/source-audit/source-review-v2.json'
selectedpath='campaign-code/theory399/root/selected-records-input-v3.json'
data=json.loads((ROOT/oldpath).read_text());sel=json.loads((ROOT/selectedpath).read_text())
T={r['ordinal']:(i,r) for i,r in enumerate(sel['records'])}
M={
('literal',3,61):'A full nonlinear third-jet and inverse-Jacobian metric adapter from the original smooth ruled chart to the marked cable, including dynamic mass and original physical time.',
('literal',9,56):'A coefficient-preserving full two-term Cartier-fibre chain comparison to the actual six-label nine-memory observer, retaining kernel, cokernel and both wrap couplings.',
('literal',9,60):'A full two-term coefficient/variance map to the original fine complex and its actual global characteristic maps; local175 sphere K/L alone does not supply it.',
('literal',9,61):'A lift of the declared complement-torsor map to the full1215-cell complex and an explicit chain/metric comparison with the frequency-dependent cable.',
('literal',9,66):'An integral two-term coefficient and connecting-class map to an eligible cycle target beyond the one-dimensional single-J11(F9)5-primary Albanese capacity.',
('literal',12,74):'A globally defined coefficient action extending the partial lattice stars and a separate complex reductive toric/simple-source adapter to the changed boundary AF state.',
('literal',13,56):'An actual perfect Ainf lift of the original K_n differential with residue and kernel data, together with a coefficient-preserving comparison to the nine-memory original observer.',
('literal',13,60):'A perfect original Ainf/Nygaard chain model with higher forms and negative cohomology, and its derived residue comparison on the glued original fine diagonal.',
('literal',13,61):'An Ainf-valued original differential and finite Nygaard specialization with verified support/perfection/thickness, plus an actual marked cable/state map.',
('literal',13,66):'An original integral prismatic/coefficient-state comparison preserving the nonzero5-primary Chow class; a mod9 singular Witt control and one-dimensional F9 target do not supply it.',
('literal',16,63):'A literal native transition/reset table carrying old position, accepted/candidate status, full retained bits and the algebraic CDF event branch with original force and time.',
('literal',17,63):'A conditional fine-fibre next-law comparison from the enlarged event cylinders to the initialized native recorder, including the quintic pulled-back event.',
('literal',25,63):'An actual nonabelian central-generator/relator native complex and its signed fundamental-cycle map, with a physical observer retaining both9/81 generator coefficients.',
('literal',30,74):'An addressed original relative-cell characteristic map and free-face collapse carrying the signed historical word into the declared AF/partial-action receiver.',
('literal',32,56):'An integral endpoint-relative positive/state-compatible section on the original native graph with constants/faces and the exact nine-memory Gram and wrap-coupling response.',
('literal',32,60):'An actual degree-zero section with both constants and all degree1/2 faces that also compares the original fine cup to the retained local AW homotopies.',
('literal',32,61):'A positive and state-compatible box-feasible original section whose cable realization preserves shifted periods and the full dynamic response.',
('literal',32,63):'A genuine endpoint-labelled native degree-zero reset section on the initialized N3/history carrier, compatible with the source law, arithmetic faces and physical clock.',
('literal',34,74):'An original signed cubical-to-globular polygraph map with identity, composition and inverse-direction lifts, beyond the known free01/target10 zero-lift witness.',
('literal',37,66):'A same-characteristic polarized cycle comparison with integral Smith marking and enough eligible original target directions beyond the finite single-J11 rational5-torsion group.',
('literal',42,66):'An actual primitive polarized factor and field/Galois-compatible H1/cup/cycle maps into an eligible original target; changed CM type and J11 cubed cannot replace single-J11 finite capacity.',
('literal',44,63):'A specified genuinely changed tag-simulating instruction table and encoder compiling the quintic event branch, stopping, old-position/status and floor/log seams with the original clock.',
('literal',45,61):'An original metric-generator algebra inclusion with state-compatible two-sided CP/order/Lipschitz returns and proved common closed domains, retaining cable dynamic mass.',
('supplemental','lang-1998',60):'A marked dyadic compact-group/path map with actual multiplication and integral Walsh/Haar lattice comparison compatible with the original fine cup and local AW tethers.',
('supplemental','lang-1998',63):'A native encoding that explicitly transports XOR, ternary carries, the quintic CDF event branch and full initialized history without identifying their operations.',
('supplemental','lang-1998',66):'A dyadic comparison to a larger eligible cycle target or a non-Albanese Chow mechanism retaining5-primary and Galois information beyond the single-J11(F9) rational-point bound.',
('supplemental','lang-1998',67):'An actual compact dyadic subgroup and integral transform on the source h/path receiver, with charged D3 transfer and its anisotropic physical clock comparison.',
('supplemental','schur-2609.34751',51):'An original integral positive/state-constrained section with active-set KKT data and a compatible action on the retained order-five Chow kernel.',
('supplemental','schur-2609.34751',53):'An actual positive endpoint-labelled recorder reset section retaining group-ring defects, all constants/faces and the original initialized word.',
('supplemental','schur-2609.34751',56):'An admissible original native metric/state/clock adapter for the explicit nine-memory quotient, accounting for both positive wrap couplings and initial hidden response.',
('supplemental','schur-2609.34751',61):'A box-feasible original chamber/state map to the cable with flux-shifted periods, full dynamic mass and original physical time.',
('supplemental','chambers-2010-relative-gauge',71):'An actual whole graph C-star/prefix and quasi-basis comparison, preserving the index guards and distinguishing finite fibre heat from infinite boundary-product heat.',
('supplemental','conditional-dpp-2609.20556',72):'A useful original marked integral metric/cup-compatible conditional update beyond the obstructed nonsingleton partition projection, with both reduced Palm and deterministic-site-restored full kernels.',
('supplemental','cantor-af-2610.01460',71):'The source free H-minimal locally finite action and simple crossed-product adapter, or an explicitly changed eligible receiver with a finite-heat boundary generator and state/RN map.',
('supplemental','finite-transfer-2609.27799',73):'An actual unaugmented original SDR and nilpotent perturbation tied to22-generator outer words and31 relation-disk fillers, preserving integral cup/Bockstein and state.',
('supplemental','oai290-modular-spectral-localization',71):'An original modular/cellular domain comparison, or a separately declared receiver satisfying the scalar-centralizer hypothesis if that later ergodic conclusion is wanted; the current product centralizer does not.',
('supplemental','oai-conditional-coordinate-memory-2026-09-26',62):'An actual native conditionally centered independent noise producer and prescribed deterministic coordinate sweep on the original PF operator domain.',
('supplemental','oai-conditional-coordinate-memory-2026-09-26',71):'The literal centered independent source noise and full coordinate-sweep construction, plus a finite-heat boundary operator if a Hilbert heat comparison is required.',
('supplemental','oai-conditional-coordinate-memory-2026-09-26',74):'A native fair-blocker sampler with proved joint law/centering/independence and original physical clock, preserving RN densities in the boundary GNS comparison.',
('supplemental','gardella-tracial-amenability-2024',62):'A hypothesis-compatible changed action/state adapter if amenability is sought; the invariant-PF-state original F2 action cannot satisfy that conjunction under the source criterion.',
('supplemental','gardella-tracial-amenability-2024',67):'A source-compatible action/state and full-core map on the actual charged h receiver, with invariance and traciality proved separately from conditional-expectation positivity.',
('supplemental','gardella-tracial-amenability-2024',74):'A source-simple adapter with explicitly constructed changed action/state hypotheses, retaining the current no-invariant-state and no-equivariant-positive-retraction obstruction.',
('supplemental','2609.21271v1-block-inversion',75):'An initialized nested-partition transfer and original integral chain/cup/closed-generator map retaining each exact coarse Gram and frequency-dependent memory kernel.',
('supplemental','1212.4375-first-order-lumpability',75):'An arbitrary-initial microstate block-sum and conditional-law verification on the actual original observer, together with a separately faithful microscopic-history map if that stronger property is required.',
('supplemental','pearson-bellissard-0802.1336v2',61):'An actual PB choice-form/closed-domain and state comparison to the cable, recalculating cell masses and eigenvalues while retaining the cable dynamic mass and original clock.',
('supplemental','carry-2609.19299v1',63):'A genuine correlated joint cylinder law under the pulled-back quintic event, with explicit retained carries and proved source-block independence wherever an independent entropy inequality is invoked.',
('supplemental','riesz-2609.24458v1',61):'A source state-preserving algebra inclusion and ordered unbounded Riesz pairing on a proved common closed domain with the actual cable Gram and speed measure.',
('supplemental','resolution-2609.24573v1',60):'An actual augmented acyclic resolution of the marked group with its character module, or a precise source-compatible comparison that retains rather than deletes the175 linking homology classes.',
('supplemental','kerz-saito-2015-finitefield-chow-modulus',66):'An actual finite-field coefficient/state/cup map into an eligible larger original cycle target or non-Albanese Chow kernel, retaining field descent and the finite F9 one-dimensional5-torsion limitation.',
}
assert len(M)==49
for r in data['rows']:
 key=(r['source_kind'],r['source_id'],r['consumer_test_ordinal'])
 i,current=T[r['consumer_test_ordinal']]
 r['previous_current_selected_ref']=r['current_primary_result_ref']
 r['current_primary_result_ref']=dict(manifest=pin(selectedpath),json_pointer=f'/records/{i}',full_record_preserved=True)
 r['current_selected_statement']=current['statement'];r['actual_receiver']=current['actual_receiver']
 r['actual_missing_input']=current['remaining_operand'];r['actual_missing_producer']=M[key]
 r['source_specific_question']='Can the following source-specific producer be constructed on the declared current receiver while satisfying its retained guards: '+M[key]
 r['receiver_specific_next_exact_probe']=r['next_exact_probe']
 r['evidence']=[pin(selectedpath) if p['path'].endswith('selected-records-input-v2.json') else p for p in r['evidence']]
data.update(schema='Theory399RootSourcesCurrentSelectionReview-v3',root_selected_input=pin(selectedpath),
            predecessor_source_review=pin(oldpath),source_specific_producer_questions=49,
            v3_rebinding='All49 pairs bind to operative v3. For these rows the only changed receiver text is test67, now the explicit chargedD3 conditional expectation; existing guard comparisons already preserve that distinction.',
            proposed_root_supplement_rows=[dict(id=sid,consumer_test_ordinals=[r['consumer_test_ordinal'] for r in data['rows'] if r['source_kind']=='supplemental' and r['source_id']==sid],
                 source_consumer_comparisons=[r for r in data['rows'] if r['source_kind']=='supplemental' and r['source_id']==sid],
                 source_implementation_credit=0,native_composition=False,source_closed=False,automatic_promotions=0)
                 for sid in data['root_supplemental_source_ids']])
data['input_pins']+=[pin(selectedpath),pin(oldpath)]
raw=(json.dumps(data,sort_keys=True,ensure_ascii=False,indent=2)+'\n').encode();target=OUT/'source-review-v3.json'
assert not target.exists() or target.read_bytes()==raw
target.write_bytes(raw)
print(json.dumps(pin(str(target.relative_to(ROOT))),sort_keys=True))
