"""Receiver-local source applications and zero-credit exact continuity joins."""
from pathlib import Path
import json,gzip,hashlib,sys
D=Path(__file__).resolve().parent;R=D.parents[2];sys.dont_write_bytecode=True
exec((D/'prepare_packet_v1.py').read_text().split('role=read(')[0])
role=read('campaign-code/theory427/opening/projection-v1/integral-history-view-v1.json');passes=read(own('per-test-results-v1.json'))['rows'];byord={r['ordinal']:i for i,r in enumerate(passes)}
families=read(own('mathematical-family-records-v1.json'))['records'];fmap={r['family_id']:r for r in families}
specs=[
('2609.19560v1','../poly-assist/sources/arxiv/2609.19560v1/source/main_arxiv.tex','448–531 invertible-edge cancellation and comparison recursion','unit','New degree23 unit elimination and actual22→23 module squares; explicit second homotopies repair two nonzero strict-h0 defects. The field theorem is not imported over Z: all3986 pivots are checked units.',['signed23_module_v1.py','signed23-module-output-v1.json','signed23_service_v1.py','public-service-checks-v1.json']),
('2610.01948','../poly-assist/sources/arxiv/2610.01948/source/2026-10-01_Invertible_sums_arXiv.tex','228–284 complementary idempotents P1–P3','q8','Complementary projection now yields an actual map from original punctured U, its full84 shear square and an explicitly transported affine Q8 action. Compact periods lose residues and original Work2 norm, so the source splitting is not an original full-metric identification.',['original_q8_map_v1.py','original-q8-map-output-v1.json','original84_q8_square_v1.py','original84-q8-square-output-v1.json','public-service-checks-v1.json']),
('2609.22685v1','../poly-assist/sources/arxiv/2609.22685v1/source/main.tex','115–149 Stinespring variance and multiplicative-domain criterion','cable','The original324-cochain weighted isometry and all85 readouts are now constructed on full-Hplus domain vectors. Positive variance is a quantified failure of autonomous generator intertwining; a separate interval argument supplies a full-operator coercive lower bound.',['work2_cable_map_v1.py','work2-cable-map-output-v1.json','public-service-checks-v1.json']),
('2609.20556v1','../poly-assist/sources/arxiv/2609.20556v1/source/conditional_dpp.tex','conditional projection kernel via full-row-rank differential/adjoint and Schur complement; see derivations section Choice','choice','Actual source full-row-rank projection-DPP conditioning is computed for three original81 partitions, then compared with the original Markov kernel and pushed to a mixed native cochain. Two full cochain laws agree despite different label laws, while the third differs exactly.',['choice_dpp_observable_v1.py','choice-dpp-observable-output-v1.json']),
('2610.01460','../poly-assist/sources/arxiv/2610.01460/source/Amenable_AF.tex','185–233 amenable AF action and invariant-state hypotheses','boundary','New original rank3 incident-point/line coefficient checks and ordered RN cocycles stress the source action/state hypotheses. The old420 full-word representation and426 UI obstruction are inputs and earn no new execution credit.',['building_cocycle_v1.py','building-cocycle-output-v1.json','public-service-checks-v1.json']),
('2609.23831v1','../poly-assist/sources/arxiv/2609.23831v1/source/groupoid_sewing_holonomy_rough_paths_final.tex','235–290 contravariant fibre convention;2360–2435 knitting;2557–2673 curvature','thin','Fresh surprise-query source supplies the distinction between thin transport and ordinary homotopy. Actual U rectangles and beta=P*alpha satisfy exact pullback and shear identities but have nonzero holonomy despite contractibility and zero periods.',['original_thin_holonomy_v1.py','original-thin-holonomy-output-v1.json','thin-nonabelian-proposal-v1.json','thin_nonabelian_v1.py','thin-nonabelian-output-v1.json']),
('hatcher-AT-20261016',own('hatcher-AT-20261016.pdf'),'Cor4.24 printedp360;Ex4.52 printedpp380–381;K(Z,3) homology printedp404','postnikov','Written wedge/Hopf and Postnikov argument gives the next module and nonzero k restriction on the same X; computational reflection checks separately preserve its nontrivial Laurent seams. Full global twisted degree-five cocycle remains open.',['postnikov_next_v1.py','postnikov-next-output-v1.json','derivations-v1.md','public-service-checks-v1.json']),
('ntnu-pi4s3-20261016',own('pi4s3-20261016.html'),'section21.3 Corollary21.2, pi4(S3)=Z/2','postnikov','Independent primary exposition verifies the stable Hopf operand used in the same written Postnikov family; it is not an additional mathematical family.',['postnikov_next_v1.py','postnikov-next-output-v1.json','derivations-v1.md'])]
rows=[]
for sid,p,anchor,fid,delta,files in specs:
 rows.append(dict(source_id=sid,source_body=pin(p),exact_anchor=anchor,prospective_questions=pin(own('search-freeze-v1.json')),actual_receiver=fmap[fid]['actual_receiver'],consumer_test_ordinals=fmap[fid]['consumer_test_ordinals'],family_id=fid,new_implementation_and_hypothesis_comparison=delta,implementation_evidence=[pin(own(n))for n in files],authority='source-informed receiver-local written proof or exact checker; no automatic source import',native_composable=False,original_source_predicate_closed=False,new_paper_body_credit=int(sid=='2609.23831v1'),reading_setup_and_generated_rows_credit=0,automatic_promotions=0))
write('source-to-execution-v1.json',dict(schema='Theory427IntegralSourceToExecution-v1',rows=rows,distinct_implementation_families=7,postnikov_two_sources_one_family=True,source_body_novelty_claim_only_for_fresh_surprise_source=True,automatic_promotions=0))
C={
'I0':'Signed23 has3986 verified unit pivots and twelve exact multiplication squares; two strict h0 defects require second homotopies. Field division does not prove a uniform integral PBW contraction.',
'I1':'New incident point-line actions and ordered RN cocycles preserve the actual rank3 matrix order, while426 UI loss persists. No scaled-ray apartment map or arithmetic cocycle is supplied.',
'I2':'Peer selected AS3 maps fail Hodge Fil1 and full-source A5 polarization; these finite failures cannot supply an A_inf perfect comparison or xi_j specialization.',
'I3':'The actual original84 shear square includes its residue-extension block but the target kills residues. It does not supply original whole-box characteristic attachments or cofibration maps.',
'I4':'Two distinct original81 conditional laws push to identical native cochain laws. Thus the cochain state cannot replace the original distinguished-position automaton or pending-letter tie transition.',
'I5':'Actual cochain normal vector states preserve85 readouts but have nonzero full-Hplus generator variance; original fine-history fibre measures and all-tail injectivity remain necessary.',
'I6':'Next same-X pi4 has a nonzero Laurent element invisible to all16 sign specializations. This is an obstruction to forgetting coefficients, not the original folk-resolution natural mate.',
'I7':'Adjacent-strand module comparisons now reveal explicit nonzero strict-homotopy defects and supply second homotopies. Completed22 correction stays an input; no original affine comparison or uniform lifting-volume theorem follows.',
'I8':'Peer selected filtered maps fail and PD identity fails gamma3; the actual d→2d repair is a different receiver. Incoming d2 cokernel and coherent inverse transitions remain.',
'I9':'The completed98/75 source operators are used in actual Hodge-filter tests. Their selected failure cannot identify original prime-to-p symbols, dlog or the retained95 marking.',
'I10':'Actual U→T8 has a nonzero positive-Work2-norm kernel and kills puncture periods. Its integral splitting does not equate original geometric and cube-volume priors on the same event.',
'I11':'Sixteen frozen searches and30 real public calls include changed receivers and guard rejection; backend repair and first origin are recorded. This does not constitute a learned proposer or complete search.',
'I12':'Peer selected-law normalizer and dyadic quantile localization provide actual operations, but their integral/inverse steps have not been lowered into the positive-exponential shared-atom DAG.',
'I13':'Original84 shear and81-sector two-parameter Work2 certificates are actual inputs. Neither lifts all ordered shadow circuits with their central observer and oriented integral marking.',
'I14':'The actual affine U action preserves the shifted punctures only after centering. It gives no original tree-path clique containment or legal fixed-generator Andrews–Curtis moves.',
'I15':'The peer CK branch escapes the old endpoint velocity obstruction, but has not been shot to the original endpoints. Literal Log0, reciprocal and intermediate state guards remain.',
'I16':'Same-X next k has a nonzero sphere restriction and nontrivial mod2 Laurent action. Finite signed-strand exactness cannot erase the original characteristic-map attachments.',
'I17':'The two explicit second homotopies compare selected h0 operations, not the original endpoint-relative based-free cylinder; its constants, monotone labels and degree0 inverse remain required.',
'I18':'Actual DPP/Markov conditional laws agree under two coarse cochain maps and differ under a third. Original whole-box fine fibres and a common measurable selector are still not constructed.',
'I19':'Actual affine Q8 action and curved path transport retain more than periods, but do not prove original Conduche unique lifts or transport seven original fillers.',
'I20':'Root actual C49 lattice expands to saturated rank8 with an injective three-period observer. Continuous U→curve maps have rank≤1; a logarithmic affine cocycle comparison must use another explicitly constructed route.',
'I21':'Peer dyadic source-bit localization improves a specific selected law, not the original tag compiler. Stopped encodings, marker length, principal-log and floor seam domains remain.',
'G0':'Peer cubic/conic phase tests and root full primitive octic equations concern distinct marked receivers. The original329 residual outside the old span is not supplied by U maps.',
'G1':'No new original329 target is specified by the actual Q8 compact embedding. Exact target coordinates and marking must precede any span claim.',
'G2':'Same-X next k retains higher attachment information, but the original blowup still requires literal branch parity, strict transforms and exceptional components.',
'G3':'Peer actual PD isomorphism d→2d repairs identity only on its specified coefficient ring. It is not the original full two-term derived fibre map with retained nilpotents.',
'G4':'Peer ordered non-Steinberg candidates and root rank8 periods do not by themselves give the original KS correspondence with correct Clifford factor, twist and codimension.',
'G5':'Peer cyclic arity8 tests are actual algebraic operations; signed23 fillers and curved U transport do not supply original global branes, spin data or Floer involutions.',
'G6':'The original84 affine shear square is now literal and retains its extension block, but its Q8 target kills residues. It is not the required compact integral constant-Tate boundary fibre comparison.',
'G7':'Root projected ideals pass full equations at changed seeds without supplying the named Rees finite generation or flat central fibre. Valuation/support hypotheses and oriented specialization remain.',
'G8':'Peer conductor self-Ext and algebraic theta cover are specific new local operands; neither realizes the original separating-node compactified Jacobian stability and gluing maps.',
'G9':'Actual C49 rank8 saturation and three-period injection refine the marking, but no proper algebraic cycle basis with full Hermitian pairing or original target correspondence is inferred.',
'G10':'All16 sign characters pull back through F_c, yet a nonzero pi4 Laurent element vanishes under all of them. Proper Gale divisors and the ordinary Chow target remain indispensable.',
'G11':'Peer involution-quotient probes supply a new CM19 candidate family, but the bounded census and actual primitive CM field/type/ordered divisor tests remain distinct.',
'A0':'The actual U affine shear fails a fixed target metric even though its homology square holds. No original complex lower-jet dual transition is supplied.',
'A1':'Full-Hplus coercivity5525/242064 is a genuine lower bound, but not a sharp quantum/geometric constant or transported equality case.',
'A2':'Actual cochain vector states lie in the full domain and have positive generator variance; peer finite-tracial entropy has bounded-log guards. Original accessible-corner and arbitrary-ancilla BKM domains remain.',
'A3':'The new rational/log cable bounds and actual C49 periods do not establish original RDIC contour constants or weak-star analyticity on its operator domain.',
'A4':'The new Work2 two-parameter box is a convex KKT phase certificate, not a gap-separated spectral derivative theorem. Original repeated-spectrum derivative guards persist.',
'A5':'Peer old endpoint family is now excluded for the actual pair, with a CK escape. Full cochain cable-domain comparison does not yet give an ALE prism boundary map and weighted energy identity.',
'A6':'Peer selected-law normalizer and source-bit cost do not prove independent original jump legs or absolute both-order integrability. Shared-leg moments remain distinct.',
'A7':'The actual conditional cochain laws are finite projection-DPP/Markov comparisons, not positive Thorin approximants with original-law tail errors and constrained Hessians.',
'A8':'The full cable lower bound retains W but is not the original contact short-geodesic expansion or its three heat coefficients and volume normalization.',
'A9':'Exact cochain TV and boundary UI loss concern explicit other receivers. They do not identify the original Gamma jump core’s two lower-semicontinuous limits.',
'A10':'Ordered boundary flags sharpen a concrete state-domain test but do not supply original contact trace majorants or critical-u3 residue interchange.',
'A11':'Actual cochain vector-state and Q8 maps still do not form the two original CP maps with both composition, Lipschitz, E81 and physical-clock squares.'}
p='campaign-code/theory426/integral-history/original46-source-comparisons-v1.json';old=read(p)['rows'];assert set(C)=={r['id']for r in old}
orig=[]
for i,r in enumerate(old):
 orig.append(dict(id=r['id'],original_source_action=r['original_source_action'],registered_producer_obligation=r['registered_producer_obligation'],literal_source_hypotheses=r['literal_source_hypotheses'],literal_source_guards=r['literal_source_guards'],current427_hypothesis_comparison=C[r['id']],exact_missing_original_input_retained=r['exact_missing_original_input_retained'],historical_comparison=ref(p,f'/rows/{i}'),original_source_action_executed=False,original_completion_predicate_closed=False,new_source_theorem_automatically_imported=False,source_execution_credit=0,automatic_promotions=0))
write('original46-source-comparisons-v1.json',dict(schema='Theory427IntegralOriginal46SourceComparisons-v1',rows=orig,new_original46_executions=0,automatic_promotions=0))
S={
'lang-1998':'The actual new state uses the G81 cochain orbit and conditional81 kernels, not dyadic XOR; no carry-bearing multiplication or integral Walsh lattice comparison is supplied.',
'pearson-bellissard-0802.1336v2':'Full cable coercivity and original-cochain trials now retain W, but do not identify the original nonproduct Cantor Dirichlet form or its closed domain.',
'farsi-1701.05321v1':'Actual incident flags and affine U action are ordered coefficient maps, not higher-rank graph factorization or decorated-path irreducibility.',
'carry-2609.19299v1':'Two fine label laws push to the same cochain law. This concretely obstructs inferring an original correlated carry law from its coarse observer.',
'riesz-2609.24458v1':'Actual cochain→cable normal vector states preserve norm and readouts but break generator invariance; no original state-preserving algebra inclusion or modular Riesz adjoint follows.',
'resolution-2609.24573v1':'Same X has a nonzero next-k restriction and pi4 Laurent seams; finite signed23 exactness does not identify the original augmented group resolution.',
'schur-2609.34751':'The true two-parameter original Work2 chamber has exact81-sector KKT certificates; a changed cube/gasket Schur-state inequality remains a different receiver.',
'nilmanifold-2609.40042v1':'Actual Q8 torus splitting and curved U transport do not provide the original central Hermite/evolving-core nilmanifold cover or its normalized n^-4 form.',
'conditional-dpp-2609.20556':'Actual full-row-rank projection-DPP Schur kernels are checked on three original81 partitions. Pushing to mixed native cochains gives two zero-TV laws and one exact nonzero-TV law; original physical/state clock remains absent.',
'cantor-af-2610.01460':'New ordered incident-flag/RN checks use the literal unsuspended action; old UI loss remains. No source AF amenable action or original PF normal-state identification follows.',
'finite-transfer-2609.27799':'Actual adjacent signed-strand squares pass but two chosen strict homotopies fail and require second homotopies. Uniform nonproduct cup and geometric transfer remain open.',
'kerz-saito-2015-finitefield-chow-modulus':'Selected actual crystalline Hodge tests fail; no new proper Chow cycle or characteristic-zero comparison follows from finite source matrices.',
'gardella-tracial-amenability-2024':'Original boundary UI failure survives the new incident-flag extension. Peer finite-tracial centralizer entropy does not identify a PF-preserving amenable action.',
'2609.21271v1-block-inversion':'The actual all85-readout bubble map has quantified positive off-range generator residual; no finite autonomous generator intertwiner exists for it. Retained-detail memory remains necessary.',
'1212.4375-first-order-lumpability':'Two different81 kernels become identical under a particular cochain observer, while a third does not. This is a concrete coarse-law test, not common-state dynamical lumpability.',
'hesselholt-big-de-rham-witt-notes':'Peer actual PD isomorphism d→2d and Cartier rank9/kernel18 preserve their precise rings. Neither determines original ordinary length4 Verschiebung or inverse Nygaard transitions.',
'milne-abelian-varieties':'The actual selected crystalline maps fail Hodge Fil1 and the full A5 polarization rank guard; no embedded polarized group scheme or characteristic-zero cycle is identified.',
'2609.14957v1-conditional-fibre-law':'All85 readouts can agree while fine conditional81 laws differ. The actual cochain comparison quantifies retained-detail loss but does not construct initialized-history fibres.',
'2609.17802v1-conditional-coupling':'Three exact DPP/Markov conditional-law probes identify which cochain observers lose the discrepancy. A fine-register coupling with original clock is now the explicit next construction.',
'2609.19115v1-Green-separator':'Root actual rank8 C49 observer uses three periods; original continuous U→curve maps have H1 rank at most one. The original Green/separator comparison needs a separately specified map.',
'2609.09509v2-stable-kernel-twist':'Root full primitive projected-ideal checks at changed seeds do not erase the retained Galois-stable subgroup/twist distinction. A moving-isogeny normalization still needs its original marked comparison.',
'2609.17703v1-prym-polarization':'Root actual saturated rank8 C49 lattice and three-period injection sharpen the Prym observer. They do not yield the original poly/Work2 map or full polarization comparison.',
'2609.27916-polarized-lattice':'Root actual expanded Gram remains rank2 while three periods inject the rank8 lattice. Saturation and analytic separation must be distinguished from a full polarized target map.',
'2609.33826-integral-transfer':'Signed23 second homotopies are integral local data; a uniform module transfer and original arithmetic-cell comparison still require their actual coefficient maps.',
'2609.24951v1-polynomial-Shapiro':'New signed module squares and original incident flags have explicit actions, but no polynomial-Shapiro comparison to original based arithmetic cells is constructed.',
'numerical-Cartan-2609.29598v1-polarized-integral-lattice':'The actual compact map has positive-norm kernel and loses residues; exact C49 lattice saturation does not manufacture an original Cartan/polarized comparison.',
't415-graph-bidomain-2609.18351v1':'The actual full cable bubble map has both endpoint-domain conditions and all85 readouts but positive generator residual. No original graph bidomain or physical-clock intertwiner follows.',
'2401.04477v3':'Actual U curved-loop transport and root rank8 C49 marking do not supply the original configuration cover/coefficient representation or V/K/L tethers. Central commutator factors remain explicit guards.',
'2603.26321v2':'The actual cochain full-Hplus embedding has positive generator residual. It does not repair the distinct forward-power compression/inverse-word defect or supply a commuting strict pair.',
'2609.21620v1':'Actual U shear fails a fixed metric while Work2 has a certified two-parameter phase. Neither gives the original common-frame symplectic derivative or geometric period map; spectral and polarization guards remain.',
'2609.23871v1':'Completed Heisenberg B0=0 remains distinct from nonzero O8. New same-X pi4 and C49 period injection are other invariants and do not identify the original obstruction functors.',
'2609.23941v1':'Peer algebraic theta cover advances a specific finite-cover operand, but does not supply the coupled fivefold saturated projective normalization with original134/Work2 marks.',
'2609.30236v1':'Actual selected AS3 maps fail Hodge Fil1 while source98/75 operators remain completed inputs. The polar/deRham lift and gauge still require characteristic3 integral gluing and original marking.',
'OAI376':'Peer actual initialized endpoint pair excludes the old eight-parameter family and admits a local CK escape; source-bit localization also improves. Neither gives all12 endpoint/tape semantics or the original physical clock.',
'bruin-flynn-testa-1401.0580-genus2-3torsion':'Root rank8 C49 observation does not declare an actual C6→G degree3 norm/pullback comparison with the conic image and its Prym polarization.',
'dembele-honda-tate-2023-dieudonne-kernel':'The actual selected Hodge-filter failure and full-source polarization obstruction show that finite rank alone does not identify the original Dieudonne kernel.',
'dlmf-gamma-beta-2026-10-15':'Peer selected half-Gamma normalizer and quantile localization are new actual calls; no original native EML/stopped-clock compiler is inferred.',
'huybrechts-K3-Picard-injectivity-Chow':'No principal functions for the actual K3 relation basis arise from the new integral maps. Peer local Ext2 torsion concerns another object; fixed-point, K3 and degree hypotheses remain.',
'milne-JV-Jacobian-divisorial-correspondence':'Root C49 rank8 marking is actual; the continuous U→C49 route has rank≤1. A divisorial or derived correspondence route remains open and must give the exact marked map.',
'milne-monic-modular-integrality':'Actual root projected ideals pass full polynomial checks at changed seeds; this is not by itself the original modular integral correspondence or rational descent.',
'milne-svi-Riemann-integral-Hodge':'Actual Q8 compact cup pullback is primitive integral, while root C49 period injection concerns a different lattice. A common integral Hodge correspondence is still required.',
'molin-neurohr-1707.07249':'Root expanded C49 periods are actual certified analytic operands; no original U or Work2 cycle transport is supplied by period equality.',
'neurohr-thesis-2018':'The new root three-period observer injects the expanded rank8 lattice, but full Gauss–Manin/cycle transport to original poly receivers remains open.',
'frauendiener-klein-1510.09063':'Root actual expanded C49 observer distinguishes previously hidden cycles. The original continuous map route is rank bounded, leaving explicit cochain/algebraic alternatives.',
'2609.19560v1':'New signed23 unit elimination, twelve multiplication squares and two explicit nonzero second-homotopy corrections implement a new adjacent-strand source application; uniform coherence remains.',
'2610.01948':'Complementary projections now produce literal U→T8 and its84-shear square. New centered affine Q8 action preserves punctures, while six linear actions fail and fixed metric covariance fails.',
'2609.22685v1':'The full-domain324 embedding now preserves all85 readouts and Work2 norm, with positive generator residual and full-operator lower bound. It does not identify original PF/physical states.',
'2610.02987':'Completed22 primitive-free correction and bound36 remain inputs. New23 module tests expose the next coherence defects, but no uniform original affine comparison or lifting-volume theorem is claimed.',
'brown-higgins-sivera-20231109':'Completed first twisted k remains an input on the same X. New pi4 and the nonzero next-k sphere restriction retain Laurent action; full global twisted degree-five cocycle and tower remain open.'}
sp=role['current_complete_inputs']['source_followups']['path'];s=read(sp);sel=role['current_source_consumers'];sids={r['source_id']for r in sel if r['source_kind']=='supplemental'};assert set(S)==sids,(sids-set(S),set(S)-sids)
supp=[]
for sid in sorted(sids):
 i=next(i for i,r in enumerate(s['additional_source_followups'])if r['id']==sid)
 supp.append(dict(source_id=sid,current_source_watch=ref(sp,f'/additional_source_followups/{i}'),exact_original_hypotheses_and_applications_preserved=True,current_receiver_local_comparison=S[sid],source_execution_credit=0,original_source_predicate_closed=False,automatic_promotions=0))
write('supplemental-source-comparisons-v1.json',dict(schema='Theory427IntegralSupplementalSourceComparisons-v1',rows=supp,automatic_promotions=0));si={r['source_id']:i for i,r in enumerate(supp)}
rows=[]
for r in sel:
 sid=r['source_id'];kw={}
 if r['source_kind']=='supplemental':kw['specific_source_comparison']=ref(own('supplemental-source-comparisons-v1.json'),f'/rows/{si[sid]}')
 else:
  src=s['source_actions'][int(sid)];js=[j for j,z in enumerate(orig)if z['registered_producer_obligation']==src['registered_commitment_id']];assert js
  kw['specific_source_comparisons']=[ref(own('original46-source-comparisons-v1.json'),f'/rows/{j}')for j in js]
 rows.append(dict(**r,**kw,actual_current_pass=ref(own('per-test-results-v1.json'),f"/rows/{byord[r['consumer_test_ordinal']]}"),original_consumer_interface_supplied=False,full_parent_closed=False,reference_expansion_execution_credit=0,automatic_promotions=0))
write('source-consumer-passes-v1.json.gz',dict(schema='Theory427IntegralSourceConsumerPasses-v1',rows=rows,actual_new_implementations=pin(own('source-to-execution-v1.json')),automatic_promotions=0))
print('PASS 8 source applications / 7 families;46 literal sources;49 supplemental sources;',len(rows),'consumer joins')
