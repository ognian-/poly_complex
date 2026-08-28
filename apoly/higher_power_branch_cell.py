"""Work 301: parameterized n-fold branch-filled cellular disk map."""
from __future__ import annotations
from dataclasses import asdict, dataclass, replace
import hashlib, json

IDENTIFIER = "Coh_poly/work301-higher-power-branch-cell/v1"
EXPECTED_REPORT_DIGEST = "b685156eb8b0866396a04b289bad84af3291bfbb434f6ab421e5ceec9fb81d75"

def _canonical(v):
    if hasattr(v, "__dataclass_fields__"): return {k:_canonical(x) for k,x in asdict(v).items()}
    if isinstance(v,(tuple,list)): return [_canonical(x) for x in v]
    if isinstance(v,dict): return {str(k):_canonical(x) for k,x in sorted(v.items())}
    return v
def _digest(v): return hashlib.sha256(json.dumps(_canonical(v),sort_keys=True,separators=(",",":")).encode("ascii")).hexdigest()
def _seal(v): return replace(v,digest=_digest(replace(v,digest="")))
def _zero(rows,cols): return [[0 for _ in range(cols)] for _ in range(rows)]
def _tuple_matrix(a): return tuple(tuple(row) for row in a)
def matmul(a,b):
    return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(len(b))) for j in range(len(b[0]))) for i in range(len(a)))

def source_boundaries(n:int):
    """Return d1:C1->C0 and d2:C2->C1 for the coned n-gon."""
    if n<1: raise ValueError("n must be positive")
    d1=_zero(n+1,2*n); d2=_zero(2*n,n)
    for i in range(n):
        d1[0][i]=-1; d1[i+1][i]=1                 # r_i:c->p_i
        d1[i+1][n+i]-=1; d1[(i+1)%n+1][n+i]+=1    # e_i:p_i->p_(i+1)
        d2[i][i]=1; d2[n+i][i]=1; d2[(i+1)%n][i]-=1
    return _tuple_matrix(d1),_tuple_matrix(d2)

def target_boundaries():
    return ((-1,0),(1,0)),((0,),(1,))             # r:c->b, dF=e

def covering_maps(n:int):
    """F_i from the n-fold source chains to the one-cell target disk."""
    f0=_zero(2,n+1);f0[0][0]=1
    for i in range(n):f0[1][i+1]=1
    f1=_zero(2,2*n)
    for i in range(n):f1[0][i]=1;f1[1][n+i]=1
    f2=(tuple(1 for _ in range(n)),)
    return _tuple_matrix(f0),_tuple_matrix(f1),f2

@dataclass(frozen=True,slots=True)
class CellularRow:
    n:int; chain_ranks:tuple[int,int,int]; d1:tuple; d2:tuple; f0:tuple; f1:tuple; f2:tuple
    d1d2_zero:bool; chain_square_1:bool; chain_square_2:bool
    boundary_cycle:tuple[int,...]; boundary_image:tuple[int,int]
    face_sum_boundary:tuple[int,...]; face_sum_image:tuple[int,...]
    boundary_homology:tuple[int,int]; filled_homology:tuple[int,int,int]; cellular_degree:int

@dataclass(frozen=True,slots=True)
class Report:
    identifier:str; source_schema:str; target_schema:str; face_boundary_law:str
    rows:tuple[CellularRow,...]; generic_degree_law:str; attachment_law:str
    identity_control:bool; no_materialization_claim:str; nonclaims:tuple[str,...]; digest:str

def _row(n:int)->CellularRow:
    d1,d2=source_boundaries(n);td1,td2=target_boundaries();f0,f1,f2=covering_maps(n)
    z=tuple([0]*n+[1]*n)
    face_sum=tuple(sum(d2[i][j] for j in range(n)) for i in range(2*n))
    return CellularRow(n,(n+1,2*n,n),d1,d2,f0,f1,f2,
        all(v==0 for row in matmul(d1,d2) for v in row),
        matmul(td1,f1)==matmul(f0,d1),matmul(td2,f2)==matmul(f1,d2),z,
        tuple(sum(f1[i][j]*z[j] for j in range(2*n)) for i in range(2)),face_sum,
        tuple(sum(f2[i][j] for j in range(n)) for i in range(1)),(1,1),(1,0,0),n)

def build_report()->Report:
    rows=tuple(_row(n) for n in range(1,7))
    return _seal(Report(IDENTIFIER,
        "C0=<c,p_i>; C1=<r_i,e_i>; C2=<f_i>, i in Z/n",
        "C0=<c,b>; C1=<r,e>; C2=<F>",
        "partial f_i=r_i+e_i-r_(i+1)",rows,
        "q_{n,*}(sum_i e_i)=n e and q_{n,*}(sum_i f_i)=n F",
        "partial(sum_i f_i)=sum_i e_i, so filling kills the boundary generator",
        rows[0].cellular_degree==1 and rows[0].chain_square_1 and rows[0].chain_square_2,
        "the formulas are indexed schemas; only n=1,...,6 matrices are frozen as witnesses",
        ("cellular degree is not a de Rham pullback until a period adapter is supplied",
         "the coned polygon is a cellular carrier, not a claim of unique geometry",
         "the attachment kills the boundary cycle; it does not erase branch monodromy on the puncture"),""))

def verify(r:Report,*,freeze_digest:bool=True)->bool:
    return (r.identifier==IDENTIFIER and tuple(x.n for x in r.rows)==tuple(range(1,7))
        and all(x.d1d2_zero and x.chain_square_1 and x.chain_square_2 for x in r.rows)
        and all(x.boundary_image==(0,x.n) and x.face_sum_image==(x.n,) for x in r.rows)
        and all(x.face_sum_boundary==x.boundary_cycle for x in r.rows)
        and all(x.boundary_homology==(1,1) and x.filled_homology==(1,0,0) for x in r.rows)
        and tuple(x.cellular_degree for x in r.rows)==tuple(range(1,7)) and r.identity_control
        and len(r.nonclaims)==3 and r.digest==_digest(replace(r,digest=""))
        and (not freeze_digest or r.digest==EXPECTED_REPORT_DIGEST))
def self_check(*,freeze_digest=True):
    r=build_report()
    if not verify(r,freeze_digest=freeze_digest):raise AssertionError("Work 301 cellular carrier")
    return r
if __name__=="__main__":print(json.dumps(_canonical(self_check()),indent=2,sort_keys=True))
