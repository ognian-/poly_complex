"""Five root candidate records. No authoritative publication or promotion."""
from pathlib import Path
import json,hashlib,importlib.util
D=Path(__file__).resolve().parent;REPO=D.parents[2]
def pin(p):
 p=Path(p);p=p if p.is_absolute()else REPO/p;b=p.read_bytes()
 return dict(path=str(p.relative_to(REPO)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def ref(p,j):return dict(manifest=pin(p),json_pointer=j,full_record_preserved=True)
s=importlib.util.spec_from_file_location('materializer',D.parent/'opening-engineering/materialize_tests_v1.py');m=importlib.util.module_from_spec(s);s.loader.exec_module(m)
tests=m.materialize_tests(json.load(open(D/'opening/execution-view-v1.json')))
statements={
77:'For the actual selected octic fourfold, im(T^8-I) is primitive of rank900 over Z[1/2]. The integral natural tensor comparison, affine puncture control, exact order8 invariants and Gysin map carry the primitive localized curve image. Consequently every nonzero integral Smith factor is a power of2 and rank is900 modulo every odd prime. A literal minus-character target lattice has rank300 from256 constraints on512 orbit coordinates; constraint rank drops212 to211 at2, an excluded-prime control, not the fourfold mod2 rank.',
79:'The individual original294 unprojected complete intersection Z with e[Z]=A cannot remain a flat Hodge class identically on the k1 curved branch, because A lies outside its exactly classified persistent plane V1. A finite base cover cannot repair this obstruction. Its self-intersection is320, primitive square288, unselected primitive residual square256, and residual after orthogonal projection toV1 square832/3. Compatible original combinations and their unselected transport remain the correct comparison target; existing relative V1 cycles are unaffected.',
83:'An actual order4 C49 field map phi:(v,w,h,s,p)->(-v,-w,i*h,s,p) extends the realized deck subgroup to C4 x C3 x C3 of order36. Exact action on all49 retained forms has eigenvalue dimensions13,12,12,12. The free quotient has genus13 with explicit field equations over the degree2 elliptic quotient E0->E1. This supplies actual geometric maps, while the elliptic isogeny cannot bypass the retained E0-to-K3 nonisogeny obstruction and does not supply original Work2/18/84/134 comparisons.',
88:'The geometric compiler receives an explicit genus13 quotient and an actual saturated six-loop lattice with unimodular rank2 pairing quotient plus a rank4 Prym kernel. These supply original C49 field and chain operands. They do not produce the132 missing K3 supports or resolve the remaining principal conic phases. The fixed-catalogue174 rational-function recipes and312 relation witnesses are already inputs; moving-support transport, composition and original markings remain the unfinished clauses.',
89:'All six literal old A/B closed lifts are now expressed in the reviewed geometric98 basis by exact circle/star intersections and isolated192bit radical continuation. Their homology rank is6, with no integral relations and index2 in saturation, although their restricted Gram rank is2. The four A/B component differences form the full saturated pairing radical and an actual rank4 Prym-kernel lattice. Saturated pairing Smith factors are1,1; all49 form actions of the actual order4 symmetry are also explicit.'}
remaining={
77:'Determine the2-primary integral monodromy Smith factors and original24/Pham coordinate maps; place the selected V1 classes, distinguish nativeT fromT8 and compare strict/total transforms. The graph Smith2,2,8 is not the fourfold Smith form.',
79:'Construct compatible combinations of original294 unprojected cycles whose selected projection is inV1, and test their unselected Hodge transport and marked Chow comparison. Retain quartic ambiguity, minimal horizontal equations and unrestricted strict/total corrections; do not retry transporting the obstructed individualZ on this branch.',
83:'Construct the integral98 matrix of phi and remaining geometric144 actions, actual quotient/Prym cochain maps, original18/84/134 and Work2/deRham comparisons. The degree2 elliptic quotient remains in the same isogeny class and does not evade the retained target obstruction.',
88:'Resolve original principal cube-root phases and multiplicities for the degree192 conic candidate; produce genuinely new132 supports. Consume fixed174/312 as established inputs and pursue moving-support transport/composition/original markings. Compare new C49 Prym and octic producers through actual marked maps.',
89:'Compute certified nonzero periods on the new rank4 Prym classes and full49x98 matrix, integrate phi into geometric98 and remaining144 actions, then original18/84/134 and Work2 comparisons. Use six-loop independence and halfcycle gluing as fixed inputs, never infer relations from restricted Gram rank.'}
evidence={77:['octic-target-integral-output-v1.json'],79:['octic-original-class-obstruction-output-v1.json','octic-original-class-checks-v1.json'],83:['ns-order4-forms-output-v1.json'],88:['ns-order4-forms-output-v1.json','ns-old-loop-saturation-output-v1.json'],89:['ns-old-loop-coordinates-output-v1.json','ns-old-loop-saturation-output-v1.json','ns-order4-forms-output-v1.json']}
proofs={77:'octic-localized-monodromy-v1.md',79:'octic-original-class-obstruction-v1.md',83:'ns-geometric-comparison-v1.md',88:'ns-geometric-comparison-v1.md',89:'ns-geometric-comparison-v1.md'}
rows=[]
for n in [77,79,83,88,89]:
 t=tests[n-1]
 rows.append(dict(id=f't425-root-{n}',ordinal=n,lane='root-geometry',record_kind='scoped-result',actual_receiver=t['actual_receiver'],statement=statements[n],construction=statements[n],
 evidence=[pin(D/f)for f in evidence[n]],proof=pin(D/proofs[n]),additional_proofs=[],
 authority_class='candidate-written-proof-and-exact-computation',authority='candidate-written-proof-and-exact-computation',
 family_ids=['octic-localized-integral-monodromy'if n==77 else'original-octic-class-obstruction'if n==79 else'C49-actual-order4-and-oldloop-comparison'],
 guards=['Actual receiver, coefficient, orientation, branch and source hypotheses retained.','Independent reconstruction and root admission remain required.','No general Hodge, arbitrary class algebraization, parent closure or native Source port follows.'],
 remaining_operand=remaining[n],next_exact_test=remaining[n],source_ids=['massey-9908101','2609.35467','2609.23093v1']if n==77 else ['frauendiener-klein-1510.09063','neurohr-thesis-2018']if n in[83,88,89]else[],
 full_current_test=t['source'],full_inherited_test=t['full_inherited_question_and_guards_ref'],current_qualifications=t['mandatory_current_receiver_qualifications'],
 completed_results_are_inputs=True,full_parent_closed=False,broader_parent_closed=False,full_original_predicate_closed=False,native_ports=0,native_composable=False,semantic_executable=False,root_adjudicated=False,automatic_promotions=0,root_adoption_required=True))
out=D/'proposed-records-v1.json';assert not out.exists();out.write_text(json.dumps(dict(schema='Theory425RootProposedRecords-v1',records=rows,automatic_promotions=0,omitted_runtime_ordinal=87),indent=2)+'\n')
print('Five root candidate records; authoritative admission remains separate.')
