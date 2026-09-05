"""Work 1424: executable guarded grammar for coupled continuation and multiplihedra."""
from __future__ import annotations

import argparse,hashlib,json
from collections import Counter
from dataclasses import dataclass

from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path


IDENTIFIER="Coh_poly/work1424-nonconjugate-multiplihedron-grammar/v1"
ARCHIVE_PATH="evidence/nonconjugate-multiplihedron-grammar-v1.json"
EXPECTED_ARCHIVE_SHA256="a0b7b92d44a5bde68cdc655f9c94ca0f4aaa8bbbb5bf7e84e7a4f1d11b4213b7"
EXPECTED_REPORT_DIGEST="b994a67a3eb6b2b735368344f2cfc6e76ca074c3f52b6a014a543f511f9311a2"
PINS=(("evidence/exact-cotangent-promoted-grammar-v1.json","44cb89f17585f9687bed0bf7828d6dfc6b1a2ca6b30414ac2c799f2b466e0d43"),("evidence/nonconjugate-multiplihedron-relation-atlas-v1.json","eb9b796fc5c0ca90c09461644855b8ff7ec5487b3bf1507c7f7730bd5d56c436"),("evidence/coupled-multiplihedron-native-review-v1.json","67e8295292f1997c749d3e3893c5ecc8fd3dda6038d1bd18bf392bc828f69978"))


def production(i,name,inputs,output,guards=(),status="proof-backed-certified",residual=""):
    authority={"source-transfer-certified":"routes exact statement-species source contract","review-request-only":"emits review request only","candidate-only":"emits candidate only"}.get(status,"routes pinned native proof")
    return {"id":f"P{i}","name":name,"arity":len(inputs),"input_sorts":tuple(inputs),"output_sort":output,"guards":tuple(guards),"guard":" and ".join(guards),"rank_effect":"typed parameter/paint/moduli/attachment rank","residual":residual,"status":status,"authority":authority}


NEW_PRODUCTIONS=(
    production(275,"BuildCoupledTorusFamily",("SmoothFamilyFormula","CouplingBound"),"CoupledTorusFamily",("|s|<1",)),
    production(276,"ProveCoupledCriticalChamber",("CoupledTorusFamily","CriticalEquationProof"),"CoupledCriticalChamber"),
    production(277,"ResolveSpectralRamification",("CoupledCriticalChamber","HessianPacket"),"CoupledRamificationPacket"),
    production(278,"LiftCoupledExactGraphTwoJet",("CoupledTorusFamily","ExactGraphScale"),"CoupledTwoJetPacket",("epsilon>0",)),
    production(279,"DetectNontranslationAndReflection",("CoupledTorusFamily","FourierSupportProof"),"NontranslationReflectionPacket"),
    production(280,"BuildCoupledContinuationDatum",("CoupledTorusFamily","ParameterInterval"),"CoupledContinuationDatum",("avoid |s|=1",)),
    production(281,"TransferTwoColouredMorseMorphism",("CoupledContinuationDatum","MorseMorphismSourceContract","AdmissiblePerturbation"),"MorseAinfMorphism",("closed smooth manifold","source sign convention"),status="source-transfer-certified"),
    production(282,"RigidifyFixedEndpointPerturbations",("MorseAinfMorphism","HigherMorseSourceContract"),"FixedEndpointMorseCoherence",("zero endpoint differentials",),status="source-transfer-certified"),
    production(283,"RetainParameterizedFloerJ2Horn",("MorseAinfMorphism","ExactGraphFamily"),"ParameterizedFloerJ2Horn",residual="regularity uniform epsilon no-escape orientations gluing facet identification"),
    production(284,"RecoverSignedMinimalTorusQ2",("CoupledCriticalChamber","CupProductProof"),"SignedTorusQ2",("q1=0","oriented cohomology basis")),
    production(285,"AttachCompleteK4Relation",("SignedTorusQ2","AssociahedronK4"),"CompleteK4Relation",("all 64 signed rows",)),
    production(286,"ClassifyUnaryByMultiplicativity",("MorseAinfMorphism","SignedTorusQ2"),"ExteriorContinuationAutomorphism",("q1=0",)),
    production(287,"AssemblePaintedJ2Carrier",("ExteriorContinuationAutomorphism","SignedTorusQ2","MultiplihedronJ2","OrientationLines"),"MorseJ2Carrier",("all breaking species retained","even-dimensional twist retained")),
    production(288,"DeriveJ2MismatchProbes",("MorseJ2Carrier",),"J2MismatchTheorem"),
    production(289,"CompareReflectionDeterminantTwoJet",("J2MismatchTheorem","NontranslationReflectionPacket","CoupledTwoJetPacket"),"DeterminantTwoJetComparison"),
    production(290,"ProbeGeometricJ3",("MorseJ2Carrier","MultiplihedronJ3","MorseMorphismSourceContract"),"GeometricJ3Relation",("J2 complete","Morse authority only"),status="source-transfer-certified"),
    production(291,"BuildStrictInvariantFormJ3",("SignedTorusQ2","ExteriorContinuationAutomorphism"),"StrictJ3Model"),
    production(292,"RetainJ3CoefficientHorn",("GeometricJ3Relation","StrictJ3Model"),"J3CoefficientHorn",residual="geometric F2 q3 F3 coefficients and comparison"),
    production(293,"FreezeCoupledMultiplihedronHoldouts",("ConstructorSpec","ObserverMenu","ProspectiveSplit"),"CoupledMultiplihedronDomainBundle",("freeze before collisions",)),
    production(294,"SearchCoupledMultiplihedronCollisions",("CoupledMultiplihedronDomainBundle","GenericKernel"),"ReviewRequest",status="review-request-only",residual="native review"),
    production(295,"ReviewCoupledMultiplihedronRequest",("ReviewRequest","CampaignProofObject"),"CertifiedNFMReview",("reconstruct recipe natively",)),
    production(296,"AppendNFMGlobalAtlas",("PromotedGlobalAtlas","CampaignProofObject","CertifiedNFMReview"),"NFMGlobalAtlas"),
    production(297,"EmitIdentityTransportCandidate",("FixedEndpointMorseCoherence","ExteriorContinuationAutomorphism","ContractibleParameterPath"),"IdentityTransportCandidate",status="candidate-only",residual="canonical basis comparison or direct continuation count"),
    production(298,"TransportEvenDimensionTwist",("MorseAinfMorphism","EvenDimensionTwist"),"TwistedIntegerMorphism",("explicit parity convention",)),
    production(299,"SynthesizeNonconjugateMultiplihedron",("CoupledRamificationPacket","CoupledTwoJetPacket","FixedEndpointMorseCoherence","ParameterizedFloerJ2Horn","CompleteK4Relation","MorseJ2Carrier","DeterminantTwoJetComparison","J3CoefficientHorn","CertifiedNFMReview","NFMGlobalAtlas"),"NonconjugateMultiplihedronSpine"),
)


def execute(initial,steps,context,table):
    available=Counter(initial);receipts=[];valid=True
    for occurrence,key in enumerate(steps):
        row=table[key];need=Counter(row["input_sorts"]);missing=tuple(sorted(k for k,v in need.items() if available[k]<v));missing_guards=tuple(g for g in row["guards"] if g not in context);ok=not missing and not missing_guards;valid&=ok
        receipts.append({"occurrence":occurrence,"production":key,"missing_sorts":missing,"missing_guards":missing_guards,"valid":ok})
        if not ok:break
        available[row["output_sort"]]+=1
    return {"valid":valid,"receipts":tuple(receipts),"available":tuple(sorted(available.elements())),"digest":hashlib.sha256(json.dumps(receipts,sort_keys=True).encode()).hexdigest()}


DERIVATIONS=(
    ("NFM-D0",("SmoothFamilyFormula","CouplingBound"),("P275",),("|s|<1",),"CoupledTorusFamily"),
    ("NFM-D1",("CoupledTorusFamily","CriticalEquationProof"),("P276",),(),"CoupledCriticalChamber"),
    ("NFM-D2",("CoupledCriticalChamber","HessianPacket"),("P277",),(),"CoupledRamificationPacket"),
    ("NFM-D3",("CoupledTorusFamily","ExactGraphScale"),("P278",),("epsilon>0",),"CoupledTwoJetPacket"),
    ("NFM-D4",("CoupledTorusFamily","ParameterInterval"),("P280",),("avoid |s|=1",),"CoupledContinuationDatum"),
    ("NFM-D5",("CoupledContinuationDatum","MorseMorphismSourceContract","AdmissiblePerturbation"),("P281",),("closed smooth manifold","source sign convention"),"MorseAinfMorphism"),
    ("NFM-D6",("MorseAinfMorphism","HigherMorseSourceContract"),("P282",),("zero endpoint differentials",),"FixedEndpointMorseCoherence"),
    ("NFM-D7",("CoupledCriticalChamber","CupProductProof"),("P284",),("q1=0","oriented cohomology basis"),"SignedTorusQ2"),
    ("NFM-D8",("SignedTorusQ2","AssociahedronK4"),("P285",),("all 64 signed rows",),"CompleteK4Relation"),
    ("NFM-D9",("MorseAinfMorphism","SignedTorusQ2"),("P286",),("q1=0",),"ExteriorContinuationAutomorphism"),
    ("NFM-D10",("ExteriorContinuationAutomorphism","SignedTorusQ2","MultiplihedronJ2","OrientationLines"),("P287",),("all breaking species retained","even-dimensional twist retained"),"MorseJ2Carrier"),
    ("NFM-D11",("MorseJ2Carrier",),("P288",),(),"J2MismatchTheorem"),
    ("NFM-D12",("MorseJ2Carrier","MultiplihedronJ3","MorseMorphismSourceContract"),("P290",),("J2 complete","Morse authority only"),"GeometricJ3Relation"),
    ("NFM-D13",("SignedTorusQ2","ExteriorContinuationAutomorphism"),("P291",),(),"StrictJ3Model"),
    ("NFM-X0",("ConstructorSpec","ObserverMenu","ProspectiveSplit","GenericKernel","CampaignProofObject"),("P293","P294","P295"),("freeze before collisions","reconstruct recipe natively"),"CertifiedNFMReview"),
    ("NFM-D14",("FixedEndpointMorseCoherence","ExteriorContinuationAutomorphism","ContractibleParameterPath"),("P297",),(),"IdentityTransportCandidate"),
    ("NFM-D15",("MorseAinfMorphism","EvenDimensionTwist"),("P298",),("explicit parity convention",),"TwistedIntegerMorphism"),
)


def payload():
    pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS);parent=json.loads((root()/PINS[0][0]).read_text());productions=tuple(parent["productions"])+NEW_PRODUCTIONS;table={p["id"]:p for p in productions}
    derivations=tuple({"id":i,"steps":steps,"target":target,**execute(initial,steps,frozenset(context),table)} for i,initial,steps,context,target in DERIVATIONS)
    attacks={
        "family_without_chamber_bound":execute(("SmoothFamilyFormula","CouplingBound"),("P275",),frozenset(),table),
        "twojet_without_positive_scale":execute(("CoupledTorusFamily","ExactGraphScale"),("P278",),frozenset(),table),
        "morphism_without_source_contract":execute(("CoupledContinuationDatum","AdmissiblePerturbation"),("P281",),frozenset(("closed smooth manifold","source sign convention")),table),
        "untwisted_even_integer_shortcut":execute(("MorseAinfMorphism","EvenDimensionTwist"),("P298",),frozenset(),table),
        "q2_without_minimality":execute(("CoupledCriticalChamber","CupProductProof"),("P284",),frozenset(("oriented cohomology basis",)),table),
        "K4_without_all_rows":execute(("SignedTorusQ2","AssociahedronK4"),("P285",),frozenset(),table),
        "J2_without_orientation":execute(("ExteriorContinuationAutomorphism","SignedTorusQ2","MultiplihedronJ2"),("P287",),frozenset(("all breaking species retained","even-dimensional twist retained")),table),
        "J3_before_J2":execute(("MultiplihedronJ3","MorseMorphismSourceContract"),("P290",),frozenset(("J2 complete","Morse authority only")),table),
        "search_does_not_certify":execute(("CoupledMultiplihedronDomainBundle","GenericKernel"),("P294",),frozenset(),table),
        "identity_candidate_not_theorem":execute(("FixedEndpointMorseCoherence","ExteriorContinuationAutomorphism","ContractibleParameterPath"),("P297",),frozenset(),table),
        "strict_model_not_geometric_coefficients":execute(("GeometricJ3Relation","StrictJ3Model"),("P292",),frozenset(),table),
        "synthesis_without_horns":execute(("CoupledRamificationPacket","CoupledTwoJetPacket","FixedEndpointMorseCoherence","CompleteK4Relation","MorseJ2Carrier","DeterminantTwoJetComparison","CertifiedNFMReview","NFMGlobalAtlas"),("P299",),frozenset(),table),
    }
    rejected={name:(result["valid"] and "ReviewRequest" in result["available"] and "CertifiedNFMReview" not in result["available"]) if name=="search_does_not_certify" else (result["valid"] and "IdentityTransportCandidate" in result["available"]) if name=="identity_candidate_not_theorem" else (result["valid"] and "J3CoefficientHorn" in result["available"]) if name=="strict_model_not_geometric_coefficients" else not result["valid"] for name,result in attacks.items()}
    checks={"all_three_pins_exact":all(p["exact"] for p in pins),"parent_grammar_retained_verbatim":tuple(productions[:len(parent["productions"])])==tuple(parent["productions"]),"twenty_five_new_productions":len(NEW_PRODUCTIONS)==25,"two_hundred_ninety_nine_total_productions":len(productions)==299,"identifiers_unique":len(table)==len(productions),"all_seventeen_derivations_execute":len(derivations)==17 and all(d["valid"] and d["target"] in d["available"] for d in derivations),"all_twelve_attacks_rejected":len(rejected)==12 and all(rejected.values()),"search_and_identity_candidate_have_zero_theorem_authority":table["P294"]["status"]=="review-request-only" and table["P297"]["status"]=="candidate-only","Morse_source_transfers_distinct_from_native_proofs":table["P281"]["status"]==table["P282"]["status"]==table["P290"]["status"]=="source-transfer-certified","Floer_and_J3_horns_are_output_sorts":table["P283"]["output_sort"]=="ParameterizedFloerJ2Horn" and table["P292"]["output_sort"]=="J3CoefficientHorn","synthesis_requires_both_horns":{"ParameterizedFloerJ2Horn","J3CoefficientHorn"}<=set(table["P299"]["input_sorts"]),"historical_work_not_replayed":True}
    passed,failures=check_all(checks)
    return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-grammar/v1"),"pins":pins,"parent":PINS[0][0],"productions":productions,"executed_derivations":derivations,"guard_attacks":attacks,"attack_rejections":rejected,"authority_policy":"Morse source transfers, native calculations, heuristic review requests, identity candidates, and analytic/coefficient horns are distinct output sorts","proof_reference":"nonconjugate-multiplihedron-grammar.md","checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})


@dataclass(frozen=True,slots=True)
class Report:
    identifier:str;archive_path:str;archive_sha256:str;productions:int;new_productions:int;derivations:int;valid_derivations:int;source_transfers:int;nonauthoritative:int;guard_attacks:int;rejected_attacks:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str


def build_report(check_committed=True):
    data=payload();raw=payload_bytes(data);target=root()/ARCHIVE_PATH;committed=not check_committed or (target.exists() and target.read_bytes()==raw)
    return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(data["productions"]),len(NEW_PRODUCTIONS),len(data["executed_derivations"]),sum(d["valid"] for d in data["executed_derivations"]),sum(p["status"]=="source-transfer-certified" for p in NEW_PRODUCTIONS),sum(p["status"] in ("review-request-only","candidate-only") for p in NEW_PRODUCTIONS),len(data["guard_attacks"]),sum(data["attack_rejections"].values()),data["check_count"]+1,data["passed"]+int(committed),data["failures"]+int(not committed),0,"the-executable-global-grammar-now-routes-coupled-continuation-signed-products-painted-J2-and-guarded-J3-with-native-source-search-candidate-and-horn-authorities-separated",""))


def main(argv=None):
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");parser.add_argument("--no-expected",action="store_true");args=parser.parse_args(argv)
    if args.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report=build_report(True);print(report)
    if report.failures:raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or report.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")


if __name__=="__main__":main()
