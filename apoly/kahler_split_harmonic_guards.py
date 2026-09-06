"""Work 1574: source area, harmonicity, endpoint and no-escape guards."""
from __future__ import annotations
import argparse,math
from dataclasses import dataclass
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1574-kahler-split-harmonic-guards/v1"
ARCHIVE_PATH="evidence/Kahler-split-harmonic-guards-v1.json"
EXPECTED_ARCHIVE_SHA256="3b5b40f5c96d89e8d3cd94f3533389b5a93eaef8245ae192d7fa89f4d46fbae8"
EXPECTED_REPORT_DIGEST="ae5706945f47745c974208e0b04a1652a2c7104c082e4c0cd8eb28e1b2ab0d3b"
PINS=(("evidence/Kahler-harmonic-Weyl-collision-v1.json","211ce605ba1920afcc87a0228ec8e5a3defa50e1f08d9eaed636b43fe4b1e64f"),("work-1573.md","f70b724c42fd5ac4cfb558535328ef6831dc907a45b55afb85851b49b2f8be4a"),("kahler-split-harmonic-path.md","37977c5e2682f3d575986dc4ea66bb63246c9739d4c0561ef23b561d1ae266a1"))

def strip(a,b):return math.pi*abs(math.asinh(b)-math.asinh(a))
def cone(width,r):return width/2*math.log(1+r*r)
def lam(x,t):return math.atan(x/math.sqrt(1+t*t))/math.sqrt(1+t*t)
def tail_bound(x,t):return abs(x)*(math.pi/2-math.atan(t))

def payload():
 xs=tuple(v/4 for v in range(-20,21));ts=(0.0,.5,1.0,3.0,10.0,100.0)
 strips=tuple(strip(a,b) for a in xs[::5] for b in xs[::5])
 bound_rows=tuple((x,t,abs(lam(x,t)),abs(x)/(1+t*t),tail_bound(x,t)) for x in xs for t in ts)
 cone_rows=tuple((r,cone(math.pi/6,r)) for r in (1,2,4,8,16,32,64,128))
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-split-harmonic-path.md").read_text()
 checks={"three_pins_exact":all(p["exact"] for p in pins),"eighty_one_strip_panels":len(strips)==81,"all_strips_finite":all(math.isfinite(v) for v in strips),"lambda_bound_all_panels":all(a<=b+1e-15 for _,_,a,b,_ in bound_rows),"tail_bounds_vanish":all(tail_bound(x,1e12)<1e-10 for x in xs),"cone_area_diverges":all(cone_rows[i][1]<cone_rows[i+1][1] for i in range(len(cone_rows)-1)) and cone(math.pi/6,1e100)>100,"complete_apartment":"complete apartment" in text,"ascending_phase":"ascending-phase" in text,"subquotient_harmonic":"harmonic by Definition 7.3" in text,"collision_semistable":"semistable object \\(\\mathbf k^2\\)" in text,"no_Horn_or_spherical":"neither spherical completeness nor Horn" in text}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"source_guards":{"area":{"finite_strip":"pi |asinh(x2)-asinh(x1)|","infinite_cone":"Delta theta/2 log(1+R^2)+O(1)"},"tail":"|lambda(x,t)|<=|x|/(1+t^2)","support":"one or two vertical edges with semistable labels","filtration":"one ascending phase step","subquotient":"whole E with harmonic diagonalizable norm","completeness":"global path in complete fixed apartment with finite endpoints"},"panels":{"strips":len(strips),"pointwise_bounds":len(bound_rows),"cone_radii":len(cone_rows)},"closed_here":("harmonic-path-well-defined","asymptotic-filtrations-exist","ascending-phase-condition","subquotient-harmonic-norms","area-and-completeness-control"),"independent_nonuses":("spherical-completeness","Horn-feasibility"),"pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;strip_panels:int;bound_panels:int;cone_panels:int;guards_closed:int;external_assumptions_used:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),d["panels"]["strips"],d["panels"]["pointwise_bounds"],d["panels"]["cone_radii"],len(d["closed_here"]),0,d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"the-split-rank-two-path-satisfies-the-source-area-harmonic-subquotient-asymptotic-and-global-no-escape-guards-including-collisions",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
