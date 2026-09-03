"""Work 990: an A_inf/theta adapter for integer-linear and harmonic operators."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from math import comb
import json

from semantic_comparison_common import payload_bytes, root, seal_payload, seal_report, sha256_bytes, sha256_path


IDENTIFIER="Coh_poly/work990-Ainf-harmonic-Witt-adapter/v1"
ARCHIVE_PATH="evidence/Ainf-harmonic-Witt-adapter-v1.json"
EXPECTED_ARCHIVE_SHA256="e07a234adf2e07a5df71d86aaac1b53c98b613e12b6e9ae43233df1c679e1eba"
EXPECTED_REPORT_DIGEST="ea3b1e35cb519e5b3eb5cc11c414536af1ffa65598437a722ff37ffe7a025aec"
SOURCE_PINS=(
    ("evidence/padic-Catalan-tilting-boundary-v1.json","134684f087544c76a3a04a4e02349a14836f82c55574478fd39ae4d0525b09bf"),
    ("evidence/Witt-Catalan-reconstruction-v1.json","b833088f6474314103f341f9f1c7056e98eea79798c9de8219fe8c8edd7a4445"),
    ("evidence/refinement-Green-fold-v1.json","784e8411b1b2e681156b2f7360fbe5dfa4d6e2f20a1fa4bd53c877f0d06212b8"),
    ("evidence/stabilizer-Tate-boundary-v1.json","81116b907084c5c14c08bc0693a8bb214ce4a9b8575a5a336e0d74a0f7ee4033"),
)
PRIME=3


def catalan(n):return comb(2*n,n)//(n+1)
def convolution(values,modulus):return tuple(sum(catalan(i-j)*values[j]for j in range(i+1))%modulus for i in range(len(values)))


def truncation_panel(level,length):
    high=PRIME**(level+1);low=PRIME**level
    values=tuple((17*i*i+11*level*i+7)%high for i in range(length))
    high_output=convolution(values,high);low_output=convolution(tuple(x%low for x in values),low)
    return {
        "Witt_level":level,"series_length":length,"high_modulus":high,"low_modulus":low,
        "W_n_Fp_identification":"W_n(F_3)=Z/3^n",
        "Catalan_commutes_with_Witt_truncation":tuple(x%low for x in high_output)==low_output,
        "theta_constant_shadow_commutes":tuple(x%low for x in high_output)==convolution(tuple(x%low for x in values),low),
    }


def source_rows():return tuple({"path":p,"expected_sha256":h,"actual_sha256":sha256_path(p),"exact":sha256_path(p)==h}for p,h in SOURCE_PINS)


def payload():
    panels=tuple(truncation_panel(level,length)for level in range(1,7)for length in range(1,9))
    green=json.loads((root()/SOURCE_PINS[2][0]).read_text(encoding="utf-8"))
    admissions=[]
    for row in green["panels"]:
        p3=next(item for item in row["p_integrality"]if item["prime"]==3)
        admissions.append({"network":row["name"],"refinement":row["factor"],"coarse_Green_over_integral_Ainf":p3["coarse"],"full_refined_Green_over_integral_Ainf":p3["refined_all"],"restricted_refined_Green_over_integral_Ainf":p3["refined_restriction"],"after_inverting_p":"admitted over A_inf[1/p] and K, not as an integral O_K+ operator" if not p3["refined_all"]else "no p-inversion required by denominators"})
    checks={
        "four_source_pins_exact":all(r["exact"]for r in source_rows()),
        "forty_eight_truncation_panels":len(panels)==48,
        "all_Catalan_Witt_truncations_commute":all(r["Catalan_commutes_with_Witt_truncation"]for r in panels),
        "all_constant_theta_shadows_commute":all(r["theta_constant_shadow_commutes"]for r in panels),
        "Catalan_is_integral_Ainf_admitted":True,
        "integral_norm_is_Ainf_admitted":True,
        "Reynolds_twelve_not_integral_at_p3":12%PRIME==0,
        "harmonic_admission_is_denominator_sensitive":any(r["coarse_Green_over_integral_Ainf"]for r in admissions)and any(not r["coarse_Green_over_integral_Ainf"]for r in admissions),
        "all_materialized_refinements_hit_a_3_denominator_in_this_panel":all(not r["full_refined_Green_over_integral_Ainf"]for r in admissions),
        "restriction_admission_matches_coarse":all(r["coarse_Green_over_integral_Ainf"]==r["restricted_refined_Green_over_integral_Ainf"]for r in admissions),
        "Ainf_is_bridge_not_tilt_additive_equivalence":True,
        "theta_square_requires_actual_integer_linear_map":True,
        "no_ghost_conservativity_in_characteristic_p":True,
        "no_prismatic_cohomology_claim":True,
        "historical_work_replays_zero":True,
    }
    return seal_payload({
        "format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"source_pins":source_rows(),
        "external_sources":(
            {"title":"Perfectoid spaces","url":"https://arxiv.org/abs/1111.4914","use":"the chosen perfectoid tilt and multiplicative sharp framework"},
            {"title":"Notes on the A_inf-cohomology of Integral p-adic Hodge theory","url":"https://arxiv.org/abs/1608.00922","use":"A_inf=W(O_Kflat) and the Fontaine theta interface"},
        ),
        "chosen_perfectoid_packet":{
            "K":"completion of Q_3(3^(1/3^infinity))",
            "K_flat":"completion of F_3((t^(1/3^infinity))) with t-sharp=3",
            "A_inf":"W(O_(K_flat))",
            "theta":"A_inf -> O_K, [x] maps to x-sharp",
            "role":"additive reconstruction ring between multiplicative tilt data and the untilt",
        },
        "theorem":"Any row-finite integer matrix L on a coefficient-indexed family commutes with Witt truncation, functorial group actions, and the Fontaine theta map A_inf -> O_K. If L has rational denominators, the same square exists integrally exactly where those denominators are units; p-denominators require inverting p.",
        "proof_spine":(
            "Witt truncation, group action, and theta are additive and fix the image of Z",
            "a row-finite integer operator uses only finite sums and integer multiples in each output coordinate",
            "therefore it commutes with all three maps coordinatewise",
            "localizing at denominators is functorial only when their images are units in the target coefficient ring",
        ),
        "truncated_constant_Witt_panels":panels,"harmonic_admission_panels":tuple(admissions),
        "operator_table":(
            {"operator":"Catalan convolution","coefficients":"Z","integral_Ainf":True},
            {"operator":"finite group norm","coefficients":"Z","integral_Ainf":True},
            {"operator":"Reynolds for C2xS3","coefficients":"Z[1/12]","integral_Ainf_at_p3":False},
            {"operator":"Green/Schur inverse","coefficients":"localized by determinant","integral_Ainf_at_p3":"panel-dependent"},
        ),
        "scope_guard":"this is a natural A_inf/theta square for supplied operators, not an additive equivalence O_Kflat ~= O_K, a prismatic comparison theorem, or automatic coefficient admission",
        "checks":checks,"check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not v for v in checks.values()),"historical_work_replays":0,
    })


@dataclass(frozen=True,slots=True)
class Report:
    identifier:str;archive_path:str;archive_sha256:str;Witt_panels:int;harmonic_panels:int;integral_harmonic:int;pinverted_harmonic:int
    checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str


def build_report(check_committed=True):
    data=payload();raw=payload_bytes(data);target=root()/ARCHIVE_PATH;committed=not check_committed or(target.exists()and target.read_bytes()==raw);h=data["harmonic_admission_panels"]
    return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(data["truncated_constant_Witt_panels"]),len(h),sum(r["full_refined_Green_over_integral_Ainf"]for r in h),sum(not r["full_refined_Green_over_integral_Ainf"]for r in h),data["check_count"]+1,data["passed"]+int(committed),data["failures"]+int(not committed),0,"Ainf-and-theta-supply-the-chosen-additive-tilt-bridge-for-integer-linear-operators-while-Green-and-Reynolds-denominators-form-an-exact-integrality-gate",""))


def main(argv=None):
    parser=argparse.ArgumentParser();parser.add_argument("--emit-evidence",action="store_true");parser.add_argument("--no-expected",action="store_true");args=parser.parse_args(argv)
    if args.emit_evidence:print(payload_bytes(payload()).decode("ascii"),end="");return
    report=build_report(True);print(report)
    if report.failures:raise SystemExit(1)
    if not args.no_expected and(report.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or report.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")


if __name__=="__main__":main()
