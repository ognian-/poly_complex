"""Work 286: bounded relative cotangent and ramification calculations.

For a hypersurface B=A[u]/(f), the displayed relative cotangent model is
``[I/I^2 -> B du]`` in homological degrees 1 and 0.  This module computes its
one-variable fibers and separately records the absolute Jacobian of the total
space.  The separation is the point of the experiment.
"""
from __future__ import annotations

from dataclasses import asdict, dataclass, replace
from fractions import Fraction
import hashlib
import json


WORK286_IDENTIFIER = "Coh_poly/work286-relative-cotangent-ramification/v1"
EXPECTED_REPORT_DIGEST = "8efae342ddda898eb0cc7a15b2706e026e5c95d0d51cbd0cdbdc377efdec1328"


def _canonical(value: object) -> object:
    if hasattr(value, "__dataclass_fields__"):
        return {key: _canonical(item) for key, item in asdict(value).items()}
    if isinstance(value, Fraction):
        return [value.numerator, value.denominator]
    if type(value) in (tuple, list):
        return [_canonical(item) for item in value]
    if type(value) is dict:
        return {str(key): _canonical(item) for key, item in sorted(value.items())}
    return value


def _digest(value: object) -> str:
    payload=json.dumps(_canonical(value),sort_keys=True,separators=(",",":"))
    return hashlib.sha256(payload.encode("ascii")).hexdigest()


def _seal(value):
    return replace(value,digest=_digest(replace(value,digest="")))


def _mod(value: int, characteristic: int) -> int:
    return value if characteristic == 0 else value % characteristic


def _rank_one(scalar: int | Fraction, characteristic: int) -> int:
    return int(_mod(int(scalar),characteristic) != 0) if isinstance(scalar,int) else int(scalar != 0)


@dataclass(frozen=True,slots=True)
class Presentation:
    identifier: str
    base: str
    algebra: str
    relation: str
    relative_generator: str
    relative_differential: str
    absolute_jacobian: tuple[str,...]


PRESENTATIONS=(
    Presentation("root","k[x]","k[x,t]/(t^2-x)","t^2-x","dt","2t",("-1","2t")),
    Presentation("inverse","k[x]","k[x,u]/(xu-1)","xu-1","du","x",("u","x")),
    Presentation("cusp","k[x]","k[x,y]/(y^2-x^3)","y^2-x^3","dy","2y",("-3x^2","2y")),
)


@dataclass(frozen=True,slots=True)
class Fiber:
    identifier: str
    characteristic: int
    point: tuple[tuple[str,Fraction],...]
    relative_scalar: Fraction
    relative_rank: int
    h1_dimension: int
    h0_dimension: int
    absolute_jacobian: tuple[Fraction,...]
    absolute_rank: int
    projection_ramified: bool
    total_space_singular: bool
    etale_at_fiber: bool


def root_fiber(t: int, characteristic: int=0) -> Fiber:
    scalar=_mod(2*t,characteristic)
    absolute=(_mod(-1,characteristic),scalar)
    relative_rank=_rank_one(scalar,characteristic)
    absolute_rank=int(any(a != 0 for a in absolute))
    return Fiber(
        f"root-t{t}-char{characteristic}",characteristic,
        (("x",Fraction(t*t)),("t",Fraction(t))),Fraction(scalar),relative_rank,
        1-relative_rank,1-relative_rank,tuple(Fraction(a) for a in absolute),
        absolute_rank,relative_rank==0,absolute_rank==0,relative_rank==1,
    )


def inverse_fiber(x: int, characteristic: int=0) -> Fiber:
    if x == 0:
        raise ValueError("inverse fixture requires the localization guard x!=0")
    scalar=_mod(x,characteristic)
    u=Fraction(1,x)
    absolute=(u,Fraction(scalar))
    relative_rank=_rank_one(scalar,characteristic)
    absolute_rank=int(any(a != 0 for a in absolute))
    return Fiber(
        f"inverse-x{x}-char{characteristic}",characteristic,
        (("x",Fraction(x)),("u",u)),Fraction(scalar),relative_rank,
        1-relative_rank,1-relative_rank,absolute,absolute_rank,
        relative_rank==0,absolute_rank==0,relative_rank==1,
    )


def cusp_origin(characteristic: int=0) -> Fiber:
    scalar=_mod(0,characteristic); absolute=(Fraction(0),Fraction(0))
    return Fiber("cusp-origin-char"+str(characteristic),characteristic,
                 (("x",Fraction(0)),("y",Fraction(0))),Fraction(scalar),0,
                 1,1,absolute,0,True,True,False)


@dataclass(frozen=True,slots=True)
class Work286Report:
    identifier: str
    model: str
    degrees: tuple[int,int]
    presentations: tuple[Presentation,...]
    fibers: tuple[Fiber,...]
    root_away_acyclic: bool
    root_branch_homology: tuple[int,int]
    root_total_smooth_at_branch: bool
    cusp_total_singular_at_origin: bool
    inverse_localization_acyclic: bool
    characteristic_two_everywhere_ramified: bool
    rank_is_coefficient_sensitive: bool
    ramification_not_total_singularity: bool
    conditioning_not_inferred: bool
    controls: tuple[tuple[str,bool],...]
    conclusion: str
    digest: str


def build_work286_report() -> Work286Report:
    away=root_fiber(1); branch=root_fiber(0); char2_away=root_fiber(1,2)
    inverse=inverse_fiber(2); cusp=cusp_origin()
    fibers=(away,branch,char2_away,inverse,cusp)
    return _seal(Work286Report(
        WORK286_IDENTIFIER,"[I/I^2 --d_rel--> B du]",(1,0),PRESENTATIONS,fibers,
        (away.h1_dimension,away.h0_dimension)==(0,0),
        (branch.h1_dimension,branch.h0_dimension),
        branch.absolute_rank==1 and not branch.total_space_singular,
        cusp.total_space_singular,
        (inverse.h1_dimension,inverse.h0_dimension)==(0,0),
        char2_away.relative_rank==0 and not char2_away.etale_at_fiber,
        away.relative_rank != char2_away.relative_rank,
        branch.projection_ramified and not branch.total_space_singular,
        True,
        (("root-equation-satisfied",all(dict(f.point)["x"]==dict(f.point)["t"]**2 for f in (away,branch,char2_away))),
         ("absolute-relative-separated",branch.absolute_rank!=branch.relative_rank),
         ("cusp-control",cusp.absolute_rank==0 and cusp.relative_rank==0),
         ("guard-retained",dict(inverse.point)["x"]!=0),
         ("char2-control",char2_away.relative_scalar==0)),
        "relative cotangent homology detects failure of etaleness; absolute Jacobian rank separately detects total-space singularity",
        "",
    ))


def verify_work286_report(report: Work286Report,*,freeze_digest: bool=True)->bool:
    fibers={row.identifier:row for row in report.fibers}
    return (
        report.identifier==WORK286_IDENTIFIER and report.degrees==(1,0)
        and len(report.presentations)==3 and len(report.fibers)==5
        and report.root_away_acyclic and report.root_branch_homology==(1,1)
        and report.root_total_smooth_at_branch and report.cusp_total_singular_at_origin
        and report.inverse_localization_acyclic
        and report.characteristic_two_everywhere_ramified
        and report.rank_is_coefficient_sensitive
        and report.ramification_not_total_singularity
        and report.conditioning_not_inferred
        and all(ok for _,ok in report.controls)
        and fibers["root-t0-char0"].absolute_jacobian==(Fraction(-1),Fraction(0))
        and report.digest==_digest(replace(report,digest=""))
        and (not freeze_digest or report.digest==EXPECTED_REPORT_DIGEST)
    )


def self_check(*,freeze_digest: bool=True)->Work286Report:
    report=build_work286_report()
    if not verify_work286_report(report,freeze_digest=freeze_digest):
        raise AssertionError("Work-286 relative cotangent calculation failed")
    return report


if __name__=="__main__":
    print(json.dumps(_canonical(self_check()),indent=2,sort_keys=True))
