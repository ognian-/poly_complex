"""Work 1573: S2-equivariant endpoint descent and collision residuals."""
from __future__ import annotations
import argparse,itertools
from dataclasses import dataclass
from fractions import Fraction as F
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1573-kahler-harmonic-Weyl-collision/v1"
ARCHIVE_PATH="evidence/Kahler-harmonic-Weyl-collision-v1.json"
EXPECTED_ARCHIVE_SHA256="211ce605ba1920afcc87a0228ec8e5a3defa50e1f08d9eaed636b43fe4b1e64f"
EXPECTED_REPORT_DIGEST="04155abf40759fbac37b2bc6f47e9268ef1574ee24ce19a7c51d1581d5090d4b"
PINS=(("evidence/Kahler-split-rank-two-harmonic-path-v1.json","67b9d4d1591219bd28164fb77033bd37e91cd932a60db8fbe8db320082a652fe"),("work-1572.md","9bf9adc0aa492ffaf4201518220513a484ebfa8eaacb27104074c6aeea743b1f"),("kahler-split-harmonic-path.md","f7a13fc2dea63ea81b46db1d620077b1eee9198cd45a222e59a3b5b0e82f9d88"))

def scalar_endpoint(p):
 s,c=p;return (c-s/F(2),c+s/F(2))
def swap(p):return (p[1],p[0])
def orbit_key(p):return tuple(sorted(p))
def endpoint_pair(p):return tuple(scalar_endpoint(x) for x in p)
def support_key(p):return tuple(sorted(x[0] for x in p))

def payload():
 scalar=tuple((F(s),F(c)) for s in (-1,0,1) for c in (-1,0,1));pairs=tuple(itertools.product(scalar,repeat=2))
 porbits={orbit_key(p) for p in pairs};eorbits={orbit_key(endpoint_pair(p)) for p in pairs}
 map_orbits={orbit_key(p):orbit_key(endpoint_pair(p)) for p in pairs}
 fibres={k:set() for k in {support_key(p) for p in pairs}}
 for p in pairs:fibres[support_key(p)].add(orbit_key(p))
 fixed=tuple(p for p in pairs if swap(p)==p);collisions=tuple(p for p in pairs if p[0][0]==p[1][0])
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-split-harmonic-path.md").read_text()
 checks={"three_pins_exact":all(p["exact"] for p in pins),"eighty_one_framed_pairs":len(pairs)==81,"equivariance_exact":all(endpoint_pair(swap(p))==swap(endpoint_pair(p)) for p in pairs),"forty_five_parameter_orbits":len(porbits)==45,"forty_five_endpoint_orbits":len(eorbits)==45,"orbit_map_bijective":len(map_orbits)==len(set(map_orbits.values()))==45,"nine_fixed_points":len(fixed)==9,"twenty_seven_support_collisions":len(collisions)==27,"support_forgetting_ambiguous":sum(max(0,len(v)-1) for v in fibres.values())>0,"action_groupoid_not_coarse_only":"equivalence of action groupoids" in text,"relative_coordinates_three":"center multiset" in text and "isotropy" in text}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"theorem":{"group":"S2","map":"simultaneous permutation of harmonic-line parameters and endpoints","descent":"equivalence of action groupoids and bijection on orbit sets","collision":"fixed-point stabilizers preserved"},"finite_panel":{"scalar_parameters":len(scalar),"framed_pairs":len(pairs),"parameter_orbits":len(porbits),"endpoint_orbits":len(eorbits),"fixed_points":len(fixed),"support_collisions":len(collisions),"support_only_ambiguity":sum(max(0,len(v)-1) for v in fibres.values())},"relative_fold":("support-multiplicity","center-multiset","S2-isotropy"),"deferred":"changing apartments and interacting support vertices","pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;framed_pairs:int;orbits:int;fixed_points:int;collisions:int;support_ambiguity:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),d["finite_panel"]["framed_pairs"],d["finite_panel"]["parameter_orbits"],d["finite_panel"]["fixed_points"],d["finite_panel"]["support_collisions"],d["finite_panel"]["support_only_ambiguity"],d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"the-rank-two-endpoint-bijection-descends-through-Weyl-symmetry-including-collisions-while-support-only-folding-loses-centers-and-isotropy",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
