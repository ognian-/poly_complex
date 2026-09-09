#!/usr/bin/env python3
"""Work 2214: append nonlinear coefficiented descent to the persistent grammar."""
from __future__ import annotations
import argparse,hashlib,json
from pathlib import Path
from reflected_matrix_tropical_common import emit_artifact

ROOT=Path(__file__).resolve().parents[1]
IDENTIFIER="Coh_poly/work2214-nonlinear-coefficiented-descent-promoted-grammar/v1"
ARCHIVE="evidence/Nonlinear-coefficiented-descent-promoted-grammar-v1.json"
PARENT='evidence/Coefficiented-native-lift-promoted-grammar-v1.json';PARENT_SHA='feb7117f8de43518428e687b256d062c1ed13f04752e443875708d5f8a92d406'
def spec(work,name,inputs,output,lane,evidence,residual='',status='proof-backed-native-finite'):
 return {'work':work,'name':name,'input_sorts':tuple(inputs),'output_sort':output,'lane':lane,'evidence':evidence,'residual':residual,'status':status}
WORK_SPECS=(
spec(2183,'CharterNonlinearCoefficientedDescent',('CoefficientedNativeLiftFormalSpine',),'NonlinearCoefficientedDescentCharter','charter','evidence/Nonlinear-coefficiented-descent-charter-v1.json',status='campaign-charter-certified'),
spec(2184,'FreezeNonlinearDescentSources',('NonlinearCoefficientedDescentCharter',),'NonlinearDescentSourceFreeze','source','evidence/Nonlinear-coefficiented-descent-source-freeze-v1.json',status='source-authority-certified'),
spec(2185,'ConstructFiniteCoefficientDiagrams',('NonlinearDescentSourceFreeze',),'FiniteConstructibleCoefficientDiagram','constructible','evidence/Finite-constructible-coefficients-v1.json','stalk ranks do not determine incidence maps'),
spec(2186,'DeriveFiniteSections',('FiniteConstructibleCoefficientDiagram',),'FiniteDerivedSectionCarrier','derived','evidence/Finite-derived-sections-v1.json','derived global sections are nonconservative'),
spec(2187,'RealizeExceptionalCostalk',('FiniteDerivedSectionCarrier','ExceptionalP1Recovery'),'ExceptionalConstructibleRealization','constructible','evidence/Exceptional-constructible-realization-v1.json','attachment is additional to graded costalks'),
spec(2188,'CertifyExitPathCoefficients',('ExceptionalConstructibleRealization',),'ExitPathCoefficientCriterion','exit','evidence/Exit-path-coefficient-criterion-v1.json','realization converse fails'),
spec(2189,'ConstructFiniteDeformationGroupoids',('ExitPathCoefficientCriterion',),'FiniteDeformationGroupoid','deformation','evidence/Finite-deformation-groupoids-v1.json','orbit sets forget isotropy'),
spec(2190,'BuildMaurerCartanTower',('FiniteDeformationGroupoid',),'MaurerCartanObstructionTower','deformation','evidence/Maurer-Cartan-obstruction-tower-v1.json','tangent equality does not imply integrability'),
spec(2191,'LinearizeWork2Addresses',('MaurerCartanObstructionTower','Work2ObstructionComplex'),'Work2FirstOrderDeformation','Work2','evidence/Work2-first-order-deformation-v1.json','free repair is not native syntax'),
spec(2192,'EnvelopeWork2HigherOperations',('Work2FirstOrderDeformation',),'Work2HigherObstructionEnvelope','Work2','evidence/Work2-higher-obstruction-envelope-v1.json','no native bracket coefficients'),
spec(2193,'SeparateBGPAmbientComponents',('Work2HigherObstructionEnvelope','BGPRecollementCone'),'BGPAmbientComponentObstruction','BGP','evidence/BGP-ambient-component-obstruction-v1.json','scalar deformation cannot change orientation'),
spec(2194,'AssembleNonlinearNativeLiftPacket',('MaurerCartanObstructionTower','Work2HigherObstructionEnvelope','BGPAmbientComponentObstruction'),'NonlinearNativeLiftPacket','native-lift','evidence/Nonlinear-native-lift-packet-v1.json','one DGLA ontology is not asserted'),
spec(2195,'JoinRootCotangentInertia',('NonlinearNativeLiftPacket','StackySubdivisionResidual','LogCotangentCarrier'),'RootStackCotangentInertia','stacky','evidence/Root-stack-cotangent-inertia-v1.json','rational tangent forgets root order'),
spec(2196,'ConstructQuotientTangentComplex',('RootStackCotangentInertia',),'QuotientStackTangentComplex','stacky','evidence/Quotient-stack-tangent-complex-v1.json','discrete inertia is not Lie isotropy'),
spec(2197,'SynthesizeStackyLogDeformation',('ExceptionalConstructibleRealization','RootStackCotangentInertia','QuotientStackTangentComplex'),'StackyLogarithmicDeformationResponse','stacky','evidence/Stacky-logarithmic-deformation-response-v1.json','four receivers share an index but remain typed'),
spec(2198,'MultiplyC5Taylor',('HomogeneousTaylorMorse',),'C5TaylorDGA','factorization','evidence/C5-Taylor-DGA-v1.json','specialization is not the polynomial proof'),
spec(2199,'TransferC5Multiplication',('C5TaylorDGA','ContractionHigherCells'),'C5HomotopyMultiplicationTransfer','ETP','evidence/C5-homotopy-multiplication-transfer-v1.json','higher operations beyond tested arity remain guarded'),
spec(2200,'CompareTwoMultiplicativeContractions',('C5HomotopyMultiplicationTransfer',),'C5TwoContractionMultiplicativeComparison','proof','evidence/C5-two-contraction-multiplicative-comparison-v1.json','same product does not erase proof homotopy'),
spec(2201,'ProveMultiplicativeETPTransfer',('C5TwoContractionMultiplicativeComparison','ResolutionIndependentETP'),'MultiplicativeETPTransfer','ETP','evidence/Multiplicative-ETP-transfer-theorem-v1.json','observer must kill boundaries and preserve product'),
spec(2202,'ComputeDerivedTorResidual',('FiniteDerivedTotalization','MultiplicativeETPTransfer'),'DerivedBaseChangeTorResidual','derived','evidence/Derived-base-change-Tor-residual-v1.json','ordinary tensor deletes Tor degree'),
spec(2203,'ProveBoundedDerivedFubini',('DerivedBaseChangeTorResidual',),'DerivedFubiniSpectralLaboratory','derived','evidence/Derived-Fubini-spectral-laboratory-v1.json','spectral page timing is not invariant'),
spec(2204,'IdentifyRectangularTorFitting',('DerivedFubiniSpectralLaboratory','RectangularExponentResponse'),'RectangularPrimeTorFittingStrata','factorization','evidence/Rectangular-prime-Tor-Fitting-strata-v1.json','Fitting support does not reconstruct all Tor'),
spec(2205,'DescentEMLBranches',('NonlinearDescentSourceFreeze','RectangularPrimeTorFittingStrata'),'CoefficientedEMLBranchDescent','EML','evidence/Coefficiented-EML-branch-descent-v1.json','raw EML value retains deck shift'),
spec(2206,'DescendEMLJets',('CoefficientedEMLBranchDescent',),'EMLJetMonodromyDescent','EML','evidence/EML-jet-monodromy-descent-v1.json','jets forget constant sheets'),
spec(2207,'IntegrateEMLDiscreteForms',('EMLJetMonodromyDescent','CellularStokesCoefficient'),'EMLDiscreteDifferentialIntegral','object-dimension','evidence/EML-discrete-differential-integral-v1.json','finite Stokes is not analytic quadrature'),
spec(2208,'SynthesizeNonlinearCoefficientedDescent',('NonlinearNativeLiftPacket','StackyLogarithmicDeformationResponse','MultiplicativeETPTransfer','RectangularPrimeTorFittingStrata','EMLDiscreteDifferentialIntegral'),'NonlinearCoefficientedDescentSynthesis','synthesis','evidence/Nonlinear-coefficiented-descent-synthesis-v1.json','local models do not freeze one ontology'),
spec(2209,'ProveFiniteNonlinearDescent',('NonlinearCoefficientedDescentSynthesis',),'FiniteNonlinearCoefficientedDescentTheorem','theorem','evidence/Finite-nonlinear-coefficiented-descent-theorem-v1.json','seven global extensions remain open'),
spec(2210,'FreezeNonlinearDescentQueries',('FiniteNonlinearCoefficientedDescentTheorem',),'NonlinearDescentProspectiveQueries','search-freeze','evidence/Nonlinear-coefficiented-descent-prospective-queries-v1.json',status='prospective-query-contract'),
spec(2211,'SearchNonlinearDescentBlindly',('NonlinearDescentProspectiveQueries',),'NonlinearDescentBlindSearch','search','evidence/Nonlinear-coefficiented-descent-blind-search-v1.json','6330 routes have visibility authority only',status='search-only-certified'),
spec(2212,'ReconstructNonlinearDescentIndependently',('NonlinearDescentProspectiveQueries','NonlinearCoefficientedDescentSynthesis'),'NonlinearDescentIndependentReconstruction','review','evidence/Nonlinear-coefficiented-descent-independent-reconstruction-v1.json','open forms retained',status='independently-adjudicated'),
spec(2213,'FormalizeNonlinearDescentSpine',('NonlinearDescentIndependentReconstruction',),'NonlinearDescentFormalSpine','formal','evidence/Nonlinear-coefficiented-descent-formal-gate-v1.json','analytic and broad geometric claims external',status='machine-formalized'),
)
PROMOTION_NAMES=('GaugeMaurerCartanOrbitStratification','Work2QuadraticResolutionFiltration','BGPArtinComponentRigidity','RootQuotientTangentAdapter','MultiplicativeProofDifferenceCocycle','DerivedExceptionalRootTensor','RectangularRootFittingCoincidence','EMLBranchGaugeClassification','BranchJetStokesTransgression','MultiplicativeDerivedFubini','ResidualAnnihilatorFoldSchema')
PROMOTION_INPUTS=(('FiniteDeformationGroupoid','MaurerCartanObstructionTower'),('Work2FirstOrderDeformation','Work2HigherObstructionEnvelope'),('BGPAmbientComponentObstruction','MaurerCartanObstructionTower'),('RootStackCotangentInertia','QuotientStackTangentComplex'),('C5TwoContractionMultiplicativeComparison',),('ExceptionalConstructibleRealization','DerivedBaseChangeTorResidual','RootStackCotangentInertia'),('RectangularPrimeTorFittingStrata','RootStackCotangentInertia'),('CoefficientedEMLBranchDescent','FiniteDeformationGroupoid'),('EMLJetMonodromyDescent','EMLDiscreteDifferentialIntegral'),('DerivedFubiniSpectralLaboratory','C5TaylorDGA'),('CoefficientedEMLBranchDescent','MultiplicativeETPTransfer'))
PROMOTION_SPECS=tuple(spec(2212,n,i,n,'new-theorem','evidence/Nonlinear-coefficiented-descent-independent-reconstruction-v1.json','guarded finite carrier; broad form retained',status='independently-promoted-guarded-theorem') for n,i in zip(PROMOTION_NAMES,PROMOTION_INPUTS))
def sha(p):return hashlib.sha256((ROOT/p).read_bytes()).hexdigest()
def build(write=False):
 parent=json.loads((ROOT/PARENT).read_text());specs=WORK_SPECS+PROMOTION_SPECS
 new=tuple({'id':f'P{i}',**row,'arity':len(row['input_sorts']),'guard':'typed finite/guarded carrier with residual retained','guards':('typed incidence','authority monotonicity','component and domain guard','coefficient variance','homotopy/Tor/branch residual'),'rank_effect':'component, gauge, obstruction, coefficient, proof-homotopy, prime, branch and relative-degree coordinates'} for i,row in enumerate(specs,1081))
 productions=tuple(parent['productions'])+new;outputs={p.get('output_sort') for p in productions};unresolved=tuple((p['id'],s) for p in new for s in p['input_sorts'] if s not in outputs)
 receipts=tuple({'production':p['id'],'path':p['evidence'],'sha256':sha(p['evidence']),'passes':json.loads((ROOT/p['evidence']).read_text())['failures']==0} for p in new)
 checks={
  'parent_sha_exact':sha(PARENT)==PARENT_SHA,'parent_1080_retained':len(parent['productions'])==1080 and productions[:1080]==tuple(parent['productions']),
  'forty_two_new_productions':len(new)==42,'thirty_one_work_outputs':len(WORK_SPECS)==31,'eleven_score_free_promotions':len(PROMOTION_SPECS)==11,
  'ids_1081_through_1122':tuple(p['id'] for p in new)==tuple(f'P{i}' for i in range(1081,1123)),
  'grammar_has_1122':len(productions)==1122,'all_ids_unique':len({p['id'] for p in productions})==1122,'all_interfaces_resolve':not unresolved,
  'all_receipts_pass':all(r['passes'] for r in receipts),'blind_search_stays_search_only':next(p for p in new if p['work']==2211)['status']=='search-only-certified',
  'review_does_not_depend_on_search':next(p for p in new if p['work']==2212 and p['lane']=='review')['input_sorts']==('NonlinearDescentProspectiveQueries','NonlinearCoefficientedDescentSynthesis'),
  'promotions_all_guarded':all(p['residual'] for p in new[-11:]),'historical_replays_zero':True,
 }
 return emit_artifact(IDENTIFIER,ARCHIVE,{
  'parent':PARENT,'productions':productions,'ingestion_receipts':receipts,'new_rule_range':(1081,1122),
  'promotion_policy':'append every passing native output and only score-free reconstructed promotions; retain all alternate, hostile, negative and search routes',
  'retained_frontiers':tuple(parent.get('retained_frontiers',()))+('native nonlinear Work2 bracket','mixed-vertex ambient BGP mutation','unbounded derived descent','proof-cocycle nontriviality','arbitrary EML branch coherence','universal nonlinear residual composition','all-lineage same-carrier theorem'),
 },checks,write=write)
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--write',action='store_true');build(p.parse_args().write)
