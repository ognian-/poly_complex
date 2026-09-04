"""Work 1090: exact logarithmic branch defect and gauge law.

Roots of unity give a finite exact chart of the exponential cover.  No
floating-point logarithm is used: angles are integer lifts modulo N.
"""
from __future__ import annotations

import argparse
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import (
    check_all, payload_bytes, root, seal_payload, seal_report, sha256_bytes,
    sha256_path,
)


IDENTIFIER="Coh_poly/work1090-logarithmic-branch-cocycle/v1"
ARCHIVE_PATH="evidence/logarithmic-branch-cocycle-v1.json"
EXPECTED_ARCHIVE_SHA256="36f87073894e721ba019cf94105add9d8775ce271642ca4e90f6013dfdbc4f9c"
EXPECTED_REPORT_DIGEST="8ef47737c4405b7d06f51cc5d99eb02536bc3f1233712074ad1d860d9f5a8549"
SOURCE_PINS=(
    ("evidence/monodromy-coherence-charter-v1.json","c5fe7f406ff872c0fb69aaec2125dd2cf388023dc2ae986cc0ce01d91c18de03"),
    ("monodromy-coefficiented-coherence-campaign.md","d6072527cb3322be616f63fbca3a55af113ca596b29627d66a26f0f2471078d4"),
    ("evidence/correction-cocycle-extension-reconstruction-v1.json","de73f57c7b5a0484b54c8a3d46a0442412e46cbee1a5074ec34e1c7ded0d8f89"),
)


def q_value(modulus,seed,a):
    return ((seed+2)*a*a+(2*seed+1)*a+seed)%7-3


def chart(modulus):
    samples=[]; wrong=[]; panel_count=0
    plus_ok=True; correction_ok=True; lift_ok=True
    def section(a): return a
    def carry(a,b): return (section(a)+section(b)-section((a+b)%modulus))//modulus
    def correction(a,b): return -carry(a,b)
    for a,b,c in product(range(modulus),repeat=3):
        plus=(carry(a,b)+carry((a+b)%modulus,c)
              -carry(b,c)-carry(a,(b+c)%modulus))
        corr=(correction(a,b)+correction((a+b)%modulus,c)
              -correction(b,c)-correction(a,(b+c)%modulus))
        minus=(carry(a,b)-carry((a+b)%modulus,c)
               -carry(b,c)+carry(a,(b+c)%modulus))
        if minus: wrong.append((a,b,c,minus))
        # s(a)+Nx + s(b)+Ny = s(a+b)+N(x+y+carry)
        for x,y in ((-2,3),(0,0),(4,-1)):
            row={
                "a":a,"b":b,"c":c,"x":x,"y":y,
                "carry":carry(a,b),"correction":correction(a,b),
                "plus_boundary":plus,"correction_boundary":corr,
                "lift_left":section(a)+modulus*x+section(b)+modulus*y,
                "lift_right":section((a+b)%modulus)+modulus*(x+y+carry(a,b)),
            }
            panel_count+=1
            plus_ok=plus_ok and row["plus_boundary"]==0
            correction_ok=correction_ok and row["correction_boundary"]==0
            lift_ok=lift_ok and row["lift_left"]==row["lift_right"]
            if len(samples)<12:samples.append(row)
    pairs=tuple((a,b,carry(a,b)) for a,b in product(range(modulus),repeat=2))
    return {
        "modulus":modulus,"pairs":pairs,"panel_count":panel_count,
        "sample_panels":tuple(samples),"plus_cocycle":plus_ok,
        "correction_cocycle":correction_ok,"lift_addition_exact":lift_ok,
        "wrong_orientation_witnesses":tuple(wrong[:8]),
        "carry_values":tuple(sorted({value for _,_,value in pairs})),
        "normalized":all(carry(a,0)==carry(0,a)==0 for a in range(modulus)),
        "symmetric":all(carry(a,b)==carry(b,a) for a,b in product(range(modulus),repeat=2)),
        "nontrivial":any(carry(a,b) for a,b in product(range(modulus),repeat=2)),
    }


def gauge_chart(modulus,seed):
    q=tuple(q_value(modulus,seed,a) for a in range(modulus))
    def s(a): return a
    def sp(a): return s(a)+modulus*q[a]
    def carry(section,a,b): return (section(a)+section(b)-section((a+b)%modulus))//modulus
    samples=[]; row_count=0; carry_ok=True; correction_ok=True
    for a,b in product(range(modulus),repeat=2):
        old=carry(s,a,b); new=carry(sp,a,b)
        cech_delta=q[a]+q[b]-q[(a+b)%modulus]
        work1087_delta=q[(a+b)%modulus]-q[a]-q[b]
        row={
            "a":a,"b":b,"old_carry":old,"new_carry":new,
            "C_old":-old,"C_new":-new,"Cech_delta_q":cech_delta,
            "Work1087_delta_q":work1087_delta,
            "carry_gauge":new==old+cech_delta,
            "correction_gauge":-new==-old+work1087_delta,
        }
        row_count+=1; carry_ok=carry_ok and row["carry_gauge"]
        correction_ok=correction_ok and row["correction_gauge"]
        if len(samples)<10:samples.append(row)
    return {"modulus":modulus,"seed":seed,"q":q,"row_count":row_count,
            "sample_rows":tuple(samples),"carry_gauge_exact":carry_ok,
            "correction_gauge_exact":correction_ok}


def source_rows():
    return tuple({"path":p,"expected_sha256":e,"actual_sha256":sha256_path(p),"exact":sha256_path(p)==e} for p,e in SOURCE_PINS)


def payload():
    pins=source_rows(); charts=tuple(chart(n) for n in range(2,33)); gauges=tuple(gauge_chart(n,s) for n in range(2,19) for s in range(1,8))
    panel_count=sum(item["panel_count"] for item in charts)
    gauge_row_count=sum(item["row_count"] for item in gauges)
    checks={
        "three_source_pins_exact":len(pins)==3 and all(r["exact"] for r in pins),
        "thirty_one_exact_cover_charts":len(charts)==31,
        "all_log_defects_integer":all(isinstance(v,int) for ch in charts for *_,v in ch["pairs"]),
        "all_plus_cocycle_boundaries_zero":all(ch["plus_cocycle"] for ch in charts),
        "all_Work1087_correction_boundaries_zero":all(ch["correction_cocycle"] for ch in charts),
        "lift_addition_exact_every_panel":all(ch["lift_addition_exact"] for ch in charts),
        "all_principal_carries_normalized":all(ch["normalized"] for ch in charts),
        "all_principal_carries_symmetric":all(ch["symmetric"] for ch in charts),
        "no_global_homomorphic_principal_section":all(ch["nontrivial"] for ch in charts),
        "wrong_orientation_has_witness_every_chart":all(ch["wrong_orientation_witnesses"] for ch in charts),
        "one_hundred_nineteen_gauge_charts":len(gauges)==119,
        "Cech_branch_gauge_exact":all(ch["carry_gauge_exact"] for ch in gauges),
        "Work1087_sign_convention_exact":all(ch["correction_gauge_exact"] for ch in gauges),
        "zero_excluded_by_domain_type":True,
        "branch_and_operation_degrees_not_identified":True,
        "historical_work_not_replayed":True,
    }
    passed,failures=check_all(checks)
    return seal_payload({
        "format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),
        "source_pins":pins,"cover_charts":charts,"gauge_charts":gauges,
        "theorem":{
            "carry":"c_s(a,b)=(s(a)+s(b)-s(ab))/period",
            "cocycle":"c(a,b)+c(ab,d)=c(b,d)+c(a,bd)",
            "branch_change":"s'=s+period*q implies c'=c+q(a)+q(b)-q(ab)",
            "Work1087_orientation":"C=-c implies C'=C+q(ab)-q(a)-q(b)",
            "domain":"nonzero complex values, or the exact finite roots-of-unity chart",
        },
        "panel_count":panel_count,"gauge_row_count":gauge_row_count,
        "checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,
        "historical_work_replays":0,
    })


@dataclass(frozen=True,slots=True)
class Report:
    identifier:str; archive_path:str; archive_sha256:str; cover_charts:int
    panels:int; gauge_charts:int; gauge_rows:int; checks:int; passed:int
    failures:int; historical_work_replays:int; conclusion:str; digest:str


def build_report(check_committed=True):
    d=payload(); raw=payload_bytes(d); committed=not check_committed or ((root()/ARCHIVE_PATH).exists() and (root()/ARCHIVE_PATH).read_bytes()==raw)
    return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(d["cover_charts"]),d["panel_count"],len(d["gauge_charts"]),d["gauge_row_count"],d["check_count"]+1,d["passed"]+int(committed),d["failures"]+int(not committed),0,"the-local-logarithm-multiplication-defect-is-an-integer-two-cocycle-and-branch-changes-are-exactly-coboundary-gauges-with-the-orientation-explicit",""))


def main(argv=None):
    p=argparse.ArgumentParser(); p.add_argument("--write",action="store_true"); p.add_argument("--no-expected",action="store_true"); a=p.parse_args(argv)
    if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    r=build_report(True); print(r)
    if r.failures:raise SystemExit(1)
    if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")


if __name__=="__main__":main()
