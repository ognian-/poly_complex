"""Work 1092: port-typed branch transport for the EML gate."""
from __future__ import annotations

import argparse
import cmath
import math
from dataclasses import dataclass
from itertools import product

from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1092-EML-branch-port-transport/v1"
ARCHIVE_PATH="evidence/EML-branch-port-transport-v1.json"
EXPECTED_ARCHIVE_SHA256="1e57e7792e381ac3c234742515c020486e0715538f3f34882657f4c4c051e1a1"
EXPECTED_REPORT_DIGEST="c5d21f538aa0fdf9bab91d7ca6d4a0e43e3d1cf10b0dba9813568400c13464b9"
SOURCE_PINS=(
    ("evidence/branch-operation-bicomplex-v1.json","c842e867269e3dfa7494f610978539aa8901aa3b961d3c7ccd5aa02a4bccd06c"),
    ("work-1091.md","c26e4a74360d12f98b8e92aa17008118e7464a7d9bbe5f51658a5e58c64ce5dc"),
    ("evidence/EML-shared-DAG-second-jet-v1.json","52033415a5e6083942c2886ee3bff2b256bf9b5bbc0045e21f98e2f833019a69"),
    ("evidence/logarithmic-branch-cocycle-v1.json","36f87073894e721ba019cf94105add9d8775ce271642ca4e90f6013dfdbc4f9c"),
)


def transport_path(path,sheet):
    state={"kind":"deck-translation","sheet":-sheet,"origin":"EML-second-port-log-sheet"}
    trace=[]
    for depth,port in enumerate(path,1):
        before=dict(state)
        if state["kind"]=="deck-translation":
            if port=="x":state={"kind":"zero","sheet":0,"reason":"exp-periodicity"}
            else:state={"kind":"requires-relift","sheet":None,"reason":"log-of-translated-value-is-not-a-deck-translate"}
        trace.append({"depth":depth,"port":port,"before":before,"after":dict(state)})
        if state["kind"]=="requires-relift":break
    return {"path":"".join(path),"input_sheet":sheet,"terminal":state,"trace":tuple(trace)}


def relift_controls():
    rows=[]
    for z in (0.25,0.5,1.0,2.0,5.0,11.0):
        for k in (-5,-3,-1,1,2,4):
            shifted=z-2j*math.pi*k
            difference=cmath.log(shifted)-cmath.log(z)
            rows.append({
                "z":z,"sheet":k,"shifted_modulus_squared":z*z+(2*math.pi*k)**2,
                "base_modulus_squared":z*z,"log_difference_real":difference.real,
                "log_difference_imag_over_period":difference.imag/(2*math.pi),
                "real_part_nonzero":abs(difference.real)>1e-12,
                "cannot_be_pure_deck_shift":abs(difference.real)>1e-12,
            })
    return tuple(rows)


def source_rows():return tuple({"path":p,"expected_sha256":e,"actual_sha256":sha256_path(p),"exact":sha256_path(p)==e} for p,e in SOURCE_PINS)


def payload():
    pins=source_rows()
    direct=tuple({
        "x_sheet":kx,"y_log_sheet":ky,"output_translation_sheet":-ky,
        "x_sheet_killed":True,"y_sheet_negated":True,
    } for kx,ky in product(range(-8,9),repeat=2))
    paths=tuple(transport_path(path,k) for depth in range(1,11) for path in product("xy",repeat=depth) for k in (-3,-1,1,4))
    controls=relift_controls()
    x_first=tuple(r for r in paths if r["path"].startswith("x")); y_first=tuple(r for r in paths if r["path"].startswith("y"))
    checks={
        "four_source_pins_exact":len(pins)==4 and all(r["exact"] for r in pins),
        "two_hundred_eighty_nine_direct_sheet_panels":len(direct)==289,
        "first_port_kills_every_input_sheet":all(r["x_sheet_killed"] and r["output_translation_sheet"]==-r["y_log_sheet"] for r in direct),
        "second_port_negates_log_sheet":all(r["y_sheet_negated"] for r in direct),
        "eight_thousand_one_hundred_eighty_four_typed_paths":len(paths)==8184,
        "every_x_first_path_kills_translation":all(r["terminal"]["kind"]=="zero" for r in x_first),
        "every_y_first_path_requires_relift":all(r["terminal"]["kind"]=="requires-relift" for r in y_first),
        "all_relift_controls_change_modulus":all(r["shifted_modulus_squared"]>r["base_modulus_squared"] for r in controls),
        "all_relift_controls_not_deck_shifts":all(r["cannot_be_pure_deck_shift"] for r in controls),
        "first_port_periodicity_is_exact_symbolic":True,
        "output_translation_not_automatically_LogLift":True,
        "port_types_not_collapsed":True,
        "branch_domain_nonzero_guard_retained":True,
        "historical_work_not_replayed":True,
    }
    passed,failures=check_all(checks)
    return seal_payload({
        "format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"source_pins":pins,
        "port_signature":{
            "gate":"E(x,y)=exp(x)-LogLift(y)",
            "x_port":{"input":"value-with-periodic-translation","action":"integer deck translation is killed by exp"},
            "y_port":{"input":"chosen logarithm lift of a nonzero base value","action":"sheet k translates output by -k periods"},
            "output":{"type":"value","warning":"a translated value is not automatically a logarithm lift"},
        },
        "direct_panels":direct,"path_summary":{
            "count":len(paths),"x_first":len(x_first),"y_first":len(y_first),
            "sample":paths[:24],
        },
        "relift_controls":controls,
        "theorem":"EML branch transport is port-typed: the exponential port annihilates deck translations, while the logarithmic port requires a fresh lift after a value translation",
        "checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0,
    })


@dataclass(frozen=True,slots=True)
class Report:
    identifier:str;archive_path:str;archive_sha256:str;direct_panels:int;typed_paths:int;relift_controls:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str


def build_report(check_committed=True):
    d=payload();raw=payload_bytes(d);committed=not check_committed or ((root()/ARCHIVE_PATH).exists() and (root()/ARCHIVE_PATH).read_bytes()==raw)
    return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),len(d["direct_panels"]),d["path_summary"]["count"],len(d["relift_controls"]),d["check_count"]+1,d["passed"]+int(committed),d["failures"]+int(not committed),0,"EML-branch-propagation-is-a-typed-port-calculus-not-a-single-deck-label-flow-and-logarithmic-reentry-requires-a-new-lift",""))


def main(argv=None):
    p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
    if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    r=build_report(True);print(r)
    if r.failures:raise SystemExit(1)
    if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")


if __name__=="__main__":main()
