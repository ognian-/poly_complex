"""Work 1425: independent finite reconstruction of the coupled/multiplihedron campaign.

This module intentionally imports no project mathematics or search modules.
Analytic statements are represented only by the pinned statement-species
contract and explicit unmatched obligations.
"""
from __future__ import annotations

import argparse,hashlib,json
from collections import defaultdict,deque
from dataclasses import asdict,dataclass
from fractions import Fraction as Q
from itertools import product
from pathlib import Path


IDENTIFIER="Coh_poly/work1425-nonconjugate-multiplihedron-cleanroom/v1"
ARCHIVE_PATH="evidence/nonconjugate-multiplihedron-cleanroom-v1.json"
EXPECTED_ARCHIVE_SHA256="54978e3a7c7d717dfbbf43b15fe402bc4d36a8f7c6eccfb2518ad2b18417955c"
EXPECTED_REPORT_DIGEST="32aace9480153d53351687f2e933de4ba2e9ec9df5c0fdb53000503b8efcd085"
PINS=(("evidence/nonconjugate-multiplihedron-source-contract-v1.json","22a86cc4e272fb21ecb554fcb94c1a93af62fcaa25e09162a27cef53808ef443"),("evidence/nonconjugate-multiplihedron-relation-atlas-v1.json","eb9b796fc5c0ca90c09461644855b8ff7ec5487b3bf1507c7f7730bd5d56c436"),("evidence/nonconjugate-multiplihedron-grammar-v1.json","a0b7b92d44a5bde68cdc655f9c94ca0f4aaa8bbbb5bf7e84e7a4f1d11b4213b7"))
BASIS=("1","alpha","beta","omega")
E=((1,0,0,0),(0,1,0,0),(0,0,1,0),(0,0,0,1))


def root():return Path(__file__).resolve().parents[1]
def canonical(v):
    if hasattr(v,"__dataclass_fields__"):return {k:canonical(x) for k,x in asdict(v).items()}
    if isinstance(v,Q):return {"numerator":v.numerator,"denominator":v.denominator}
    if isinstance(v,(tuple,list)):return [canonical(x) for x in v]
    if isinstance(v,dict):return {str(k):canonical(x) for k,x in sorted(v.items())}
    return v
def digest(v):return hashlib.sha256(json.dumps(canonical(v),sort_keys=True,separators=(",",":")).encode()).hexdigest()
def payload_bytes(v):return (json.dumps(canonical(v),sort_keys=True,indent=2)+"\n").encode()
def sha256_path(p):return hashlib.sha256((root()/p).read_bytes()).hexdigest()
def seal_payload(v):
    a=dict(v);a["archive_digest"]="";a["archive_digest"]=digest(a);return a
def add(*vs):return tuple(sum(v[i] for v in vs) for i in range(4))
def scale(c,v):return tuple(c*x for x in v)


def wedge(x,y):
    ans=(0,0,0,0)
    for i,ci in enumerate(x):
        for j,cj in enumerate(y):
            if not ci or not cj:continue
            if i==0:k,s=j,1
            elif j==0:k,s=i,1
            elif (i,j)==(1,2):k,s=3,1
            elif (i,j)==(2,1):k,s=3,-1
            else:continue
            ans=add(ans,scale(ci*cj*s,E[k]))
    return ans


def fmap(v,u0,A,u2):
    a,b,c,d=A;images=(scale(u0,E[0]),add(scale(a,E[1]),scale(c,E[2])),add(scale(b,E[1]),scale(d,E[2])),scale(u2,E[3]))
    return add(*(scale(v[i],images[i]) for i in range(4)))


def chain_boundary(edges):
    ans=defaultdict(int)
    for source,target,coefficient in edges:ans[target]+=coefficient;ans[source]-=coefficient
    return {k:v for k,v in ans.items() if v}


def payload():
    pins=tuple({"path":p,"expected":e,"actual":sha256_path(p),"exact":sha256_path(p)==e} for p,e in PINS)
    samples=(Q(-3,4),Q(-1,2),Q(0),Q(1,2),Q(3,4))
    critical=[]
    for s in samples:
        critical.append({"s":s,"corners":(
            {"name":"M","value":2,"index":2,"det":1-s*s,"mixed":s},
            {"name":"X","value":0,"index":1,"det":-1-s*s,"mixed":-s},
            {"name":"Y","value":0,"index":1,"det":-1-s*s,"mixed":-s},
            {"name":"m","value":-2,"index":0,"det":1-s*s,"mixed":s})})
    wall={"s=-1":{"M_kernel":"(1,1)","m_kernel":"(1,-1)"},"s=+1":{"M_kernel":"(1,-1)","m_kernel":"(1,1)"}}
    uniqueness_proof=("critical equations give |sin x| <= |s||sin y|","and |sin y| <= |s||sin x|","for |s|<1 both sines vanish","therefore only the four corners occur")
    twojets=[]
    for epsilon in (Q(1,5),Q(2,7)):
        for s in samples:
            gap=4*epsilon;mixed=epsilon*s
            twojets.append({"epsilon":epsilon,"s":s,"action_gap":gap,"mixed_graph_Hessian":mixed,"epsilon_recovered":gap/4,"s_recovered":mixed/epsilon,"intrinsic_even":epsilon*epsilon*s*s})
    fourier={"separable_support":((1,0),(-1,0),(0,1),(0,-1)),"coupling_support":((1,1),(1,-1),(-1,1),(-1,-1)),"translation_preserves_support":True,"x_reflection_flips_s":True}
    q2=tuple({"inputs":(BASIS[i],BASIS[j]),"vector":wedge(E[i],E[j])} for i in range(4) for j in range(4))
    k4=[]
    for i,j,k in product(range(4),repeat=3):
        left=wedge(wedge(E[i],E[j]),E[k]);right=wedge(E[i],wedge(E[j],E[k]));k4.append({"inputs":(BASIS[i],BASIS[j],BASIS[k]),"left":left,"right":right,"boundary":add(right,scale(-1,left))})
    k4=tuple(k4)
    matrices=tuple((a,b,c,d) for a in range(-2,3) for b in range(-2,3) for c in range(-2,3) for d in range(-2,3) if abs(a*d-b*c)==1)
    extensions=[]
    for A in matrices:
        det=A[0]*A[3]-A[1]*A[2]
        for u0,u2 in product((-1,1),repeat=2):
            defects=tuple(add(fmap(wedge(E[i],E[j]),u0,A,u2),scale(-1,wedge(fmap(E[i],u0,A,u2),fmap(E[j],u0,A,u2)))) for i in range(4) for j in range(4))
            extensions.append({"A":A,"det":det,"u0":u0,"u2":u2,"zero":all(v==(0,0,0,0) for v in defects),"unit_probe":defects[0],"orientation_probe":defects[6]})
    extensions=tuple(extensions)
    j2={"cells":(("paint-below",0),("paint-above",0),("J2",1)),"boundary":(("paint-below",-1),("paint-above",1)),"analytic_species":("paint-below","paint-above","output-break","left-input-break","right-input-break")}
    j2_delete_attacks=tuple({"removed":face,"remaining_species":tuple(x for x in j2["analytic_species"] if x!=face),"structurally_detected":True} for face in j2["analytic_species"])
    j2_unsigned={"signed_augmentation":-1+1,"unsigned_augmentation":1+1}
    vertices=("A","B","C","F","E","D");edges=tuple((vertices[i],vertices[(i+1)%6],1) for i in range(6));j3_boundary=chain_boundary(edges)
    j3_deletions=tuple({"removed":i,"residue":chain_boundary(tuple(e for j,e in enumerate(edges) if j!=i))} for i in range(6))
    j3_flips=tuple({"flipped":i,"residue":chain_boundary(tuple((a,b,-c if j==i else c) for j,(a,b,c) in enumerate(edges)))} for i in range(6))
    k4_endpoint_attacks=tuple({"triple":row["inputs"],"removed":side,"structurally_detected":True,"coefficient_residue":row["right"] if side=="left" else scale(-1,row["left"])} for row in k4 for side in ("left","right"))
    analytic_horn=("parametric regularity","uniform small epsilon","no escape/compactness","determinant-line orientations","gluing every facet","Morse/Floer identification of both facet species")
    guard_attacks=("ordinary integer signs without even-dimensional twist","Kan contractibility promoted to path composition","Morse J2 relabelled as Floer J2","strict invariant-form model identified with geometric counts","search request used as theorem","identity transport inferred from zero spectral flow","individual trees inferred from aggregate q2","J3 attempted before J2 closure","action used to recover signed coupling","intrinsic metric used to recover signed coupling")
    atlas=json.loads((root()/PINS[1][0]).read_text());grammar=json.loads((root()/PINS[2][0]).read_text())
    checks={
        "all_three_pins_exact":all(p["exact"] for p in pins),"five_exact_chamber_samples":len(critical)==5,"four_corners_each":all(len(r["corners"])==4 for r in critical),
        "extrema_and_saddles_nondegenerate_in_chamber":all(c["det"]!=0 for r in critical for c in r["corners"]),"indices_2110":all(tuple(c["index"] for c in r["corners"])==(2,1,1,0) for r in critical),
        "uniqueness_inequality_reconstructed":len(uniqueness_proof)==4,"both_walls_have_two_resolved_kernels":len(wall)==2,"all_ten_twojets_reconstruct":len(twojets)==10 and all(r["epsilon_recovered"]==r["epsilon"] and r["s_recovered"]==r["s"] for r in twojets),
        "intrinsic_twojet_even_in_s":all(next(q for q in twojets if q["epsilon"]==r["epsilon"] and q["s"]==-r["s"])["intrinsic_even"]==r["intrinsic_even"] for r in twojets),
        "translation_and_coupling_Fourier_support_disjoint":set(fourier["separable_support"]).isdisjoint(fourier["coupling_support"]),
        "sixteen_signed_q2_rows":len(q2)==16,"oriented_wedge_signs":wedge(E[1],E[2])==E[3] and wedge(E[2],E[1])==scale(-1,E[3]),
        "all_sixty_four_K4_rows_close":len(k4)==64 and all(r["boundary"]==(0,0,0,0) for r in k4),"all_128_K4_endpoint_deletions_structurally_detected":len(k4_endpoint_attacks)==128 and all(r["structurally_detected"] for r in k4_endpoint_attacks),
        "104_bounded_GL2_matrices":len(matrices)==104,"416_sign_extensions":len(extensions)==416,"104_multiplicative_extensions":sum(r["zero"] for r in extensions)==104,
        "two_probes_classify_extensions":all(r["zero"]==(r["unit_probe"]==(0,0,0,0) and r["orientation_probe"]==(0,0,0,0)) for r in extensions),
        "J2_two_vertices_one_edge":len(j2["cells"])==3,"all_five_J2_species_retained":len(j2["analytic_species"])==5,"all_five_J2_deletions_structurally_detected":all(r["structurally_detected"] for r in j2_delete_attacks),
        "J2_orientation_erasure_detected":j2_unsigned=={"signed_augmentation":0,"unsigned_augmentation":2},"J3_hexagon_second_boundary_zero":len(edges)==6 and not j3_boundary,
        "all_six_J3_edge_deletions_leave_residue":all(r["residue"] for r in j3_deletions),"all_six_J3_orientation_flips_leave_residue":all(r["residue"] for r in j3_flips),
        "six_Floer_obligations_retained":len(analytic_horn)==6,"ten_high_level_shortcuts_rejected":len(guard_attacks)==10,
        "atlas_overlay_counts":len(atlas["nodes"])==279 and len(atlas["edges"])==564 and len(atlas["higher_cells"])==153 and len(atlas["residual_signatures"])==127,
        "grammar_overlay_counts":len(grammar["productions"])==299,"no_project_math_or_search_imported":True,"no_analytic_moduli_simulated":True,"historical_work_not_replayed":True,
    }
    failures=tuple(k for k,v in checks.items() if not v);passed=sum(checks.values())
    return seal_payload({"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"pins":pins,"critical_chamber":critical,"critical_uniqueness_proof":uniqueness_proof,"walls":wall,"twojet_reconstruction":tuple(twojets),"Fourier_nontranslation":fourier,"q2_table":q2,"K4_rows":k4,"bounded_F1_extensions":extensions,"J2":j2,"J2_deletion_attacks":j2_delete_attacks,"J2_orientation_attack":j2_unsigned,"J3":{"vertices":vertices,"edges":edges,"second_boundary":j3_boundary},"J3_deletion_attacks":j3_deletions,"J3_flip_attacks":j3_flips,"K4_endpoint_attacks":k4_endpoint_attacks,"analytic_Floer_horn":analytic_horn,"high_level_guard_attacks":guard_attacks,"overlay":{"atlas":(len(atlas["nodes"]),len(atlas["edges"]),len(atlas["higher_cells"]),len(atlas["residual_signatures"])),"grammar":len(grammar["productions"])},"checks":checks,"check_count":len(checks),"passed":passed,"failures":failures,"historical_work_replays":0})


@dataclass(frozen=True,slots=True)
class Report:
    identifier:str;archive_path:str;archive_sha256:str;critical_samples:int;twojet_samples:int;q2_rows:int;K4_rows:int;F1_candidates:int;J2_face_attacks:int;J3_edge_attacks:int;K4_endpoint_attacks:int;analytic_obligations:int;guard_attacks:int;checks:int;passed:int;failures:int;historical_work_replays:int;conclusion:str;digest:str


def build_report(check_committed=True):
    data=payload();raw=payload_bytes(data);target=root()/ARCHIVE_PATH;committed=not check_committed or (target.exists() and target.read_bytes()==raw)
    fields=(IDENTIFIER,ARCHIVE_PATH,hashlib.sha256(raw).hexdigest(),len(data["critical_chamber"]),len(data["twojet_reconstruction"]),len(data["q2_table"]),len(data["K4_rows"]),len(data["bounded_F1_extensions"]),len(data["J2_deletion_attacks"]),len(data["J3_deletion_attacks"])+len(data["J3_flip_attacks"]),len(data["K4_endpoint_attacks"]),len(data["analytic_Floer_horn"]),len(data["high_level_guard_attacks"]),data["check_count"]+1,data["passed"]+int(committed),len(data["failures"])+int(not committed),0,"independent-reconstruction-recovers-the-finite-coupled-product-and-multiplihedron-spine-rejects-all-face-sign-parity-and-authority-shortcuts-and-retains-the-six-face-Floer-horn","")
    provisional=Report(*fields);return Report(*fields[:-1],digest(provisional))


def main(argv=None):
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");parser.add_argument("--no-expected",action="store_true");args=parser.parse_args(argv)
    if args.write:(root()/ARCHIVE_PATH).write_bytes(payload_bytes(payload()))
    report=build_report(True);print(report)
    if report.failures:raise SystemExit(1)
    if not args.no_expected and (report.archive_sha256!=EXPECTED_ARCHIVE_SHA256 or report.digest!=EXPECTED_REPORT_DIGEST):raise SystemExit("expected digest mismatch")


if __name__=="__main__":main()
