"""Freeze18advisory attempt records and version-pinned source/probe evidence."""
import hashlib
import json
from datetime import datetime,timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[3]
OUT=Path(__file__).resolve().parent
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def write(p,x):p.write_text(json.dumps(x,indent=2,sort_keys=True)+'\n')

SOURCES={
 'ordered-circuit':('../poly-assist/sources/arxiv/2609.16345v1/source/main.tex',[[506,545],[870,970],[1375,1438]],'Actual ordered signed circuits, every powered relator, endpoint quotient/component wedge and tree-clique-spanner hypothesis. Native inverse must be separately verified.'),
 'augmentation-filtration':('../poly-assist/sources/arxiv/2609.38002/source/MachaoNSeriesRealizationAndFiniteQuotientDescent.tex',[[145,310]],'Weighted augmentation ideals, finite-degree phi kernel, central extension; no source-global membership/completion theorem used.'),
 'affine-preimage':('../poly-assist/sources/arxiv/2609.38497/source/iclr2027.tex',[[370,510]],'Non-square affine preimages, empty spaces, composition variance and tangent basepoint; program complexity claims not verified.'),
 'exterior-Schreyer':('../poly-assist/sources/arxiv/2609.37610/source/main.tex',[[96,108],[225,239],[242,350],[430,497]],'Field-scoped PBW and relative square ideal, sign-correct subtree lifting; no integral general comparison producer supplied.'),
 'rational-H-diagram':('../poly-assist/sources/arxiv/2609.34822/source/DG-models_paper.tex',[[1197,1275]],'Full rational diagram multiplication, noncanonical underlying splitting; not a characteristic2 or integral native adapter.'),
 'source-box-geometry':('../openai/math/preprints/Incompressible-Box-Transport-and-Finite-Computation-September-27-2026/build/geometry.tex',[[26,78],[248,323]],'Neighborhood curl localization and solid-box routing source mechanisms; actual recorder routing/table still required.'),
 'source-box-coding':('../openai/math/preprints/Incompressible-Box-Transport-and-Finite-Computation-September-27-2026/build/coding-conventions.tex',[[138,185]],'Whole-tail interval conventions and effective diagonal motion/forcing boundaries.'),
 'source-native-box-layout':('../openai/math/lean/OAI/MathematicalPhysics/NavierStokes/BalancedTransport/CompiledGeometry.lean',[[53,89]],'Literal prefix boxMap/layout affine equality and balanced lengths; no fresh external Lean build claimed.'),
 'source-digit-separation':('../openai/math/lean/OAI/MathematicalPhysics/NavierStokes/BalancedTransport/BoxCoding.lean',[[130,168]],'Odd digits, full closed box definition, inverse/domain boundaries.'),
 'orthogonal-metric-shadow':('../poly-assist/sources/arxiv/2610.00263/source/cyclotomic_forms_joa_algebra_first_v9.tex',[[95,155]],'Read after a weight-spectral query returned it. Actual source is a cyclotomic metric shadow; retains absolute-weight/label and coarseness guards, not SNC machinery. This is a documented wrong-domain retrieval and orthogonal observation, not theorem promotion.'),
 'wrong-domain-spectral-1':('../poly-assist/sources/arxiv/2609.23740v1/source/main.tex',[[537,578]],'Returned weight-spectral slot anchor is a weighted Schur/operator passage in the current primary bytes. Not used as SNC theorem authority.'),
 'wrong-domain-spectral-2':('../poly-assist/sources/arxiv/2609.28869v1/source/arXiv_to_be_edited_GL_Book_Sep_16_2026.tex',[[300,360]],'Actual inspected passage is parabolic boundary/Leray cohomology. Does not supply our SNC weight sequence.'),
 'wrong-domain-spectral-3':('../poly-assist/sources/arxiv/2609.34664v1/source/comparison_theorem_preprint.tex',[[284,365]],'Actual inspected passage is filtered functor/group cohomology. Does not supply our SNC weight sequence.'),
}

# questionID|actual probes|specific substantive result|exact missing producers
INVENTORY=r"""
original-poly-affine-cube-cover|affine_metric,compactification|Actual geometric coordinate tori and singular winding maps; derivative metric family and SNC compactification computed. No native marked integral chain equivalence claimed.|NativeCellularAffineComparison preserving meridians, deck action, all84topclasses and C4=0
object-variety-law-adapter|abelian_metric_Gamma_RDIC_bridge,retained_choices|Named algebraic abelian surface shear has actual addition/inverse maps, full tensor metric and normalized response comparison; retained native choice transport checked separately.|NativeAllArityLawCellularAdapter carrying object support, arity, AW corrections and coherent composition
retained-splitting-parallel-transfer|retained_choices,deck_chain_metric_period|All4diagonal dual-number sections transport under the actual deck map, while the nonzero native-cell parallel0/epsilon obstruction persists. Exact rational H-diagram source hypotheses inspected.|EntireNonlocalSplittingFibreComparison and any changed receiver resolving the retained parallel obstruction
work2-original-nonuniform-radius|deck_chain_metric_period|Dense324-cell nonuniform cochain receives nontrivial integral/coboundary correction, with all85periods and324equations retained; deck equivariance of the full feasible set is proved. No full optimal radius claimed.|FullNonuniformIntegerBranchOptimalityOrUniversalRadiusCertificate; no period may be removed
exterior-schreyer-general-transfer|exterior|Source PBW/relative-Schreyer proof inspected with coefficient guard; explicit integral15word truncated exterior adapter checked on native cochains, leaving80attachment classes.|GeneralSignedGradedHigherComparison and IntegralDescentBeyondFieldSource
376-poly-whole-box-map|prefix_object_metric_prism_preimage|Actual whole-tail prefix maps and inverse checked; literal formal chain/prism relations hold, and curved singular isotopy supplies a separate chain homotopy.|OriginalNativeWholeBoxRealizationFunctor; formal or singular R3port cannot cast into rank84original model
376-object-retained-transition|prefix_object_metric_prism_preimage|Actual two-tag transitions retain independent tails/history; explicit projected-output equality has distinct histories; affine preimage retains full history fibres.|TrueRecorderRetainedStateArityControlAdapter and full object comparison beyond generic digits1,3
t356-affine-native-chain|affine_metric,compactification,deck_chain_metric_period|Native deck chain automorphism and actual affine geometric cycles are supplied separately; exact SNC weight dimensions enrich the receiver but do not identify their chains.|NativeMarkedAffineIntegralChainEquivalenceWithRetainedChoices; filtered integral extension remains missing
t356-source-filtration|filtration,group|Exact source kernel mechanism tested on actual nativeF14atdegrees1,2 via91Magnus witnesses and on actual deckC3augmentation; rational coefficient collapse is explicit.|HigherDegreeNativeFiltrationKernelAndComparison, with free route/deck/affine groups kept distinct
ordered-circuit-work2-relift|group|All17native ordered circuits reconstructed; source endpoint quotient has52vertices/12components, complete signed circuit lift coverage and explicit articulation wedge; powered families retained.|NativeOMG_BBGGroupInverseOrChangedReceiverAdapter; actual ordered graph lift is not that group inverse
group-tree-path-presentation|group|Native packet words form free basisF14;40legal maximal-tree Tietze moves listed. Triangle-free cycles rule out source tree-clique-spanner hypothesis;14free-disk eliminations are explicitly changed receiver.|ActualSourceNativeHigherAttachingWords and LegalSourceGroupComparison outside the frozen fragment
poly-work2-polynomial-extension|deck_chain_metric_period,exterior|Actual deck chain/correction transport retains integral coefficients and torus-attachment coupling. The nonintegral polynomial v0/5 has exact81defects and cannot descend to completed closed class after any integral/coboundary repair.|NativeHigherOrGeometricIntegralExtensionAndQuantitativeCorrection, retaining splitting fibres; no exclusive affine dependency
object-jacobian-metric-gamma-rdic|abelian_metric_Gamma_RDIC_bridge,affine_metric,prefix_object_metric_prism_preimage|Full derivative and tensor metrics distinguish determinant-equal actual maps; namedE²T4Haar-normalized Gamma/constant-transport domain bridge constructed. OldT3/multiplier/native all-law casts rejected.|NativeAllLawAndTraceDomainAdapterToOriginalClients; actual separateT4bridge is local scope
poly-affine-metric-distortion|affine_metric,deck_chain_metric_period|Actual cube-cover logarithmic homothety is proved, global Euclidean lower/upper distortion fails on actual hypersurface points. Native cell metric transport is addressed separately.|GeometricCellularEnergyNormComparison with explicit constants on a declared metric/domain; noncompact Euclidean global bounds are obstructed
poly-affine-period-compactification|compactification,affine_metric|Actual SNC Fermat compactification and rational Gr_W H3dimensions10,30,20,24 reconstructed; four primitive geometric log-period cycles supplied. Three-point triple strata retained.|Full84NativePeriodProducer, IntegralFilteredChainMapAndWeightExtensions, deck-character/action comparison
metric-attachment-response|deck_chain_metric_period,abelian_metric_Gamma_RDIC_bridge|Actual fixedGdeck Laplacian commutator is nonzero despite determinant1; transported fullGconjugates projectors and preservesD3rank4+80residuals. Named geometric full-metric response bridge also supplied.|NewGeometricCellularAddressedDifferentialMetricTraceComparison; best-approximation and attachment debt remain separate
376-compiler-swept-prism|prefix_object_metric_prism_preimage|Actual determinant-one H_swhole-box path gives curved singular prism identity; exact60simplex formal triangle chain verifies dQ-Qd=P01+P12-P02and all seams. Neither adds originalC4orC5.|SourceActualGlobalRoutedIsotopyToNativeChainFunctor, including neighborhoods, simultaneous boxes and observer avoidance
t356-source-affine-preimage|prefix_object_metric_prism_preimage,abelian_metric_Gamma_RDIC_bridge|Source nonsquare affine preimage mechanism applied to actual prefix constraints/history fibres, with empty admitted-history control and retained tags; actual full derivative/shear domains compared.|TypedNativeCompilerAffineSpacePreimageWithEmptyBasepointAndLawGuards beyond these literal maps; nonlinear generic inverse remains unsupported
"""


def main():
    sources=[]
    for sid,(p,ranges,note) in SOURCES.items():
        path=ROOT/p;data=path.read_bytes();lines=data.decode().splitlines(keepends=True)
        sources.append(dict(source_contact_id=sid,path=p,bytes=len(data),sha256=sha(path),line_ranges=ranges,
                            selected_span_sha256=hashlib.sha256(''.join(''.join(lines[a-1:b]) for a,b in ranges).encode()).hexdigest(),
                            note=note,authority='bounded-exact-source-investigation-advisory',full_paper_review=False,mirror_written=False))
    primary=json.loads((OUT/'deligne-primary-pin.json').read_text())
    write(OUT/'source-investigation.json',dict(schema='Theory357PolyWork2SourceContacts-v1',combined_roles=['exact-source-reader','receiver-adapter','skeptical-control','orthogonal-surprise'],
                                              source_contacts=sources,primary_classical_source=primary,
                                              routing_boundary='Original-slot literal retrieval returned unrelated homonyms and omitted earlier group source; exact inherited source path and primary bytes supplied bounded fallback. No source proximity promotion.',automatic_promotions=0))
    questions={r['commitment_id']:r for r in map(json.loads,(ROOT/'campaign-code/theory357/questions/questions.jsonl').read_text().splitlines())}
    probes=json.loads((OUT/'actual-probes.json').read_text());records=[]
    source_for={
      'group':['ordered-circuit'],'filtration':['augmentation-filtration','ordered-circuit'],'retained_choices':['rational-H-diagram'],
      'exterior':['exterior-Schreyer'],'prefix_object_metric_prism_preimage':['source-box-geometry','source-box-coding','source-native-box-layout','source-digit-separation','affine-preimage'],
      'abelian_metric_Gamma_RDIC_bridge':['affine-preimage','orthogonal-metric-shadow'],'compactification':['Deligne-HodgeII-primary'],
      'affine_metric':[],'deck_chain_metric_period':[],
    }
    for line in INVENTORY.strip().splitlines():
        cid,refs,result,missing=line.split('|');refs=refs.split(',');q=questions[cid]
        assert all(ref in probes for ref in refs)
        records.append(dict(schema='Theory357QuestionProposalProbeFeedback-v1',commitment_id=cid,question_sha256=q['question_sha256'],
                            original_question=q['original_question'],original_completion_test=q['original_completion_test'],
                            inherited_status=q['inherited_status'],status='attempted-local-partial; broad-scope-pending-root-adjudication',
                            proposal_origin='frozen receiver question plus disclosed inherited suggestions and bounded exact-source review; not suggestion-blind first-origin credit',
                            executed_probe_refs=[{'path':'campaign-code/theory357/poly-work2/actual-probes.json','section':ref,'sha256':sha(OUT/'actual-probes.json')} for ref in refs],
                            source_contact_ids=sorted({s for ref in refs for s in source_for[ref]}),
                            substantive_result=result,authority='receiver-local-written-argument-and-exact-computational-companion; not-formally-verified; root-review-required',
                            missing_producer={'research_sort':missing,'status':'unsupplied-beyond-the-local-result','not_an_impossibility_claim':True},
                            strongest_successor_question='Supply or resolve '+missing+' on the exact registered receiver without dropping its retained facets.',
                            alternate_routes_retained=q['alternate_angles'],registered_facets=q['registered_facets'],registered_guards=q['guards'],
                            automatic_promotions=0,original_question_closed=False,source_global_claim_promoted=False))
    assert len(records)==18 and len({r['commitment_id'] for r in records})==18
    (OUT/'portfolio.jsonl').write_text(''.join(json.dumps(r,sort_keys=True)+'\n' for r in records))
    paths=[p for p in OUT.iterdir() if p.is_file() and p.name!='manifest.json']
    paths += [ROOT/'apoly/theory357_poly_work2.py',ROOT/'tests/test_theory357_poly_work2.py']
    write(OUT/'manifest.json',dict(schema='Theory357PolyWork2PortfolioManifest-v1',frozen_at=datetime.now(timezone.utc).isoformat(),
                                 question_freeze_sha256='4fce8bb16d8e2a38d5a851adeeacfdc82dc2b4c182f13fc7941d5535d3ce9235',
                                 commitment_ids=[r['commitment_id'] for r in records],attempt_count=18,original_questions_closed=0,automatic_promotions=0,
                                 files=[dict(path=str(p.relative_to(ROOT)),bytes=p.stat().st_size,sha256=sha(p)) for p in sorted(paths)],
                                 authority='advisory packet; root alone integrates authoritative records',
                                 test_receipt='Six independent receiver/control tests passed; exact signed-word, triple-strata and actual tensor/domain guards retained.',
                                 family_count_or_independence_claim=None))
    print(json.dumps({'attempts':18,'portfolio_sha256':sha(OUT/'portfolio.jsonl'),'manifest_sha256':sha(OUT/'manifest.json')}))


if __name__=='__main__':main()
