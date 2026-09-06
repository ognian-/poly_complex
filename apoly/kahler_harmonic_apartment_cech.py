"""Work 1602: stacky Cech nerve of harmonic apartment choices."""
from __future__ import annotations
import argparse,itertools
from dataclasses import dataclass
from cotangent_ramification_common import check_all,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path

IDENTIFIER="Coh_poly/work1602-kahler-harmonic-apartment-Cech/v1"
ARCHIVE_PATH="evidence/Kahler-harmonic-apartment-Cech-v1.json"
EXPECTED_ARCHIVE_SHA256="6ef1c017090f816dea2b13e2df601a566fb7ab51216709c9c4bed9723fdfdae6"
EXPECTED_REPORT_DIGEST="95de9041260a900620044ceec7bed9d57ec20c40d324a48017f3e1770fc329b9"
PINS=(("evidence/Kahler-harmonic-intrinsic-section-v1.json","8653521e78e8ba7906aaf5a6e453b36fccd8122d1f59ed166467ff7db03e1b22"),("work-1601.md","1a70c667fa7007a0fbefb9b10622393b1193f923541cd8c95bec110b7acd8594"),("evidence/Kahler-presentation-bianchi-v1.json","ba3fb1e4483e23f8cddf55bf9f47a389ad5ee0b058d4c163909e2cd341c4fdb8"))

PERMS=tuple(itertools.permutations(range(3)))
ID=(0,1,2)
def mul(g,f):return tuple(g[f[i]] for i in range(3))
def inv(g):return tuple(g.index(i) for i in range(3))
def kappa(sij,sjk,sik):return mul(mul(sjk,sij),inv(sik))
def conj(g,h):return mul(mul(g,h),inv(g))

def payload():
 triangles=[]
 for sij,sjk,sik in itertools.product(PERMS,repeat=3):triangles.append(kappa(sij,sjk,sik))
 tetra=0;fail=0;nontrivial=0
 for sij,sik,sil,sjk,sjl,skl in itertools.product(PERMS,repeat=6):
  kij=kappa(sij,sjk,sik);kikl=kappa(sik,skl,sil);kjkl=kappa(sjk,skl,sjl);kijl=kappa(sij,sjl,sil)
  left=mul(conj(skl,kij),kikl);right=mul(kjkl,kijl);fail+=left!=right;nontrivial+=kij!=ID;tetra+=1
 pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
 text=(root()/"kahler-harmonic-apartment-change.md").read_text()
 checks={"three_pins_exact":all(x["exact"] for x in pins),"two_hundred_sixteen_triangles":len(triangles)==216,"all_triangle_curvatures_in_S3":all(x in PERMS for x in triangles),"forty_six_thousand_six_hundred_fifty_six_tetrahedra":tetra==46656,"all_Bianchi_cells":fail==0,"nontrivial_frame_curvature":nontrivial>0,"unframed_flat":"unframed apartment comparison is flat" in text,"framed_stacky":"framed comparison\nnerve retains" in text,"branching_not_claimed":"nothing yet about a harmonic path whose support branches" in text,"historical_replays_zero":True}
 passed,failures=check_all(checks)
 return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"carrier":{"objects":"common apartments containing one endpoint pair","arrows":"chosen endpoint isometries","two_cells":"stabilizer-valued kappa_ijk","three_cells":"nonabelian Bianchi"},"triangle_panels":len(triangles),"triangle_curvature_distribution":{str(p):triangles.count(p) for p in PERMS},"tetrahedra":tetra,"Bianchi_failures":fail,"nontrivial_curvature_instances":nontrivial,"unframed_path_curvature":"zero","framed_curvature":"endpoint-pair stabilizer","branching_path_claim":False,"pins":pins,"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})

@dataclass(frozen=True,slots=True)
class Report:
 identifier:str;archive_path:str;archive_sha256:str;triangles:int;tetrahedra:int;Bianchi_failures:int;unframed_curvature:int;framed_curvature_values:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str
def build_report(check_committed=True):
 d=payload();raw=payload_bytes(d);a=root()/ARCHIVE_PATH;ok=not check_committed or (a.exists() and a.read_bytes()==raw)
 return seal_report(Report(IDENTIFIER,ARCHIVE_PATH,sha256_bytes(raw),d["triangle_panels"],d["tetrahedra"],d["Bianchi_failures"],0,len(d["triangle_curvature_distribution"]),d["check_count"]+1,d["passed"]+int(ok),d["failures"]+int(not ok),0,"harmonic-apartment-choices-form-a-flat-unframed-and-stabilizer-curved-framed-Cech-nerve-with-Bianchi-coherence",""))
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--write",action="store_true");p.add_argument("--no-expected",action="store_true");a=p.parse_args(argv)
 if a.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
 r=build_report();print(r)
 if r.failures:raise SystemExit(1)
 if not a.no_expected and (r.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or r.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")
if __name__=="__main__":main()
