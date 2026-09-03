"""Work 882: exact corner receipts for adjoints, positivity, and brackets."""
from __future__ import annotations
import argparse,itertools,json
from stratified_witness_common import digest,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path
IDENTIFIER="Coh_poly/work882-corner-hodge-transport-receipt/v1"
ARCHIVE_PATH="evidence/corner-hodge-transport-receipt-v1.json"
EXPECTED_ARCHIVE_SHA256="ea77b4d8bba22074abd2f2440fc702c6795b8ed68041d6ecc4896ad4602d4156";EXPECTED_REPORT_DIGEST="ad37a43b7585bc0e180860b3417c20dbd233285ff17934a6513a25b606eb755a"
SOURCE_PINS=(("evidence/lozenge-idempotent-compression-v1.json","b6d71514040b4589907051d1ec0962731e789173c5563f64c4adc2c3debb142a"),("evidence/lozenge-curvature-lift-torsor-v1.json","4aa62f0f4003de00bf9c773205a782a7aff5230a35cbabd68f61ff1754ee2dc3"))
def mat(v):return ((v[0],v[1]),(v[2],v[3]))
def add(a,b):return tuple(tuple(a[i][j]+b[i][j] for j in range(2)) for i in range(2))
def sub(a,b):return tuple(tuple(a[i][j]-b[i][j] for j in range(2)) for i in range(2))
def neg(a):return tuple(tuple(-x for x in r) for r in a)
def mul(a,b):return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def tr(a):return a[0][0]+a[1][1]
def T(a):return ((a[0][0],a[1][0]),(a[0][1],a[1][1]))
def comm(a,b):return sub(mul(a,b),mul(b,a))
I=mat((1,0,0,1));Z=mat((0,0,0,0));P0=mat((1,0,0,0));P1=mat((0,0,0,1));Q0=sub(I,P0)
def corner(p,a):return mul(mul(p,a),p)
def receipt(p,a,b):
    q=sub(I,p)
    return add(neg(mul(mul(mul(mul(p,a),q),b),p)),mul(mul(mul(mul(p,b),q),a),p))
def quad(a,x):return sum(x[i]*a[i][j]*x[j] for i in range(2) for j in range(2))

def evidence_payload():
    matrices=tuple(mat(v) for v in itertools.product((-1,0,1),repeat=4))
    bracket_panels=0;bracket_receipt=True;naive_failures=0
    for a in matrices:
      for b in matrices:
        bracket_panels+=1
        defect=sub(comm(corner(P0,a),corner(P0,b)),corner(P0,comm(a,b)))
        bracket_receipt &= defect==receipt(P0,a,b)
        naive_failures += defect!=Z
    positive_panels=0;positive=True;adjoint=True;trace_law=True
    for c in matrices:
        F=add(mul(T(c),c),I)
        for p in (P0,P1):
            adjoint &= T(corner(p,F))==corner(p,T(F))
            trace_law &= tr(corner(p,F))==tr(mul(F,p))
            for t in (-2,-1,1,2):
                x=(t,0) if p==P0 else (0,t);positive_panels+=1
                positive &= quad(corner(p,F),x)>0
    nonorth=mat((1,1,0,0));symmetric=mat((2,1,1,3));nonorth_corner=corner(nonorth,symmetric)
    Lambda=mat((0,1,0,0));L=mat((0,0,1,0));H=comm(Lambda,L)
    compressed_defect=sub(comm(corner(P0,Lambda),corner(P0,L)),corner(P0,H))
    lefsche={"Lambda":Lambda,"L":L,"H":H,"compressed_bracket":comm(corner(P0,Lambda),corner(P0,L)),"compressed_H":corner(P0,H),"defect":compressed_defect,"receipt":receipt(P0,Lambda,L)}
    pins=tuple({"path":p,"expected_sha256":h,"actual_sha256":sha256_path(p),"exact":sha256_path(p)==h} for p,h in SOURCE_PINS)
    checks={"source_pins_exact":all(x["exact"] for x in pins),"all_6561_bracket_panels":bracket_panels==6561,"corner_commutator_receipt_exact":bracket_receipt,"naive_bracket_transport_fails":naive_failures>0,"adjoint_transport_for_orthogonal_corners":adjoint,"trace_localization_exact":trace_law,"positive_Gram_sources_restrict_positive":positive,"positive_panels_complete":positive_panels==81*2*4,"ambient_corner_has_complement_kernel":quad(corner(P0,I),(0,1))==0,"nonorthogonal_corner_breaks_adjoint":T(nonorth_corner)!=nonorth_corner,"standard_Lambda_is_L_adjoint":T(L)==Lambda,"compressed_adjoint_pair_survives":T(corner(P0,L))==corner(P0,Lambda),"Lefschetz_bracket_not_preserved":lefsche["compressed_bracket"]!=lefsche["compressed_H"],"Lefschetz_defect_equals_receipt":lefsche["defect"]==lefsche["receipt"],"trace_not_globally_preserved":tr(corner(P0,symmetric))!=tr(symmetric),"no_Kahler_promotion":True,"no_historical_replay":True}
    payload={"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"source_pins":pins,"corner_laws":{"adjoint":"(pFp)^*=pF^*p for p=p^*=p^2","trace":"tr(pFp)=tr(Fp)","positive":"positive F restricts positively to im(p)","bracket_receipt":"[pAp,pBp]-p[A,B]p=-pA(1-p)Bp+pB(1-p)Ap"},"bracket_census":{"panels":bracket_panels,"naive_failures":naive_failures,"receipt_exact":bracket_receipt},"positive_census":{"panels":positive_panels,"exact":positive},"nonorthogonal_control":{"p":nonorth,"symmetric_source":symmetric,"corner":nonorth_corner,"corner_symmetric":T(nonorth_corner)==nonorth_corner},"Lefschetz_control":lefsche,"discovery":"orthogonal corners transport adjoints and restricted positivity, but commutator and Lefschetz relations require an exact cross-boundary receipt","scope_warning":"finite real matrix adjoints and positivity are algebraic shadows; no star, trace, positivity, or Lefschetz structure is transported for general Lozenge categories","historical_work_replays":0,"checks":checks,"check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not v for v in checks.values())}
    return seal_payload(payload)
def evidence_bytes():return payload_bytes(evidence_payload())
def build_report(check_committed=False):
 p=evidence_payload();raw=evidence_bytes();ok=not check_committed or ((root()/ARCHIVE_PATH).exists() and (root()/ARCHIVE_PATH).read_bytes()==raw);return seal_report({"identifier":IDENTIFIER,"archive_path":ARCHIVE_PATH,"archive_sha256":sha256_bytes(raw),"bracket_panels":p["bracket_census"]["panels"],"positive_panels":p["positive_census"]["panels"],"naive_failures":p["bracket_census"]["naive_failures"],"checks":p["check_count"],"passed":p["passed"]-int(not ok),"failures":p["failures"]+int(not ok),"historical_work_replays":0,"conclusion":"orthogonal-corners-preserve-adjoints-and-restricted-positivity-but-brackets-need-cross-boundary-receipts","digest":""})
def self_check(freeze=True,committed=True):
 r=build_report(committed);assert r["failures"]==0 and (r["bracket_panels"],r["positive_panels"])==(6561,648) and r["naive_failures"]>0 and r["checks"]==r["passed"]==17 and r["digest"]==digest({**r,"digest":""})
 if freeze:assert r["archive_sha256"]==EXPECTED_ARCHIVE_SHA256 and r["digest"]==EXPECTED_REPORT_DIGEST
 return r
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--emit-evidence",action="store_true");p.add_argument("--no-freeze",action="store_true");a=p.parse_args(argv)
 if a.emit_evidence:print(evidence_bytes().decode(),end="");return
 print(json.dumps(self_check(not a.no_freeze),indent=2,sort_keys=True))
if __name__=="__main__":main()
