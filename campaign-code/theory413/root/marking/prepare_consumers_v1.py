"""Literal changed-receiver feedback; propagation is not new execution."""
from pathlib import Path
import json,gzip,hashlib
D=Path('campaign-code/theory413/root/marking')
def read(p):
 p=Path(p);return json.loads(gzip.decompress(p.read_bytes())if p.suffix=='.gz'else p.read_bytes())
def pin(p):
 p=Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def ref(p,q):return dict(manifest=pin(p),json_pointer=q,full_record_preserved=True)
def put(n,d):(D/n).write_text(json.dumps(d,indent=2)+'\n')
rp='campaign-code/theory413/opening-continuity/root-marking-portfolio-v1.json';role=read(rp)
records={r['ordinal']:r for r in read(D/'proposed-records-v1.json')['records']}
def route(n):return ref(D/'proposed-records-v1.json',f'/records/{[83,88,89].index(n)}')
responses={}
def group(ids,n,probe,debt):
 for sid in ids:assert sid not in responses;responses[sid]=(n,probe,debt)
group(['t403-integral-actual-compact-period-cup-square','t404-integral-actualalgebraic-period-cup','t405-integral-actual-elliptic-marking-square','t406-integral-actual-elliptic-C-square','t410-integral-integral-primitive6-Hodge-quotient','t410-conic-elliptic-Betti-Work2-comparison','t410-integral-mixed-Eplus-Eomega-target','t412-geometric-mixed-two-primary-kernel'],83,
 records[83]['statement'],'The actual halfperiod/kernel comparison now supplies named compactH1points. The full original higher cochain, cup and deRham map is a different receiver; no such map follows from a finite abelian kernel. '+records[83]['remaining_operand'])
group(['t403-integral-signed-cycle-ambient-Fold-rewrite','t403-retained-signed-cycle-constructor','t404-source-finite-map-cycle-multiplicities','t409-integral-cycle-recipe-choice-and-Chow-composition','t410-catalog-Chow-effective-functions-and-composition','t410-catalog-Chow-equality-witness-output','t412-principal-functions-beyond36-catalog'],88,
 records[88]['statement'],'Exact signs distinguish C and its opposite2h-C; multiplicity1 follows from the nonzero other sheet at the generic point. A relation outside the saturated rank28image is not a constructed function. '+records[88]['remaining_operand'])
group(['t403-integral-historical-ruling-elliptic-product-shift','t403-refined-open-forgetting-kills175','t403-graph-cup-faithfulness-obstruction','t409-integral-actual-curve-compact-open'],83,
 'Named mixed2torsion points and the new deRham elliptic operand improve compactcurve input. Testing the actual domain still leaves the open puncture map and highercell comparison absent: an abelian variety map cannot restore175classes killed by forgetting or a nonzero graphH2 cup.',
 'Construct the actual puncture-avoiding restriction and higher cochain map; compare the integral lane new175link homotopyinverse only on its own refinedcubicalreceiver.')
group(['t403-analytic-genuine-K3-period-Fisher','t404-original-marking-rational-reconstruction','t405-polarized-period-bounded-reconstruction-domain','t404-analytic-actual-two-period-marked-connection','t405-analytic-equal-primitive-cost-marked-period'],83,
 'The mixed halfperiod labels are now actual branchpoints, with orientation inspected independently. The analytic lane supplies Eplus second-kind residue3 and degree8pullback24. These changed exact period operands still do not supply a K3Fisher metric, a precisionbound for arbitrary annihilator reconstruction, or an equalcost analytic continuation policy.',
 'An actual geometric K3period operator and metric normalization, certified inverse-domain bounds and equalprimitivecost comparison remain; retain origin,branch and2pii conventions.')
group(['t404-conic-genus-one-pencil-model','t404-geometry-conics','t404-geometry-pencil','t405-geometry-next-pencil'],88,
 'Six explicit opposite conics now give180actualcurve inputs and the48divisor span has fullNS18. The two unconstructed principalrelations are a concrete obstruction to treating all equivalent recipes as explicit functions. A larger divisor span alone does not produce a pencil section or identify the original index.',
 'Apply the new marked oppositeclasses to the actual genus-one pencil linearconditions; compute basepoints, section/index, and needed rational functions separately.')
group(['t404-source-vertical-line-bundle-sign','t405-geometry-next-sign'],88,
 'The literal opposite ideals retain V+B rather than V-B; their section relation fixes the sign and multiplicity. LocalNS monodromy is nontrivial order3 at±1, so local linebundle/section continuation cannot be silently read as globalsinglevalued descent.',
 'Construct actual relative chart transitionfunctions and global sign-normalized descent cocycles on a cover; retain the completed local linebundle existence.')
group(['t406-conic-complex-Hensel-joint-embedding','t409-Kummer-field-inverse-target-transport'],89,
 'The named2torsionpoints and six oppositeconics use the retained complexplace. The source root mechanism detects a compulsory order3local permutation abovea±1, so any proposed coefficientcover must absorb it. This is a new exact check on a proposed fieldtransport, not the original ordered eight-label comparison.',
 'Construct the compatible eight-label complex/finite-field map and coefficientcover; compare its inertia to the new localorder3constraint.')
group(['t408-root-two-remaining-geometric-glue-roots','t410-two-target-conic-deformation-and-monodromy','t411-joint-conic-etale-family-original-transport','t412-finite-NS-monodromy-marked-conic-family'],89,
 records[89]['statement'],records[89]['remaining_operand'])
group(['t408-root-conic-inverse-domain-and-degree-bound'],88,
 'The opposite-sheet inverse construction is literal on six existing quadratics, with exact class2h-C and smoothness. It enlarges the functiondomain to a saturated rank28subspace of rank30. Finite-field quartic factorization alone does not prove geometric splitting or broaden the period-annihilator success criterion.',
 'Prove larger inverse success domains and precision/degree bounds, using the two uncovered relation directions as concrete tests and preserving hostile annihilator controls.')
group(['t407-integral-signed-product-positive-metric-obstruction','t407-cup-versus-positive-Work2-polarization','t408-integral-positive-geometric-Work2-criterion','t408-root-geometric-positive-metric-to-Work2'],83,
 'The explicit mixedkernel gives geometric polarization input. The integral lane independently constructs the original signed compact Poincare permutation and minimum metric; the analytic lane gives actualEplus deRham residue3. These are now concrete potential operands, but their domains differ and no map equating alternatingcup with positiveWork2energy is inferred.',
 'Construct the actual map joining these operands with normalized positive metric and boundarydomain; retain the rawcellweight versus harmonicminimum distinction.')
group(['t405-correspondence-integral-image-smith-consumption'],83,
 'Every named mixedkernel point passes the actual integraladjoint halfperiod test, and the lone Eplus halfperiod fails. This is a stronger geometric check than the old imageSmith factors for exactly these five maps.',
 'Identify any proposed correspondence with these actual maps before composing transfers; preserve coefficientvariance and originalmarking.')
group(['t405-original-marking-full-compact-divisor-adapter','t406-original-anti8-divisor-equations','t406-resonant-branch-line-invariant-marking','t406-tauplus-sigma-noninvariant-divisor-producer','t407-original134-integral-compact-gluing','t407-original134-compatible-family-transport','t408-root-integral-Hodge40-cycle-lattice','t404-geometry-class40','t404-geometry-marking','t405-geometry-next-marking'],89,
 'The six oppositeconics have explicit original22/NS18coordinates; localNS18 monodromy at±1 has characteristic1^12Phi3^3. FixedHodge40 and the full integralNS18 generation remain completed. The new inertia character constrains an eventual relative18/special84/original134 transport but does not supply its finite comparisonmatrix.',
 'Build the original externallymarked transport and globalcover; preserve all fixedconstructor results and use the new sheetclasses/inertia as exact compatibility checks.')
group(['t411-geometric-realization-of-marked-torsion-gluing','t412-geometric-dual-kernel-equations-and-marking'],83,
 records[83]['statement'],'The full36pointkernel is geometric, but expanded quotient equations, canonicalCartierdual identification of older chosenlabels and globalfamily descent remain. No additionalgenus2level3complement is implied.')
group(['t411-complementary-genus2-level-three-marking'],83,
 'The new mixedkernel adds two-primary points. Their coprime-primary decomposition proves that they cannot supply the missing symplectic three-primary complement in JG[3]. The prior norm-conic subgroup remains the same maximalisotropicH; two-torsion halfperiod labels do not alter its Weil pairing.',
 'Find actual normdivisors outside the existing isotropic subgroup, compute nontrivial pairings and full symplectic level3 labels at a compatibleplace.')
expected={q['discovery_id']for q in role['complete_current_discovery_consumers']}
assert set(responses)==expected,(expected-set(responses),set(responses)-expected)
rows=[]
for q in role['complete_current_discovery_consumers']:
 sid=q['discovery_id'];n=q['consumer_test_ordinal'];_,probe,debt=responses[sid]
 rows.append(dict(discovery_id=sid,consumer_test_ordinal=n,exact_original_consumer=q['complete_current_question'],current_actual_receiver_pass=route(n),new_receiver_local_probe=probe,remaining_original_receiver_input=debt,full_original_discovery_closed=False,independent_execution_credit=0,automatic_promotions=0))
put('discovery-consumer-probes-v1.json',dict(schema='Theory413MarkingDiscoveryConsumers-v1',rows=rows,automatic_promotions=0))
source_routes={
 'MS1908.03221v2':'t408-root-conic-inverse-domain-and-degree-bound',
 'pham-explicit-cycles-2609.27301':'t403-integral-actual-compact-period-cup-square',
 'schuett-shioda-2010-elliptic-surfaces':'t404-geometry-pencil',
 'pichon-pharabod-2401.05131v2':'t407-original134-compatible-family-transport',
 'huybrechts-k3-nef-pencil-proposition3.10':'t404-geometry-pencil',
 'vertical-line-bundle-sign-2609.38442v1':'t405-geometry-next-sign',
 'dlmf-23.6-elliptic-periods-1.2.8':'t404-analytic-actual-two-period-marked-connection',
 'villaflor-loyola-1812.03964v5-conic-periods':'t408-root-conic-inverse-domain-and-degree-bound',
 '2609.33826-integral-transfer':'t405-correspondence-integral-image-smith-consumption',
 'numerical-Cartan-2609.29598v1-polarized-integral-lattice':'t408-root-geometric-positive-metric-to-Work2',
 'milne-svi-Riemann-integral-Hodge':'t412-geometric-mixed-two-primary-kernel',
 'huybrechts-K3-Picard-injectivity-Chow':'t412-principal-functions-beyond36-catalog',
 'bruin-flynn-testa-1401.0580-genus2-3torsion':'t411-complementary-genus2-level-three-marking',
 'stacks-03PA-06NE-etale-conic-lifting':'t412-finite-NS-monodromy-marked-conic-family',
 'milne-abelian-varieties':'t412-geometric-dual-kernel-equations-and-marking',
 'milne-JV-Jacobian-divisorial-correspondence':'t412-geometric-mixed-two-primary-kernel'}
sp=role['complete_inputs']['source_consumer_probes']['path'];sources=[]
for i,s in enumerate(read(sp)['rows']):
 n=s['consumer_test_ordinal']
 if n not in records:continue
 _,probe,debt=responses[source_routes[s['source_id']]]
 sources.append(dict(predecessor_source_consumer_row_index=i,consumer_test_ordinal=n,source_id=s['source_id'],exact_original_source_consumer=ref(sp,f'/rows/{i}'),current_actual_receiver_pass=route(n),new_receiver_local_probe=probe,remaining_marked_source_receiver_input=debt,original_source_predicate_closed=False,fresh_source_reading=False,fresh_reading_credit='Fresh sourceimplementation is separately itemized in exact-source-reads-v1; inherited consumerpropagation has no newreading or executioncredit.',independent_execution_credit=0,automatic_promotions=0))
put('source-consumer-probes-v1.json',dict(schema='Theory413MarkingSourceConsumers-v1',rows=sources,automatic_promotions=0))
bp=role['literal_binding_obligations']['exact_binding_manifest']['path'];bindings=read(bp)['rows'];watch=[]
facet={
 't403-discussion-geometric-cochain-comparison':(83,'Actual36pointkernel and EplusdeRham residue now supply named geometric operands; integral originalPoincare/minimummetric is a distinct receiver. An explicit geometric highercochain/deRham/positiveenergy comparison is still required.'),
 't404-discussion-k3-eight-section-conic-realization':(88,'Six literal oppositeconics extend174to180, with class2h-C and multiplicity1. The48divisor functionimage is saturated rank28but fullrelationsrank30, leaving two actual missing directions. FixedHodge40 remains an input; originalordered marking is not inferred.'),
 't404-discussion-k3-original-marking-finite-matrix':(89,'Order3localNS18inertia at±1 is an actual obstruction to unramified/trivial globalmarking. It constrains but doesnotconstruct the original externallymarked finitecomparison or fullmonodromygroup.')}
for i in role['literal_binding_obligations']['mandatory_literal_binding_indices']:
 b=bindings[i];n,probe=facet[b['facet_id']]
 watch.append(dict(**{k:b[k]for k in ['commitment_id','facet_id','binding_index','current_array_index','all_context_indices']},exact_literal_binding=ref(bp,f'/rows/{i}'),consumer_test_ordinal=n,current_producer_records=[route(n)],new_receiver_local_probe=probe,remaining_original_receiver_input=records[n]['remaining_operand'],full_original_binding_closed=False,automatic_promotions=0,independent_execution_credit=0))
put('consumer-handoff-v1.json',dict(schema='Theory413MarkingConsumerHandoff-v1',owned_literal_bindings=[],watched_producer_passes=watch,counts=dict(tests=3,source_consumers=len(sources),discovery_consumers=len(rows),discovery_groups=len(expected),watched_producer_bindings=len(watch)),opening_role=pin(rp),automatic_promotions=0,original_questions_preserved=True))
print('PASS complete rootconsumerpasses',len(rows),len(sources),len(watch))
