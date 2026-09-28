# Theory306 — independent module, construction and EML review

Advisory skeptical review by the corpus/boundary agent. No implementation or
authoritative atlas file was edited. `automatic_promotions=0`.

Verdict: accept the three clients in their stated bounded senses. Thirteen
tests passed (3 module, 5 construction, 5 EML), including the full 938-gate
native EML jet evaluation. Three additional construction fixtures and full
emitted-trace replays also passed. No blocking mathematical issue was found.

## Pins

| Input | SHA256 |
|---|---|
| theory306-module.md | 98ab390b6684a3d732586f8e8ed0e6f0d1fe99878760194e75e69d80e9e6dc7d |
| theory306-construction.md | 288cf2db96d2d3d66e9d44c88968757344b0078f11e12b47844d0330dd45b8ea |
| theory306-eml.md | dd25d8b0bd7ccba77f1fa7adacfd760f669ac82b8d446cfa33979f18382195c9 |
| apoly/theory306_module.py | 2729d757ae781759c0b11fd3d63784322f21ca8797d7afb33dfa62b79d30caa9 |
| apoly/theory306_construction.py | 914a0e15c49452b7ca78d42bde7826d81c0ce189895785f1a4a2c7b14f503027 |
| apoly/theory306_eml.py | 39b6fc142492792843059ee941429ee87b9c7dc03aa06f1073fcf7be4c96f42a |
| apoly/test_theory306_module.py | 9cbbe0c08fee515a078a9fd57e97877b8bcc80c650d43f4e6bb1d8d5bc951d8b |
| apoly/test_theory306_construction.py | 3b64233fb1b9d0e0953e5a20dc0780e7ea52cf91945416514227ae1afc3c2120 |
| apoly/test_theory306_eml.py | 489ea888c3669b54e0e658febbf26dbeceddd14f3e78cf8363494d5bc306aa68 |
| theory306-module.json | d8e4136f4a462f388f511f80064eed0a3630c05b70995449c05d1669b38a2e31 |
| theory306-construction.json | eecd8402c9aca9c283233698efec09cd244469673520a708fc5cc844a71454c5 |
| theory306-eml.json | 14f8f2d28abb7518511e13980e4594772d700ebbd5dbf82f28a8bf90d1f1a554 |
| apoly/theory300_metric.py | 1cac94c417203d8c38978db6e3ca17335bc804191e0319b9fe90f76d0b0d162a |
| apoly/eml_safe_compiler.py | 50576c4fb9cd2c2fc5f8ceaddc5d21649b1d74aaf2ba4de4b556936368d0a194 |

The inherited metric reader was limited to the singular-stop constructor;
the EML reader inspected syntax/macros and relevant implementation portions,
not the whole historical compiler campaign. The deformation dependency is
separately reviewed in `theory306-review-family.md`.

## Matrix-factor module

For `N=M_n(C)` with normalized trace, `dim_N(pN)=Tr(p)/n=k/n` is the
correct right-module dimension. Its ordinary complex vector-space dimension
is `kn`, so dividing the flattened dimensions by `n²` is correct. Dividing
by n would incorrectly assign dimension n to N itself.

The maps are scalar matrices applied to copies of the right module. Scalar
row and column reductions therefore remain right-N-linear and identify
cohomology with E,E,0. Finite dimension makes images closed; no analytic
closure theorem is being smuggled in. The class represented by r tensor p
is nonzero because a right-module-linear cokernel functional sends it to
`4p!=0`. This is a coefficient extension of an existing linear complex,
not a nonlinear matrix-valued marked-ruler equation.

Left unitary multiplication maps `pN` isomorphically to `(UpU*)N`, with
inverse left multiplication by U*. The noncentral right-multiplication
counterexample is correct: with x=E11, a=E12, B=diag(1,2), `(xa)B=2E12`
but `(xB)a=E12`. Rank-one and full-rank controls test the trace scale.

Minor clarification: an extension to arbitrary finite von Neumann algebras
needs an **actual nonzero projection** if retaining the nonzero obstruction;
for p=0 the extended complex and obstruction both vanish. The executable
contract already enforces positive rank.

## Permitted construction on the singular determinant chart

The inherited guard enforces `det M=uv+R²=0` and `||M||_F²=1`, so M has
rank one with unique nonzero singular value one. Thus its pseudoinverse is
M^t and `x0=M^t w` is the minimum-norm solution precisely after the
consistency check. The normalized perpendicular to a nonzero row spans
ker M and is orthogonal to x0. The unit-circle equation therefore reduces
to the scalar nonnegative defect D, giving the stated one or two roots.

Every emitted nonliteral instruction refers backward and uses one declared
primitive. The only inserted rational literals are supplied parameters or
fixed arithmetic constants; the resulting roots are produced by the trace.
The native checker invoked first is a bounded placement check, not an
unrestricted root-selection primitive in the trace. If a permitted operation
is missing, that trace is rejected; this is not a universal impossibility
claim. The domain checks use exact rational/algebraic signs, not samples.

Additional audited fixtures, all with rho=1:

| R, midpoint, a, b | Result | Emitted operations |
|---|---|---|
| 12/25, 7/50, -39/25, 24/25 | Tangent root (3/5,4/5), accepted **without sqrt** in allowed set | 37 |
| 12/25, 7/50, -24/25, 4/25 | Two roots `(3/10 ∓ 2sqrt(3)/5, 2/5 ± 3sqrt(3)/10)` | 57 |
| 0, 1/2, 0, -1 | Zero-first-row chart correctly uses second row; roots (1,0),(-1,0) | 57 |

Each operation list was replayed through the exact trace interpreter and
its addressed value checked against the emitted value. The constructor also
checked all roots against the inherited native circle/mark receiver. These
tests add branch coverage; they do not prove physical continuous motion.

## EML domain and jet audit

The inherited safe helpers were inspected algebraically. Write
`ex=exp(x)` and `gx=exp(x)-x>=1`. Negation and addition use subtraction
only with positive first argument. The four positive products satisfy

    ex*ey - ex*gy - gx*ey + gx*gy = (ex-gx)(ey-gy) = xy.

The first argument of the final subtraction is a sum of positive products.
Reciprocal uses `exp(-log u)` only for positive integer denominators.
Induction on polynomial syntax therefore pays the global real-domain
claim for this bounded compiler; a successful single-point test is not its
justification. Copying is shared addresses, not an extra numeric primitive.

At an E gate the value, gradient and Hessian recurrence is correct by the
chain rule, including the positive `gb gb^t/b²` term from minus log.
The evaluator checks the right input's strict positivity before taking the
logarithm and rejects unproved signs. Arithmetic cancellation/expansion
does not deliberately split log or power branches. The failed earlier
unrestricted-simplify run is documented and is not counted as evidence.

The complete native test passed all 938 E gates at (1,0,1), and matched
the independently differentiated constraint values, Jacobian and Hessians.
The stored DAG digest, 942 node count and 938 primitive count were separately
checked from the JSON. The negative-input addition fixture also passed;
the branch-erased logarithm and forward-reference controls reject correctly.
The interrupted expensive mixed-product fixture remains unverified, not a
pass, as the draft states.

The symbolic exact computation is not a stable floating-point evaluation
strategy, a root finder, or a motion constructor. Those scope boundaries
are appropriately retained.

## Execution

The 13-test run took about 28 seconds under
`/home/ogi-agent/.local/bin/glibc-local-run` with
`/home/ogi-agent/.local/share/mamba/envs/apoly-audit4/bin/python` and explicit
`PYTHONPATH=/home/ogi-agent/github/poly_complex:/home/ogi-agent/github/poly_complex/apoly`.
It ran `python -m unittest -v test_theory306_module test_theory306_construction test_theory306_eml`.
Only an upstream mpmath deprecation warning appeared; no test failed.
