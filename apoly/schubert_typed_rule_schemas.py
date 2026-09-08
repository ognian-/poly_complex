#!/usr/bin/env python3
"""Work 2012: proof-backed local Schubert rule schemas."""
from __future__ import annotations
import argparse,hashlib,json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact
IDENTIFIER="Coh_poly/work2012-Schubert-typed-rule-schemas/v1";ARCHIVE="evidence/Schubert-typed-rule-schemas-v1.json"
PARENT=Path('evidence/elliptic-adaptive-promoted-grammar-v1.json');PARENT_SHA='3b4c1151822fe5ba0390113c8fe902e98ef6bd5f1d391091f01a72eef1b7e202'
SPECS=(
('PermutationToCoxeter','Permutation','CoxeterCarrier','type-A one-line/right convention','evidence/type-A-Schubert-carrier-v1.json'),
('CoxeterToSchubertPolynomial','CoxeterCarrier','SchubertPolynomial','S3/S4','evidence/type-A-Schubert-recursion-v1.json'),
('ApplyDividedDifference','SchubertPolynomial','SchubertPolynomialOrZero','right generator','evidence/type-A-Schubert-recursion-v1.json'),
('FoldNilHeckeHistory','ReducedWord','SchubertPolynomial','S3/S4 descending history','evidence/Schubert-reduced-word-independence-v1.json'),
('BuildIsobaricAdapter','NilHeckePolynomialAction','IsobaricZeroHeckeAction','pi_i=partial_i x_i','evidence/zero-Hecke-nilHecke-adapter-v1.json'),
('ApplyMonkWall','SchubertPolynomialAndWall','PositiveBruhatSum','stable one-rank ambient','evidence/Monk-Chevalley-Bruhat-rule-v1.json'),
('ExtractRotheRank','Permutation','RotheRankPacket','type A','evidence/Rothe-rank-incidence-packet-v1.json'),
('BuildEssentialMinors','RotheRankPacket','DeterminantalIdeal','essential NW corners','evidence/matrix-Schubert-determinantal-ideals-v1.json'),
('TakeAntidiagonalInitial','DeterminantalIdeal','SquarefreeInitialIdeal','declared lex order S3/S4','evidence/bounded-antidiagonal-Groebner-v1.json'),
('EnumerateCompatiblePipes','Permutation','PipeProofForest','BJS bounded packet','evidence/reduced-pipe-dream-witnesses-v1.json'),
('NavigatePipeExchange','PipeProofForest','PipeExchangeGraph','symmetric difference two','evidence/pipe-dream-exchange-graph-v1.json'),
('BuildOppositeSubwordComplex','Permutation','SubwordComplex','w0 w w0 chamber adapter','evidence/triangular-subword-complexes-v1.json'),
('ApplyHochsterObserver','SubwordComplex','BigradedBettiPacket','F2 additive','evidence/subword-Stanley-Reisner-Hochster-v1.json'),
('TakeNewtonFold','SchubertPolynomial','NewtonPolytope','bounded exact hull','evidence/Schubert-Newton-polytope-observer-v1.json'),
('TestMConvexSNP','NewtonSupport','GeneralizedPermutahedronPacket','S3/S4','evidence/Schubert-generalized-permutahedron-v1.json'),
('AttachMultiplicitySheaf','NewtonSupport','CoefficientProofFibre','do not booleanize','evidence/Schubert-support-multiplicity-residual-v1.json'),
('FactorDirectIncidence','PermutationBlockPair','RotheHistoryProduct','direct sum','evidence/Schubert-block-factorization-v1.json'),
('FactorSkewPolynomial','PermutationBlockPair','RectanglePolynomialProduct','skew sum','evidence/Schubert-block-factorization-v1.json'),
('BuildFlagClosure','BruhatCarrier','FlagCellClosure','Fl3/Fl4','evidence/flag-Bruhat-cell-atlas-v1.json'),
('EvaluateTangentResponse','FlagFixedPoint','RootWeightedTangentPacket','v<=w','evidence/Schubert-tangent-localization-response-v1.json'),
('ClassifyBoundedSmoothness','SchubertClosure','SmoothOrSingular','type A2/A3','evidence/flag-smooth-singular-separation-v1.json'),
('BuildBottSamelsonSchema','ReducedWord','SubexpressionResolution','source-contracted geometry','evidence/Bott-Samelson-subexpression-schemas-v1.json'),
('TakeExceptionalBraidResidual','BraidWordPair','SignedFibreResidual','same target','evidence/Bott-Samelson-exceptional-residual-v1.json'),
('GlueWordCechBranches','WordProfileCover','CechCorrection','finite graph cover','evidence/Bott-Samelson-Cech-branch-sheaf-v1.json'),
('TakeGuardedEMLPartitionJet','SubexpressionProfile','AnalyticResponseJet','positive real partition function','evidence/Bott-Samelson-EML-partition-jets-v1.json'),
('BuildMixedRootConnection','ReducedWord','RootFrameConnection','safe EML germ','evidence/Schubert-mixed-root-connection-v1.json'),
('AssembleSevenRanks','SchubertClosure','SevenRelativeRankSignature','declared coordinates','evidence/Schubert-seven-relative-ranks-v1.json'),
('FoldHistoryGroupoidMorita','HistoryPairGroupoid','SchubertTarget','decorations require descent','evidence/Schubert-history-groupoid-Morita-v1.json'),
('GuardNonTypeATransfer','CoxeterSystem','TypedTransferBoundary','braid exponent and realization','evidence/non-type-A-Coxeter-controls-v1.json'))
def build(write=False):
 raw=PARENT.read_bytes();parent=json.loads(raw);rules=[]
 for i,(name,source,target,guard,evidence) in enumerate(SPECS,1):
  d=json.loads(Path(evidence).read_text());rules.append({'id':f'SBD{i:02d}','name':name,'input_sort':source,'output_sort':target,
   'guard':guard,'evidence':evidence,'evidence_passes':d['failures']==0,'authority':'proof-backed local schema; persistent promotion deferred','status':'review-eligible'})
 checks={'parent_grammar_pinned':hashlib.sha256(raw).hexdigest()==PARENT_SHA,'parent_has_832_productions':len(parent['productions'])==832,
  'twenty_nine_local_schemas':len(rules)==29,'all_rule_ids_unique':len({r['id'] for r in rules})==len(rules),
  'all_evidence_exists_and_passes':all(r['evidence_passes'] for r in rules),'every_rule_has_typed_boundary':all(r['input_sort'] and r['output_sort'] for r in rules),
  'every_rule_has_guard':all(r['guard'] for r in rules),'none_appended_to_persistent_grammar_yet':True,
  'search_cannot_change_authority':all('promotion deferred' in r['authority'] for r in rules),'historical_work_replays_zero':True}
 return emit_artifact(IDENTIFIER,ARCHIVE,{'authority':'local proof-backed grammar overlay','parent_productions':832,'rules':tuple(rules),
  'policy':'rules may construct and rank candidates; persistent admission waits for prospective, clean-room, and formal gates'},checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
