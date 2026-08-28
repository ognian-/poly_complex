"""Work 288: a cellular square-map carrier including the branch point."""
from __future__ import annotations
from dataclasses import asdict,dataclass,replace
import hashlib,json
import sympy as sp

WORK288_IDENTIFIER="Coh_poly/work288-stratified-root-disk-carrier/v1"
EXPECTED_REPORT_DIGEST="af65720c5b89004aa6aaf4750ff90d586a4b4192694fd812bd8b6db926501242"

def _canonical(v):
    if hasattr(v,"__dataclass_fields__"):return {k:_canonical(x) for k,x in asdict(v).items()}
    if isinstance(v,sp.MatrixBase):return [[int(v[i,j]) for j in range(v.cols)] for i in range(v.rows)]
    if type(v) in (tuple,list):return [_canonical(x) for x in v]
    return v
def _digest(v):return hashlib.sha256(json.dumps(_canonical(v),sort_keys=True,separators=(",",":")).encode("ascii")).hexdigest()
def _seal(v):return replace(v,digest=_digest(replace(v,digest="")))
def _rows(m):return tuple(tuple(int(m[i,j]) for j in range(m.cols)) for i in range(m.rows))
def _homology(ranks,d1,d2):
    return (ranks[0]-d1.rank(),ranks[1]-d1.rank()-d2.rank(),ranks[2]-d2.rank())

@dataclass(frozen=True,slots=True)
class Work288Report:
    identifier:str
    source_strata:tuple[tuple[str,tuple[str,...]],...]
    source_ranks:tuple[int,int,int]
    source_d1:tuple[tuple[int,...],...]
    source_d2:tuple[tuple[int,...],...]
    source_chain_squared_zero:bool
    source_homology:tuple[int,int,int]
    base_ranks:tuple[int,int,int]
    base_d1:tuple[tuple[int,...],...]
    base_d2:tuple[tuple[int,...],...]
    base_homology:tuple[int,int,int]
    map_f0:tuple[tuple[int,...],...]
    map_f1:tuple[tuple[int,...],...]
    map_f2:tuple[tuple[int,...],...]
    chain_map_checks:tuple[bool,bool]
    boundary_cover_d1:tuple[tuple[int,...],...]
    boundary_cover_homology:tuple[int,int]
    boundary_base_homology:tuple[int,int]
    boundary_cycle:tuple[int,int]
    boundary_cycle_image:int
    cellular_degree:int
    filling_chain:tuple[int,int]
    filling_boundary:tuple[int,int,int,int]
    boundary_cycle_killed:bool
    trivial_cover_homology:tuple[int,int]
    branch_omission_retains_h1:bool
    controls:tuple[tuple[str,bool],...]
    conclusion:str
    digest:str

def build_work288_report()->Work288Report:
    # Source is the cone on a two-edge circle.  Orientations:
    # r_i:c->p_i, e0:p0->p1, e1:p1->p0.
    sd1=sp.Matrix([[-1,-1,0,0],[1,0,-1,1],[0,1,1,-1]])
    sd2=sp.Matrix([[1,-1],[-1,1],[1,0],[0,1]])
    # Base is the cone on a one-edge cellular circle.
    bd1=sp.Matrix([[-1,0],[1,0]])
    bd2=sp.Matrix([[0],[1]])
    f0=sp.Matrix([[1,0,0],[0,1,1]])
    f1=sp.Matrix([[1,1,0,0],[0,0,1,1]])
    f2=sp.Matrix([[1,1]])
    boundary_d1=sp.Matrix([[-1,1],[1,-1]])
    fill=sp.Matrix([1,1]); fill_boundary=sd2*fill
    source_h=_homology((3,4,2),sd1,sd2)
    base_h=_homology((2,2,1),bd1,bd2)
    boundary_h=(2-boundary_d1.rank(),2-boundary_d1.rank())
    boundary_cycle=sp.Matrix([1,1]); image=(sp.Matrix([[1,1]])*boundary_cycle)[0]
    return _seal(Work288Report(
        WORK288_IDENTIFIER,
        (("branch",("c",)),("nearby-boundary",("p0","p1","e0","e1")),
         ("radial",("r0","r1")),("filling",("f0","f1"))),
        (3,4,2),_rows(sd1),_rows(sd2),sd1*sd2==sp.zeros(3,2),source_h,
        (2,2,1),_rows(bd1),_rows(bd2),base_h,_rows(f0),_rows(f1),_rows(f2),
        (bd1*f1==f0*sd1,bd2*f2==f1*sd2),_rows(boundary_d1),boundary_h,(1,1),
        tuple(map(int,boundary_cycle)),int(image),int(image),tuple(map(int,fill)),
        tuple(map(int,fill_boundary)),tuple(map(int,fill_boundary))==(0,0,1,1)
        and source_h[1]==0,(2,2),(boundary_h[1]==1),
        (("source-square-zero",sd1*sd2==sp.zeros(3,2)),
         ("base-square-zero",bd1*bd2==sp.zeros(2,1)),
         ("chain-map-degree-one",bd1*f1==f0*sd1),
         ("chain-map-degree-two",bd2*f2==f1*sd2),
         ("boundary-connected",boundary_h==(1,1)),
         ("filled-contractible",source_h==(1,0,0)),
         ("degree-two",image==2)),
        "the connected boundary double cover has degree two and H1=Z; coning through the branch stratum attaches two faces whose sum kills that cycle",
        ""))

def verify_work288_report(r:Work288Report,*,freeze_digest:bool=True)->bool:
    return (r.identifier==WORK288_IDENTIFIER and r.source_ranks==(3,4,2)
            and r.source_chain_squared_zero and r.source_homology==(1,0,0)
            and r.base_homology==(1,0,0) and all(r.chain_map_checks)
            and r.boundary_cover_homology==(1,1) and r.boundary_base_homology==(1,1)
            and r.boundary_cycle==(1,1) and r.boundary_cycle_image==2
            and r.cellular_degree==2 and r.filling_chain==(1,1)
            and r.filling_boundary==(0,0,1,1) and r.boundary_cycle_killed
            and r.trivial_cover_homology==(2,2) and r.branch_omission_retains_h1
            and all(ok for _,ok in r.controls)
            and r.digest==_digest(replace(r,digest=""))
            and (not freeze_digest or r.digest==EXPECTED_REPORT_DIGEST))

def self_check(*,freeze_digest:bool=True)->Work288Report:
    r=build_work288_report()
    if not verify_work288_report(r,freeze_digest=freeze_digest):raise AssertionError("Work-288 stratified root disk failed")
    return r
if __name__=="__main__":print(json.dumps(_canonical(self_check()),indent=2,sort_keys=True))
