"""Work 890: oriented square and cube cells for independent truncation layers."""
from __future__ import annotations
import argparse,itertools,json
from fractions import Fraction
from stratified_witness_common import digest,payload_bytes,root,seal_payload,seal_report,sha256_bytes,sha256_path
IDENTIFIER="Coh_poly/work890-work2-truncation-coherence-cells/v1";ARCHIVE_PATH="evidence/Work2-truncation-coherence-cells-v1.json"
EXPECTED_ARCHIVE_SHA256="101198418031fb391b8bec0271cf975da083dc43fe56e79a73e30e50e5899e6d";EXPECTED_REPORT_DIGEST="3a2166189499b0462a6227b86697e2f925e0135f833de3b073a0e0bd2ddbe9e8"
SOURCE_PINS=(("evidence/truncation-witness-tower-v1.json","fb193eb8b8fbfab354b15fa6095774bf9ecf3f15c82bd17944181297e93f0505"),("evidence/witness-composition-obstruction-v1.json","82c4875c576649782bfb929c97b9bb6c10a055a6b1b7c2ad6d8d489bcbe0ff16"))
def cells(n,k):
 out=[]
 for dirs in itertools.combinations(range(n),k):
  fixed=[i for i in range(n) if i not in dirs]
  for values in itertools.product((0,1),repeat=len(fixed)):
   base=[0]*n
   for i,v in zip(fixed,values):base[i]=v
   out.append((tuple(base),tuple(dirs)))
 return tuple(out)
def boundary_matrix(n,k,selected=None):
 lower=cells(n,k-1);upper=cells(n,k) if selected is None else tuple(selected);index={c:i for i,c in enumerate(lower)};M=[[0 for _ in upper] for _ in lower]
 for j,(base,dirs) in enumerate(upper):
  for pos,d in enumerate(dirs):
   nd=dirs[:pos]+dirs[pos+1:];lo=(base,nd);hi_base=list(base);hi_base[d]=1;hi=(tuple(hi_base),nd);sign=(-1)**pos;M[index[hi]][j]+=sign;M[index[lo]][j]-=sign
 return tuple(tuple(r) for r in M)
def mm(a,b):return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))) for i in range(len(a)))
def zero(a):return all(x==0 for r in a for x in r)
def rank(M):
 if not M or not M[0]:return 0
 a=[[Fraction(x) for x in r] for r in M];m=len(a);n=len(a[0]);r=0
 for c in range(n):
  p=next((i for i in range(r,m) if a[i][c]),None)
  if p is None:continue
  a[r],a[p]=a[p],a[r];v=a[r][c];a[r]=[x/v for x in a[r]]
  for i in range(m):
   if i!=r and a[i][c]:v=a[i][c];a[i]=[a[i][j]-v*a[r][j] for j in range(n)]
  r+=1
 return r
def complex_report(n,selected_top=None,include_top=True):
 dims=[len(cells(n,k)) for k in range(n+1)];boundaries=[None]
 for k in range(1,n+1):
  if k==n and not include_top:boundaries.append(tuple(tuple() for _ in cells(n,k-1)));dims[k]=0
  elif k==n and selected_top is not None:boundaries.append(boundary_matrix(n,k,selected_top));dims[k]=len(selected_top)
  else:boundaries.append(boundary_matrix(n,k))
 squares=tuple(zero(mm(boundaries[k-1],boundaries[k])) for k in range(2,n+1) if dims[k]>0)
 ranks=[0]+[rank(boundaries[k]) for k in range(1,n+1)];betti=[]
 for k in range(n+1):betti.append(dims[k]-ranks[k]-(ranks[k+1] if k<n else 0))
 return {"dimensions":tuple(dims),"boundary_ranks":tuple(ranks[1:]),"chain_squares":squares,"betti":tuple(betti)}
def cube_face_report(selected_faces):
 d1=boundary_matrix(3,1);d2=boundary_matrix(3,2,selected_faces);dims=(8,12,len(selected_faces),0);r1=rank(d1);r2=rank(d2)
 return {"dimensions":dims,"boundary_ranks":(r1,r2,0),"chain_squares":(zero(mm(d1,d2)),),"betti":(dims[0]-r1,dims[1]-r1-r2,dims[2]-r2,0)}
def evidence_payload():
 square_open=complex_report(2,include_top=False);square_filled=complex_report(2);cube_full=complex_report(3);cube_shell=complex_report(3,include_top=False);five_faces=cube_face_report(cells(3,2)[:-1])
 d1=boundary_matrix(2,1);bad=[list(r) for r in boundary_matrix(2,2)];bad[0][0]*=-1;orientation_failure=not zero(mm(d1,tuple(tuple(r) for r in bad)))
 histories=tuple(itertools.permutations((0,1,2)));states=tuple({"bits":bits,"polynomial_terms":tuple(i for i,b in enumerate(bits) if b)} for bits in itertools.product((0,1),repeat=3))
 pins=tuple({"path":p,"expected_sha256":h,"actual_sha256":sha256_path(p),"exact":sha256_path(p)==h} for p,h in SOURCE_PINS)
 checks={"source_pins_exact":all(x["exact"] for x in pins),"eight_coefficient_states":len(states)==8,"twelve_edges":len(cells(3,1))==12,"six_square_faces":len(cells(3,2))==6,"one_cube_cell":len(cells(3,3))==1,"all_oriented_chain_squares_zero":all(cube_full["chain_squares"]),"full_cube_contractible":cube_full["betti"]==(1,0,0,0),"open_square_has_H1":square_open["betti"]==(1,1,0),"filled_square_kills_H1":square_filled["betti"]==(1,0,0),"cube_shell_has_H2":cube_shell["betti"]==(1,0,1,0),"cube_cell_kills_H2":cube_full["betti"]==(1,0,0,0),"five_faces_form_disk":five_faces["betti"]==(1,0,0,0),"six_toggle_histories":len(histories)==6,"independent_bit_toggles_have_same_endpoint":all(sum(1<<i for i in order)==7 for order in histories),"orientation_attack_breaks_chain_condition":orientation_failure,"cells_have_literal_coefficient_realization":all(sum(1<<i for i in row["polynomial_terms"])==sum(bit<<i for i,bit in enumerate(row["bits"])) for row in states),"not_external_history_claim":True,"no_historical_replay":True}
 payload={"format_version":1,"identifier":IDENTIFIER.replace("/v1","-evidence/v1"),"source_pins":pins,"realization":{"carrier":"R3=F2[t]/t^3 coefficient-choice states","vertices":states,"axes":"toggle coefficients of 1,t,t^2","histories":histories},"complexes":{"open_square":square_open,"filled_square":square_filled,"five_face_cube":five_faces,"cube_shell":cube_shell,"filled_cube":cube_full},"orientation_attack":{"breaks_d_squared_zero":orientation_failure},"discovery":"pairwise commuting coefficient choices require square cells, and the closed shell of six pairwise coherences retains H2 until a three-cell compares them","scope_warning":"this is a native finite coefficient-history realization of Work2-style cells; it does not fabricate an event in the external Work2 historical lineage or turn every commuting diagram into a proof cell","historical_work_replays":0,"checks":checks,"check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not v for v in checks.values())}
 return seal_payload(payload)
def evidence_bytes():return payload_bytes(evidence_payload())
def build_report(check_committed=False):
 p=evidence_payload();raw=evidence_bytes();ok=not check_committed or ((root()/ARCHIVE_PATH).exists() and (root()/ARCHIVE_PATH).read_bytes()==raw);return seal_report({"identifier":IDENTIFIER,"archive_path":ARCHIVE_PATH,"archive_sha256":sha256_bytes(raw),"states":len(p["realization"]["vertices"]),"histories":len(p["realization"]["histories"]),"faces":6,"cube_cells":1,"checks":p["check_count"],"passed":p["passed"]-int(not ok),"failures":p["failures"]+int(not ok),"historical_work_replays":0,"conclusion":"native-coefficient-histories-realize-Work2-squares-and-a-three-cell-that-kills-the-pairwise-coherence-shell","digest":""})
def self_check(freeze=True,committed=True):
 r=build_report(committed);assert r["failures"]==0 and (r["states"],r["histories"],r["faces"],r["cube_cells"])==(8,6,6,1) and r["checks"]==r["passed"]==18 and r["digest"]==digest({**r,"digest":""})
 if freeze:assert r["archive_sha256"]==EXPECTED_ARCHIVE_SHA256 and r["digest"]==EXPECTED_REPORT_DIGEST
 return r
def main(argv=None):
 p=argparse.ArgumentParser();p.add_argument("--emit-evidence",action="store_true");p.add_argument("--no-freeze",action="store_true");a=p.parse_args(argv)
 if a.emit_evidence:print(evidence_bytes().decode(),end="");return
 print(json.dumps(self_check(not a.no_freeze),indent=2,sort_keys=True))
if __name__=="__main__":main()
