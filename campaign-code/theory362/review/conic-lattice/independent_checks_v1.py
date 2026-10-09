#!/usr/bin/env python3
"""New bounded probes; this does not rerun the source packet's 78 checks.

The matrices below are a topological normal form, not the receiver's marked
incidence matrix. Written geometry and the source theorem carry that boundary.
"""
import gzip
import hashlib
import json
from pathlib import Path

import sympy as sp
from sympy.matrices.normalforms import smith_normal_form
from sympy.polys.domains import ZZ

ROOT = Path(__file__).resolve().parents[4]
HERE = Path(__file__).resolve().parent
SOURCE = ROOT / "campaign-code/theory362/conic-source"
checks = []


def test(name, condition, **evidence):
    checks.append({"id": name, "pass": bool(condition), **evidence})
    assert condition, name


def sha(data):
    return hashlib.sha256(data).hexdigest()


manifest = json.loads((SOURCE / "manifest-v1.json").read_text())
test("sealed-manifest-byte-pins", all(
    len((ROOT / r["path"]).read_bytes()) == r["bytes"]
    and sha((ROOT / r["path"]).read_bytes()) == r["sha256"]
    for r in manifest["files"]
), checked_files=len(manifest["files"]))
tex = (SOURCE / "source.tex").read_bytes()
test("gzip-source-independent-extraction", gzip.decompress(
    (SOURCE / "0806.1507v2-source.bin").read_bytes()) == tex)
passages = json.loads((SOURCE / "selected-passages-v1.json").read_text())
lines = tex.splitlines(keepends=True)
test("selected-passages-match-pinned-primary-lines", all(
    b"".join(lines[p["line_first"]-1:p["line_last"]])
    == (ROOT / p["path"]).read_bytes()
    for p in passages["passages"]
), passage_count=len(passages["passages"]))

# A separate explicit handle construction. For the branched genus-one base,
# the two lifted base handles are interchanged and two branch handles are
# anti-invariant. T and T contribute one anti handle each. Order: lifted
# base sheet 1, lifted base sheet 2, four anti handles.
J = sp.Matrix([[0, 1], [-1, 0]])
O_v = sp.diag(*([J] * 6))
O_h = sp.diag(*([J] * 5))
sigma = sp.zeros(12)
sigma[0:2, 2:4] = sp.eye(2)
sigma[2:4, 0:2] = sp.eye(2)
for k in range(4, 12):
    sigma[k, k] = -1
D = sp.diag(1, -1)
F = sp.diag(1, -2)
C = sp.zeros(10, 12)
C[0:2, 0:2] = D
C[0:2, 2:4] = -D
for k in range(4):
    C[2+2*k:4+2*k, 4+2*k:6+2*k] = F
B = O_v.inv() * C.T * O_h
test("independent-handle-adjunction-integral", all(x.q == 1 for x in B),
     variance="C: V -> H; B: H -> V; C^t O_H = O_V B")
test("independent-handle-full-BC", B*C == sigma-sp.eye(12))
test("independent-handle-CB", C*B == -2*sp.eye(10))
test("independent-handle-symplectic-involution", sigma.T*O_v*sigma == O_v)

I = sp.zeros(12, 2)
I[0:2, 0:2] = sp.eye(2)
I[2:4, 0:2] = sp.eye(2)
A = sp.zeros(12, 10)
A[0:2, 0:2] = sp.eye(2)
A[2:4, 0:2] = -sp.eye(2)
A[4:12, 2:10] = sp.eye(8)
test("invariant-pullback-primitive", list(smith_normal_form(I, domain=ZZ).diagonal()) == [1, 1])
test("invariant-pairing-is-two-base-pairing", I.T*O_v*I == 2*J)
test("anti-pairing-and-orthogonality", A.T*O_v*I == sp.zeros(10, 2)
     and abs(int((A.T*O_v*A).det())) == 4)
test("kernel-is-invariant-in-handle-model", C*I == sp.zeros(10, 2)
     and C.rank() == 10)


def nonzero_smith(M):
    return [abs(int(x)) for x in smith_normal_form(M, domain=ZZ).diagonal() if x]


anti_smith = nonzero_smith(C*A)
full_smith = nonzero_smith(C)
gluing_smith = nonzero_smith(I.row_join(A))
test("anti-source-index-and-cokernel", anti_smith == [1]*4 + [2]*6,
     elementary_divisors=anti_smith, index=64)
test("full-source-index-and-cokernel", full_smith == [1]*6 + [2]*4,
     elementary_divisors=full_smith, index=16)
test("invariant-anti-finite-gluing", gluing_smith == [1]*10 + [2]*2,
     elementary_divisors=gluing_smith, index=4)
test("anti-pairing-index-reconstruction", abs(int(((C*A).T*O_h*(C*A)).det())) == 2**12)

# Hostile controls expose the guards independently of this normal form.
# Without branching, a torus isogeny has image diag(2,1), while its deck
# transformation is a translation and acts trivially on H^1.
unramified_pullback = sp.diag(2, 1)
test("unramified-primitive-pullback-hostile", nonzero_smith(unramified_pullback) == [1, 2],
     conclusion="The ramified loop-correction argument must not be used for an etale cover.")
test("diagonal-averaging-hostile", any(x.q == 2 for x in (sp.eye(12)-sigma)/2),
     conclusion="P(V) is not an integral sublattice; projection cannot replace A.")
test("odd-torsion-rational-lift-hostile", (-2) % 3 != 0,
     witness="Add target Z/3 with both incidence maps zero on torsion: rational identities persist, CB=-2 id fails on torsion.")

# Recover local Fano algebra independently by Groebner elimination.
m, n, alpha, beta = sp.symbols("m n alpha beta")
G = sp.groebner([m+alpha**2, n+beta**2, 2*alpha*beta], m, n, alpha, beta)
test("local-Fano-ideal-elimination", G.reduce(alpha*beta)[1] == 0
     and G.reduce(m+alpha**2)[1] == 0 and G.reduce(n+beta**2)[1] == 0)
G0 = sp.groebner([alpha**2, alpha*beta, beta**2], alpha, beta)
test("node-fibre-is-length-three", all(G0.reduce(x)[1] == 0
     for x in [alpha**2, alpha*beta, beta**2])
     and all(G0.reduce(x)[1] == x for x in [sp.Integer(1), alpha, beta]),
     standard_monomials=["1", "alpha", "beta"], flat_double_cover=False)

receipt = {
    "schema": "Theory362ConicLatticeIndependentReviewChecks-v1",
    "baseline_commit": "4183f1fd4142a42048b8e6ebdd7cc9f0d4f93913",
    "opening_commit": "f13f249ba0c52ca22d0de318fd3fc270a1743479",
    "review_role": "fresh skeptical reviewer",
    "automatic_promotions": 0,
    "not_actual_compact_marking": True,
    "source_tex_sha256": sha(tex),
    "check_count": len(checks),
    "all_pass": all(c["pass"] for c in checks),
    "checks": checks,
    "limitations": [
        "The integer matrices are an independent branched-cover handle normal form, not native GL10 coordinates.",
        "The finite checks do not prove source completeness, Lefschetz, integral blowup cohomology, PD, or geometric realization.",
        "The review's written derivation keeps rational Chow and integral free-Betti authority separate."
    ]
}
(HERE / "independent-receipt-v1.json").write_text(json.dumps(receipt, indent=2)+"\n")
print(json.dumps({"all_pass": receipt["all_pass"], "check_count": len(checks),
                  "receipt": str(HERE / "independent-receipt-v1.json")}, indent=2))
