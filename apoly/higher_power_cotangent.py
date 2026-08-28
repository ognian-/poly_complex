"""Work 300: uniform relative cotangent and discriminant data for q_n."""
from __future__ import annotations
from dataclasses import asdict, dataclass, replace
import hashlib, json, math

IDENTIFIER = "Coh_poly/work300-higher-power-cotangent-discriminant/v1"
EXPECTED_REPORT_DIGEST = "50db0a0a66f6d8d7338698b99612fd88c0ce2444a1de1e78d81c6bbd450526e7"

def _canonical(v):
    if hasattr(v, "__dataclass_fields__"):
        return {k: _canonical(x) for k, x in asdict(v).items()}
    if isinstance(v, (tuple, list)):
        return [_canonical(x) for x in v]
    if isinstance(v, dict):
        return {str(k): _canonical(x) for k, x in sorted(v.items())}
    return v

def _digest(v):
    raw = json.dumps(_canonical(v), sort_keys=True, separators=(",", ":"))
    return hashlib.sha256(raw.encode("ascii")).hexdigest()

def _seal(v):
    return replace(v, digest=_digest(replace(v, digest="")))

def discriminant_coefficient(n: int) -> int:
    """Coefficient of x^(n-1) in Disc_y(y^n-x), including its sign."""
    if n < 1:
        raise ValueError("n must be positive")
    return (-1) ** (n * (n - 1) // 2 + n - 1) * n**n

def cycle_matrix(n: int) -> tuple[tuple[int, ...], ...]:
    """P e_j=e_(j+1 mod n), with columns the images of basis vectors."""
    return tuple(tuple(int(i == (j + 1) % n) for j in range(n)) for i in range(n))

@dataclass(frozen=True, slots=True)
class DegreeRow:
    n: int
    relative_complex: str
    relative_multiplier: str
    punctured_acyclic_over_q: bool
    branch_fiber_homology: tuple[int, int]
    ramification_order: int
    total_graph_smooth: bool
    discriminant_coefficient: int
    discriminant_x_order: int
    root_permutation: tuple[tuple[int, ...], ...]
    permutation_order: int

@dataclass(frozen=True, slots=True)
class CharacteristicRow:
    n: int
    characteristic: int
    characteristic_divides_degree: bool
    derivative_identically_zero: bool
    punctured_etale: bool
    discriminant_coefficient_mod_p: int
    inseparable: bool
    graph_still_smooth: bool

@dataclass(frozen=True, slots=True)
class Report:
    identifier: str
    family: str
    relative_presentation: str
    graph_equation: str
    graph_absolute_gradient: tuple[str, str]
    generic_discriminant: str
    generic_ramification_order: str
    generic_root_action: str
    rows: tuple[DegreeRow, ...]
    characteristic_rows: tuple[CharacteristicRow, ...]
    identity_has_no_branch: bool
    tame_rows_etale_off_branch: bool
    wild_rows_inseparable: bool
    graph_smooth_independent_of_coefficient: bool
    discriminant_and_derivative_agree_on_wildness: bool
    coefficient_nonreflection: str
    nonclaims: tuple[str, ...]
    digest: str

def _degree_row(n: int) -> DegreeRow:
    return DegreeRow(
        n=n,
        relative_complex=f"[B --{n}*t^{n-1}--> B dt]",
        relative_multiplier="1" if n == 1 else f"{n}*t^{n-1}",
        punctured_acyclic_over_q=True,
        branch_fiber_homology=(0, 0) if n == 1 else (1, 1),
        ramification_order=n - 1,
        total_graph_smooth=True,
        discriminant_coefficient=discriminant_coefficient(n),
        discriminant_x_order=n - 1,
        root_permutation=cycle_matrix(n),
        permutation_order=n,
    )

def _characteristic_row(n: int, p: int) -> CharacteristicRow:
    wild = n % p == 0
    return CharacteristicRow(
        n, p, wild, wild, not wild,
        discriminant_coefficient(n) % p,
        wild, True,
    )

def build_report() -> Report:
    rows = tuple(_degree_row(n) for n in range(1, 7))
    controls = ((3, 2), (2, 3), (4, 3), (2, 2), (3, 3), (6, 2), (6, 3))
    chars = tuple(_characteristic_row(n, p) for n, p in controls)
    return _seal(Report(
        IDENTIFIER,
        "q_n: Spec k[t] -> Spec k[x], x |-> t^n, n>=1",
        "I/I^2 -> Omega_{k[x,t]/k[x]} tensor B sends [t^n-x] to n*t^(n-1)dt",
        "t^n-x=0",
        ("partial/partial x=-1", "partial/partial t=n*t^(n-1)"),
        "Disc_y(y^n-x)=(-1)^(n(n-1)/2+n-1)*n^n*x^(n-1)",
        "ord_(t=0)(dq_n)=n-1 when n is nonzero in k",
        "one positive loop sends root j to j+1 mod n and cyclically permutes ordered factors",
        rows, chars,
        rows[0].branch_fiber_homology == (0, 0) and rows[0].ramification_order == 0,
        all(r.punctured_etale for r in chars if not r.characteristic_divides_degree),
        all(r.inseparable and not r.punctured_etale for r in chars if r.characteristic_divides_degree),
        all(r.graph_still_smooth for r in chars),
        all((r.discriminant_coefficient_mod_p == 0) == r.derivative_identically_zero for r in chars),
        "reduction modulo p may send n and the discriminant coefficient to zero although the integral cellular degree remains n",
        (
            "smoothness of the graph t^n-x is not etaleness of its projection",
            "discriminant vanishing, ramification order, and cyclic monodromy are related witnesses, not identical carriers",
            "the bounded panel is a regression fixture; the displayed symbolic formulas carry the generic statement",
            "characteristic-dividing coefficients do not faithfully reflect integral degree or tame monodromy",
        ),
        "",
    ))

def verify(r: Report, *, freeze_digest: bool = True) -> bool:
    return (
        r.identifier == IDENTIFIER and tuple(x.n for x in r.rows) == tuple(range(1, 7))
        and all(x.punctured_acyclic_over_q and x.total_graph_smooth for x in r.rows)
        and tuple(x.ramification_order for x in r.rows) == tuple(range(6))
        and tuple(x.discriminant_coefficient for x in r.rows) == (1, 4, -27, -256, 3125, 46656)
        and all(x.permutation_order == x.n for x in r.rows)
        and r.identity_has_no_branch and r.tame_rows_etale_off_branch
        and r.wild_rows_inseparable and r.graph_smooth_independent_of_coefficient
        and r.discriminant_and_derivative_agree_on_wildness
        and len(r.characteristic_rows) == 7 and len(r.nonclaims) == 4
        and r.digest == _digest(replace(r, digest=""))
        and (not freeze_digest or r.digest == EXPECTED_REPORT_DIGEST)
    )

def self_check(*, freeze_digest: bool = True) -> Report:
    r = build_report()
    if not verify(r, freeze_digest=freeze_digest):
        raise AssertionError("Work 300 cotangent/discriminant")
    return r

if __name__ == "__main__":
    print(json.dumps(_canonical(self_check()), indent=2, sort_keys=True))
