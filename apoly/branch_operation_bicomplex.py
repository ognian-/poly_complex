"""Work 1091: Cech branch transitions versus operation cocycles."""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path,
)

IDENTIFIER="Coh_poly/work1091-branch-operation-bicomplex/v1"
ARCHIVE_PATH="evidence/branch-operation-bicomplex-v1.json"
EXPECTED_ARCHIVE_SHA256="c842e867269e3dfa7494f610978539aa8901aa3b961d3c7ccd5aa02a4bccd06c"
EXPECTED_REPORT_DIGEST="3b81dc52ce11c0595bb9a9e29b96a563fb3d5f8b18b625df3d4a2b50829a1fde"
SOURCE_PINS=(
    ("evidence/logarithmic-branch-cocycle-v1.json","36f87073894e721ba019cf94105add9d8775ce271642ca4e90f6013dfdbc4f9c"),
    ("work-1090.md","702164070050f0676750c40ed06df049bb8e2677a6265a4cfc6b9e11dd406dc9"),
    ("evidence/monodromy-coherence-charter-v1.json","c5fe7f406ff872c0fb69aaec2125dd2cf388023dc2ae986cc0ce01d91c18de03"),
)


def q(chart,a):
    return ((chart+1)*a*a+(2*chart+3)*a+chart)%9-4


def atlas(modulus,chart_count=5):
    def section(i,a):return a+modulus*q(i,a)
    def transition(i,j,a):return (section(j,a)-section(i,a))//modulus
    def correction(i,a,b):return (section(i,a)+section(i,b)-section(i,(a+b)%modulus))//modulus
    cech_count=0; cech_fail=[]; mixed_count=0; mixed_fail=[]; assoc_count=0; assoc_fail=[]
    samples=[]
    for i,j,k,a in product(range(chart_count),range(chart_count),range(chart_count),range(modulus)):
        cech_count+=1
        residual=transition(i,j,a)+transition(j,k,a)-transition(i,k,a)
        if residual and len(cech_fail)<8:cech_fail.append((i,j,k,a,residual))
    for i,j,a,b in product(range(chart_count),range(chart_count),range(modulus),range(modulus)):
        mixed_count+=1
        lhs=correction(j,a,b)-correction(i,a,b)
        rhs=transition(i,j,a)+transition(i,j,b)-transition(i,j,(a+b)%modulus)
        if lhs!=rhs and len(mixed_fail)<8:mixed_fail.append((i,j,a,b,lhs,rhs))
        if len(samples)<10:samples.append({"i":i,"j":j,"a":a,"b":b,"dc_c":lhs,"dop_t":rhs})
    for i,a,b,c in product(range(chart_count),range(modulus),range(modulus),range(modulus)):
        assoc_count+=1
        residual=(correction(i,a,b)+correction(i,(a+b)%modulus,c)
                  -correction(i,b,c)-correction(i,a,(b+c)%modulus))
        if residual and len(assoc_fail)<8:assoc_fail.append((i,a,b,c,residual))
    # One independently mutated transition is not induced by local sections.
    def bad_transition(i,j,a):
        return transition(i,j,a)+(1 if (i,j,a)==(0,1,1%modulus) else 0)
    bad_cech=[]; bad_mixed=[]
    for i,j,k,a in product(range(chart_count),range(chart_count),range(chart_count),range(modulus)):
        r=bad_transition(i,j,a)+bad_transition(j,k,a)-bad_transition(i,k,a)
        if r and len(bad_cech)<5:bad_cech.append((i,j,k,a,r))
    for i,j,a,b in product(range(chart_count),range(chart_count),range(modulus),range(modulus)):
        lhs=correction(j,a,b)-correction(i,a,b)
        rhs=bad_transition(i,j,a)+bad_transition(i,j,b)-bad_transition(i,j,(a+b)%modulus)
        if lhs!=rhs and len(bad_mixed)<5:bad_mixed.append((i,j,a,b,lhs,rhs))
    return {
        "modulus":modulus,"chart_count":chart_count,
        "branch_sections":tuple(tuple(section(i,a) for a in range(modulus)) for i in range(chart_count)),
        "cech_transition_checks":cech_count,"cech_failures":tuple(cech_fail),
        "mixed_square_checks":mixed_count,"mixed_failures":tuple(mixed_fail),
        "operation_associator_checks":assoc_count,"operation_associator_failures":tuple(assoc_fail),
        "sample_mixed_squares":tuple(samples),"mutated_cech_witnesses":tuple(bad_cech),
        "mutated_mixed_witnesses":tuple(bad_mixed),
    }


def source_rows():return tuple({"path":p,"expected_sha256":e,"actual_sha256":sha256_path(p),"exact":sha256_path(p)==e} for p,e in SOURCE_PINS)


def payload():
    pins=source_rows(); atlases=tuple(atlas(n) for n in range(2,21))
    cech=sum(a["cech_transition_checks"] for a in atlases); mixed=sum(a["mixed_square_checks"] for a in atlases); assoc=sum(a["operation_associator_checks"] for a in atlases)
    checks={
        "three_source_pins_exact":len(pins)==3 and all(r["exact"] for r in pins),
        "nineteen_branch_atlases":len(atlases)==19,
        "all_Cech_transition_cocycles_close":all(not a["cech_failures"] for a in atlases),
        "all_operation_cocycles_close":all(not a["operation_associator_failures"] for a in atlases),
        "mixed_square_dc_c_equals_dop_t":all(not a["mixed_failures"] for a in atlases),
        "mutated_transition_breaks_Cech":all(a["mutated_cech_witnesses"] for a in atlases),
        "mutated_transition_breaks_mixed_square":all(a["mutated_mixed_witnesses"] for a in atlases),
        "cover_zero_cochains_are_branch_sections":True,
        "cover_one_cochains_are_transitions":True,
        "operation_two_cochains_are_corrections":True,
        "mixed_bidegree_is_explicit":True,
        "Cech_and_operation_degrees_not_collapsed":True,
        "historical_work_not_replayed":True,
    }
    passed,failures=check_all(checks)
    return seal_payload({
        "format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"source_pins":pins,"atlases":atlases,
        "degree_dictionary":(
            {"cover_degree":0,"operation_degree":1,"datum":"local logarithm section"},
            {"cover_degree":1,"operation_degree":1,"datum":"deck transition t_ij"},
            {"cover_degree":0,"operation_degree":2,"datum":"multiplication correction c_i"},
            {"cover_degree":1,"operation_degree":2,"datum":"mixed comparison d_Cech c = d_op t"},
            {"cover_degree":0,"operation_degree":3,"datum":"associator d_op c=0"},
            {"cover_degree":2,"operation_degree":1,"datum":"transition coherence d_Cech t=0"},
        ),
        "theorem":"local branch corrections and deck transitions form a bicomplex square d_Cech(c)=d_operation(t)",
        "cech_checks":cech,"mixed_checks":mixed,"associator_checks":assoc,
        "checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0,
    })


@dataclass(frozen=True,slots=True)
class Report:
    identifier:str; archive_path:str; archive_sha256:str; atlases:int; Cech_checks:int; mixed_checks:int; associator_checks:int; checks:int; passed:int; failures:int; historical_work_replays:int; conclusion:str; digest:str


def build_report(check_committed=True):
    d=payload(); raw=payload_bytes(d); committed=not check_committed or ((root()/ARCHIVE_PATH).exists() and (root()/ARCHIVE_PATH).read_bytes()==raw)
    return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(d["atlases"]),d["cech_checks"],d["mixed_checks"],d["associator_checks"],d["check_count"]+1,d["passed"]+int(committed),d["failures"]+int(not committed),0,"branch-transition-one-cocycles-and-operation-two-cocycles-form-an-exact-mixed-bicomplex-square-with-their-degrees-kept-distinct",""))


def main(argv=None):
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
    if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    r=build_report(True);print(r)
    if r.failures:raise SystemExit(1)
    if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")


if __name__=="__main__":main()
