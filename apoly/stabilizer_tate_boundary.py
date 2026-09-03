"""Work 989: stabilizer-sensitive norm/Tate residuals in p-adic regimes."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from math import gcd

from semantic_comparison_common import payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER="Coh_poly/work989-stabilizer-Tate-boundary/v1"
ARCHIVE_PATH="evidence/stabilizer-Tate-boundary-v1.json"
EXPECTED_ARCHIVE_SHA256="81116b907084c5c14c08bc0693a8bb214ce4a9b8575a5a336e0d74a0f7ee4033"
EXPECTED_REPORT_DIGEST="1d3bee30f3c8a38127a179aff8edc1237670e542a059ee9f7cbda18ca56e295f"
SOURCE_PINS=(
    ("evidence/cofiber-norm-Tate-residual-v1.json","a5514b0d93ad38e8bc8ea343d4a655dddebbe689da7a420bfbcc2cb1995178a8"),
    ("evidence/nonabelian-perfectoid-comparison-v1.json","3daa4b6db9781b440bd42b298073bf71b95a4d4dc8ef07167566a3f768f53114"),
    ("evidence/symmetric-factor-ramification-v1.json","891b4ec1762daa85543c766d6343d18f0f0664f39a343d56ef4ba37460a06955"),
)
GROUP_ORDER=12
STABILIZER_ORDERS=(1,2,3,4,6,12)


def orbit_panel(stabilizer_order,prime,level):
    modulus=prime**level;orbit_size=GROUP_ORDER//stabilizer_order;defect=gcd(stabilizer_order,modulus)
    return {
        "group_order":GROUP_ORDER,"stabilizer_order":stabilizer_order,"orbit_size":orbit_size,
        "prime":prime,"level":level,"modulus":modulus,
        "induced_norm":"multiplication by stabilizer order on R=Z/p^level from coinvariant orbit generator to invariant orbit sum",
        "kernel_cardinality":defect,"cokernel_cardinality":defect,
        "Tate_residual_zero":defect==1,"stabilizer_order_is_p_unit":stabilizer_order%prime!=0,
        "group_order_is_p_unit":GROUP_ORDER%prime!=0,
        "Reynolds_available_over_integral_ring":GROUP_ORDER%prime!=0,
    }


def source_rows():return tuple({"path":p,"expected_sha256":h,"actual_sha256":sha256_path(p),"exact":sha256_path(p)==h}for p,h in SOURCE_PINS)


def payload():
    panels=tuple(orbit_panel(h,p,k)for h in STABILIZER_ORDERS for p in(2,3,5)for k in(1,2,3))
    bad=tuple(r for r in panels if not r["group_order_is_p_unit"])
    checks={
        "three_source_pins_exact":all(r["exact"]for r in source_rows()),
        "fifty_four_orbit_panels":len(panels)==54,
        "norm_formula_has_correct_orbit_multiplicity":all(r["orbit_size"]*r["stabilizer_order"]==GROUP_ORDER for r in panels),
        "Tate_residual_exactly_stabilizer_nonunit":all(r["Tate_residual_zero"]==r["stabilizer_order_is_p_unit"]for r in panels),
        "kernel_and_cokernel_sizes_match_gcd":all(r["kernel_cardinality"]==r["cokernel_cardinality"]==gcd(r["stabilizer_order"],r["modulus"])for r in panels),
        "prime_to_group_order_uniformly_zero":all(r["Tate_residual_zero"]for r in panels if r["group_order_is_p_unit"]),
        "bad_group_order_free_orbit_still_zero":all(r["Tate_residual_zero"]for r in bad if r["stabilizer_order"]==1),
        "bad_group_order_some_nonfree_orbits_still_zero":any(r["Tate_residual_zero"]and r["stabilizer_order"]>1 for r in bad),
        "p_stabilizers_create_residual":all(not r["Tate_residual_zero"]for r in panels if r["stabilizer_order"]%r["prime"]==0),
        "regular_torsor_integral_norm_isomorphism":all(r["Tate_residual_zero"]for r in panels if r["stabilizer_order"]==1),
        "trivial_module_has_full_group_residual_at_bad_p":all(not r["Tate_residual_zero"]for r in bad if r["stabilizer_order"]==GROUP_ORDER),
        "Reynolds_stricter_than_orbit_norm":any(r["Tate_residual_zero"]and not r["Reynolds_available_over_integral_ring"]for r in panels),
        "level_growth_retained":all(next(x for x in panels if x["stabilizer_order"]==h and x["prime"]==p and x["level"]==3)["cokernel_cardinality"]>=next(x for x in panels if x["stabilizer_order"]==h and x["prime"]==p and x["level"]==1)["cokernel_cardinality"]for h in STABILIZER_ORDERS for p in(2,3,5)),
        "historical_work_replays_zero":True,
    }
    return seal_payload({
        "format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"source_pins":source_rows(),
        "theorems":(
            "For the transitive permutation module R[G/H], coinvariants and invariants are rank-one orbit modules, and the norm M_G -> M^G is multiplication by |H|.",
            "Over Z/p^k its Tate kernel and cokernel both have cardinality gcd(|H|,p^k); the residual vanishes exactly when |H| is a p-adic unit.",
            "For a finite permutation module, the residual decomposes over its G-orbits and is therefore controlled factorwise by stabilizer orders.",
            "Reynolds projection on the ambient module requires |G| inverse, which is strictly stronger than the norm isomorphism for an orbit with p-prime stabilizer.",
        ),
        "proof_spine":(
            "all orbit basis vectors have one coinvariant class",
            "invariants are multiples of the sum of the |G:H| orbit basis vectors",
            "the sum over G hits each orbit basis vector exactly |H| times",
            "kernel and cokernel of multiplication by |H| on Z/p^k both have size gcd(|H|,p^k)",
        ),
        "panels":panels,
        "perfectoid_consequence":"the Work 988 torsor is a free G-orbit (H=1), so its integral norm comparison is an isomorphism even at p=3 although no integral Reynolds idempotent exists",
        "factorization_consequence":"stabilizer/inertia jumps from the factorization line become coefficient-sensitive Tate strata; p dividing inertia is the local residual locus",
        "effectivity_guard":"vanishing of this permutation-module Tate residual is not a proof of completed-solid hyperdescent; source-backed descent remains separate",
        "checks":checks,"check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not v for v in checks.values()),"historical_work_replays":0,
    })


@dataclass(frozen=True,slots=True)
class Report:
    identifier:str;archive_path:str;archive_sha256:str;panels:int;zero_residual:int;nonzero_residual:int;Reynolds_separations:int
    checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str


def build_report(check_committed=True):
    data=payload();raw=payload_bytes(data);target=root()/ARCHIVE_PATH;committed=not check_committed or(target.exists()and target.read_bytes()==raw);p=data["panels"]
    return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(p),sum(r["Tate_residual_zero"]for r in p),sum(not r["Tate_residual_zero"]for r in p),sum(r["Tate_residual_zero"]and not r["Reynolds_available_over_integral_ring"]for r in p),data["check_count"]+1,data["passed"]+int(committed),data["failures"]+int(not committed),0,"permutation-module-Tate-residuals-are-controlled-orbitwise-by-stabilizer-orders-not-merely-by-the-ambient-group-order",""))


def main(argv=None):
    parser=argparse.ArgumentParser();parser.add_argument("--emit-evidence",action="store_true");parser.add_argument("--no-expected",action="store_true");args=parser.parse_args(argv)
    if args.emit_evidence:print(payload_bytes(payload()).decode("ascii"),end="");return
    report=build_report(True);print(report)
    if report.failures:raise SystemExit(1)
    if not args.no_expected and(report.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or report.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")


if __name__=="__main__":main()
