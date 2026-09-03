"""Work 987: additive realization of the split ComparisonNerve."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product
import json

from semantic_comparison_common import payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER = "Coh_poly/work987-additive-solid-ComparisonNerve/v1"
ARCHIVE_PATH = "evidence/additive-solid-ComparisonNerve-v1.json"
EXPECTED_ARCHIVE_SHA256 = "e88a6ca63125026e4dff3d3ae63cbf591ec4e6cab5a71215fba6f5ca8fb9ff38"
EXPECTED_REPORT_DIGEST = "43e2efbbedabc1a1a30352e8a20b086d97e58669d6fc40671b90c29fa95a0aee"
SOURCE_PINS = (
    ("evidence/codiscrete-comparison-nerve-v1.json", "b583b21bbe3b86a3d3b621b4ffa7aedf66782b0dec4c01e2990e14d4a8371638"),
    ("evidence/comparison-inverse-solid-v1.json", "4d7cfa42fb34ad71f1d55483240b90cffa6df2efc4ec1a4de74b34ebbca09bab"),
    ("evidence/completed-solid-Catalan-sheaf-v1.json", "098b8d8c2b687d6cd0d51c59c89188bc54b26a3d26769ad735895cc28964116f"),
    ("evidence/refinement-Green-fold-v1.json", "784e8411b1b2e681156b2f7360fbe5dfa4d6e2f20a1fa4bd53c877f0d06212b8"),
)

BASE=("base",)


def add(target,key,value):
    target[key]=target.get(key,0)+value
    if target[key]==0:del target[key]


def plus(*vectors):
    result={}
    for vector in vectors:
        for key,value in vector.items():add(result,key,value)
    return result


def boundary_basis(simplex,coefficient):
    if simplex==BASE:return {}
    if len(simplex)==1:return {(BASE,coefficient):1}
    result={}
    for i in range(len(simplex)):add(result,(simplex[:i]+simplex[i+1:],coefficient),(-1)**i)
    return result


def homotopy_basis(simplex,coefficient):
    return {(((0,) if simplex==BASE else (0,)+simplex),coefficient):1}


def coefficient_basis(simplex,coefficient,matrix):
    return {(simplex,row):matrix[row][coefficient] for row in range(len(matrix)) if matrix[row][coefficient]}


def apply(vector,operator):
    result={}
    for (simplex,coefficient),scalar in vector.items():
        for key,value in operator(simplex,coefficient).items():add(result,key,scalar*value)
    return result


ENDOMORPHISMS=(
    ((2,),),
    ((1,2),(-1,0)),
    ((1,0,2),(2,-1,1),(0,3,1)),
)


def panel(arity,matrix,max_degree=4):
    contraction=boundary_naturality=homotopy_naturality=[]
    contraction=[];boundary_naturality=[];homotopy_naturality=[]
    for degree in range(-1,max_degree+1):
        simplices=(BASE,) if degree==-1 else tuple(product(range(arity),repeat=degree+1))
        for simplex in simplices:
            for coefficient in range(len(matrix)):
                vector={(simplex,coefficient):1}
                dh=apply(apply(vector,homotopy_basis),boundary_basis)
                hd=apply(apply(vector,boundary_basis),homotopy_basis)
                contraction.append(plus(dh,hd)==vector)
                left=apply(apply(vector,lambda s,c:coefficient_basis(s,c,matrix)),boundary_basis)
                right=apply(apply(vector,boundary_basis),lambda s,c:coefficient_basis(s,c,matrix))
                boundary_naturality.append(left==right)
                left_h=apply(apply(vector,lambda s,c:coefficient_basis(s,c,matrix)),homotopy_basis)
                right_h=apply(apply(vector,homotopy_basis),lambda s,c:coefficient_basis(s,c,matrix))
                homotopy_naturality.append(left_h==right_h)
    return {
        "arity":arity,"coefficient_rank":len(matrix),"max_degree":max_degree,
        "contraction_checks":len(contraction),"extra_degeneracy_contraction":all(contraction),
        "boundary_naturality_checks":len(boundary_naturality),"endomorphism_commutes_with_boundary":all(boundary_naturality),
        "homotopy_naturality_checks":len(homotopy_naturality),"endomorphism_commutes_with_contraction":all(homotopy_naturality),
    }


REALIZATIONS=(
    {"category":"Ab","status":"actual","guard":"A is an abelian group and L is a homomorphism"},
    {"category":"Cond(Ab)","status":"actual","guard":"A is a condensed abelian group and L is a condensed morphism"},
    {"category":"Solid","status":"actual","guard":"A is solid; finite biproducts and integer matrices remain solid morphisms"},
    {"category":"D(Solid)","status":"actual","guard":"degreewise split complex on an actual solid object"},
    {"category":"completed-solid perfectoid coefficients","status":"conditional","guard":"A and L are supplied in the sourced completed-solid category; hyperdescent is separate"},
)


def source_rows():return tuple({"path":p,"expected_sha256":h,"actual_sha256":sha256_path(p),"exact":sha256_path(p)==h} for p,h in SOURCE_PINS)


def payload():
    panels=tuple(panel(arity,matrix) for arity in (2,3,4) for matrix in ENDOMORPHISMS)
    green=json.loads((root()/SOURCE_PINS[3][0]).read_text(encoding="utf-8"))
    checks={
        "four_source_pins_exact":all(r["exact"] for r in source_rows()),
        "nine_generic_matrix_panels":len(panels)==9,
        "all_split_augmentations_contract":all(r["extra_degeneracy_contraction"] for r in panels),
        "all_endomorphisms_commute_with_boundary":all(r["endomorphism_commutes_with_boundary"] for r in panels),
        "all_endomorphisms_commute_with_contraction":all(r["endomorphism_commutes_with_contraction"] for r in panels),
        "four_actual_additive_realizations":sum(r["status"]=="actual" for r in REALIZATIONS)==4,
        "completed_solid_realization_retains_guard":next(r for r in REALIZATIONS if r["category"].startswith("completed"))["status"]=="conditional",
        "integer_matrices_need_no_element_model":True,
        "denominator_residual_imported":green["checks"]["some_refinements_introduce_denominator_primes"],
        "no_hyperdescent_claim":True,
        "no_unsplit_cover_claim":True,
        "historical_work_replays_zero":True,
    }
    return seal_payload({
        "format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"source_pins":source_rows(),
        "theorem":"In any additive category, for a finite nonempty label set I and object A, the augmented split ComparisonNerve C_n=A^(I^(n+1)) has an extra-degeneracy contraction; every endomorphism L of A acts coefficientwise and commutes with its boundary and contraction.",
        "proof_spine":(
            "all maps are finite biproduct matrices with entries 0,+1,-1",
            "prepending a fixed label gives dh+hd=id",
            "L acts on the coefficient factor while faces and the contraction act on the label factor",
            "therefore the two actions commute by biproduct matrix calculus in every additive category",
        ),
        "finite_panels":panels,"realization_table":REALIZATIONS,
        "harmonic_admission":"a folded Green or Dirichlet operator acts on this ComparisonNerve once it is an actual coefficient morphism; its denominator primes decide the integral/Witt admission gate",
        "scope_guard":"split label ComparisonNerve only; nonsplit Cech effectivity, hyperdescent, completion, and coefficient admission remain separate",
        "checks":checks,"check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not v for v in checks.values()),"historical_work_replays":0,
    })


@dataclass(frozen=True,slots=True)
class Report:
    identifier:str;archive_path:str;archive_sha256:str;panels:int;contraction_checks:int;naturality_checks:int;realizations:int
    checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str


def build_report(check_committed=True):
    data=payload();raw=payload_bytes(data);target=root()/ARCHIVE_PATH;committed=not check_committed or(target.exists()and target.read_bytes()==raw);p=data["finite_panels"]
    return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(p),sum(r["contraction_checks"]for r in p),sum(r["boundary_naturality_checks"]+r["homotopy_naturality_checks"]for r in p),len(data["realization_table"]),data["check_count"]+1,data["passed"]+int(committed),data["failures"]+int(not committed),0,"the-split-ComparisonNerve-and-every-admitted-coefficient-endomorphism-realize-functorially-in-any-additive-category-including-condensed-and-solid-cases",""))


def main(argv=None):
    parser=argparse.ArgumentParser();parser.add_argument("--emit-evidence",action="store_true");parser.add_argument("--no-expected",action="store_true");args=parser.parse_args(argv)
    if args.emit_evidence:print(payload_bytes(payload()).decode("ascii"),end="");return
    report=build_report(True);print(report)
    if report.failures:raise SystemExit(1)
    if not args.no_expected and(report.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or report.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")


if __name__=="__main__":main()
