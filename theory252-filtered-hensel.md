# Theory 252 — quotient-effective FilteredSPC Hensel lane

Status: **advisory, receiver-local finite theorem and exact computation**, 2026-09-23. This lane changes no atlas, grammar, benchmark, manifest, or inherited Theory249 record; `automatic_promotions = 0`. It answers the [Theory249 successor gap](theory249-filtered-spc-agent.md) by giving the Hensel-style example an actual finite quotient presentation. The main agent retains promotion authority.

## Baseline and scope

The inspected repository HEAD was `da8a6bd7984d6e81a5d9b3154b077609f51d90f3`. The inherited Theory249 record, advisory derivation, and Lean kernel had SHA-256 digests, respectively, `bc3ea222a236aa8c211ffb6d566e8ac16bf6b8fc57893ea42cd2d5002a0f8bf4`, `b748acd58733e36e9eae0fdb51c4ee6467dabd78e0d8d6db80542502138e9d09`, and `8920389045bcff3ebf3278f75d1a58582db0808690a121e02464068f8071184f`. The [handoff](/home/ogi-agent/tmp/filtered-spc-handoff.md) remains a proposal. This packet uses no new literature or PDE claim. It changes only [the exact generator](apoly/theory252_filtered_hensel.py), [the Lean kernel](env-lean/EnvLean/FilteredSPC252.lean), and this note.

The coefficient field is **exactly** `ℚ`, the polynomial has finite `x`-degree with coefficients represented modulo `t^A`, the target `A` is a positive integer, and the requested branch has a rational constant root `a`. The positive certificate requires `f(0,a)=0` and `d=∂_x f(0,a)≠0`. A multiple root is rejected; no claim is made over rings where `d` is not a unit.

## Finite quotient and receiver theorem

The executable carrier is `R_A=ℚ[t]/(t^A)≅ℚ^A` with unique coefficient vector `(c₀,…,c_{A−1})`. Addition and equality are coordinatewise; multiplication is the terminating convolution

`(cd)_k = Σ_{i=0}^k c_i d_{k−i}` for `0≤k<A`.

`Trunc.of` discards coefficients of degree at least `A`; `project(B)` discards degrees `B,…,A−1` for `1≤B≤A`. For a unit `c₀≠0`, `inv_unit` solves `(c c⁻¹)_0=1` and then each later coefficient by a triangular rational division. Thus quotient construction, projection, arithmetic, equality, and the required local solver are all terminating and exact. `XPolynomial.eval` uses Horner evaluation in this receiver.

For `f(t,x)=Σ_j f_j(t)x^j` and the branch `B_a={x∈R_A:x₀=a}`, define the frozen-derivative return

`T(x)=x−d⁻¹ f(t,x)`, where `d=∂_x f(0,a)∈ℚ×`.

The degree-zero equation is actually solved: `f(0,a)=0`, so `T(B_a)⊆B_a` and `T(a)−a∈tR_A`. This is a single local diagonal solver (`d⁻¹`), not an appeal to graph acyclicity. The exact divided-difference polynomial

`q_f(x,y)=Σ_{j≥1} f_j(t) Σ_{i=0}^{j−1} x^{j−1−i}y^i`

satisfies `f(x)−f(y)=(x−y)q_f(x,y)`. For `x,y∈B_a`, its constant coefficient is `d`. Therefore

`T(x)−T(y)=(x−y)(1−d⁻¹q_f(x,y))`,

and the second factor lies in `tR_A`. Hence `x−y∈t^rR_A` implies `T(x)−T(y)∈t^{r+1}R_A`, with saturation at `t^A=0`. Starting at `x₀=a`, the Theory249 finite increment argument gives an **exact fixed point in `R_A` after at most `A−1` returns**. Its original polynomial residual is exactly zero because `f(x)=d(x−T(x))`. It is the unique root in `B_a`: for any two such roots, `(x−y)q_f(x,y)=0`, while `q_f(x,y)` is a unit by its nonzero constant `d` and the explicit triangular inverse.

This is a proof for the displayed finite `ℚ`-coefficient receiver, not just an empirical observation. The Python checks exercise its operations and examples; they are not a substitute for the universal algebra argument. The Lean file proves a **reusable coefficient-prefix kernel** and a **branch-restricted** version on jets whose constant coefficient is the chosen `a`: a certified one-grade causal return staying in that branch reaches an exact quotient fixed point in `A−1` returns, unique *within the branch*. The unrestricted `Causal` structure is also a valid abstract theorem, but **cannot** be instantiated by this Hensel return on all jets: for `x²=1+t`, the `a=1` frozen step sends constant `0` to `1/2` and constant `1` to `1`, so it fails global gain at grade zero. The branch type is essential and accommodates the distinct `a=−1` root. Lean does **not** prove the Hensel polynomial evaluator, convolution ring laws, divided-difference identity, or the particular branch map's gain. These are mathematical derivations plus exact Python checks, not kernel-checked Hensel theorems.

## Exact receipt and hostile controls

Run `python3 apoly/theory252_filtered_hensel.py` from the repository root. It prints deterministic JSON and fails on any check (ordinary Python, without `-O`). The checked JSON stream has SHA-256 digest `5e783decfb1e941fce5f441516ceb593e0919e10eb83455be151a3d9780f26ea`. The check packet includes 729 associativity/distributivity triples, 81 commutativity pairs, 405 projection-homomorphism pair checks, and explicit unit inverses on the sample vectors at `A=5`. It verifies the divided-difference identity, unit inverse, and one-grade gain on up to 81 distinct ordered pairs per positive case (fewer when the target truncates the sample vectors). The frozen-derivative output is independently reconstructed by solving one coefficient at a time; all polynomial and fixed-point residuals are zero in the target quotient.

| Equation and branch | Target(s) | Exact representative at `A=4` | Depth bound |
| --- | --- | --- | --- |
| `x²=1+t`, `a=1`, `d=2` | `1,2,4,8` | `1 + t/2 − t²/8 + t³/16` | `A−1` |
| `x³+tx=1+2t`, `a=1`, `d=3` | `2,4,8` | `1 + t/3 − 2t²/9 + 17t³/81` | `A−1` |

The `A=8` square-root vector is `(1, 1/2, −1/8, 1/16, −5/128, 7/256, −21/1024, 33/2048)`. The `A=8` cubic vector is `(1, 1/3, −2/9, 17/81, −19/81, 70/243, −2464/6561, 10043/19683)`. Their eight displayed coefficients give exactly zero residual modulo `t^8`.

Three hostiles are kept distinct:

- `x²=t` at `a=0` has `d=0`; every constant-zero candidate has residual coefficient `−1` at `t`, so **no root exists for `A≥2`**. The generator rejects the simple-root adapter and records this obstruction at `A=5`.
- `x²=t²` at `a=0` also has `d=0`, but `x=t` and `x=−t` are distinct exact roots at `A=5`; a multiple root cannot be assigned simple-root uniqueness even when lifts exist.
- On the near-unit domain, `x=1+t` and `y=1` differ first at grade one, but `x²−y²=2t+t²` still differs first at grade one. Raw squaring has **zero** one-grade difference gain. The positive square-root adapter first isolates the derivative `2` and works with `u=x−1` in `tR_A`.

## Authority boundary and successor

The receiver theorem above is a finite algebra argument; the generator is an exact, reproducible finite-client receipt; `FilteredSPC252.lean` is a kernel-checked *conditional* quotient-prefix theorem with a branch-restricted interface. The link between the concrete Python polynomial return and Lean's **`BranchCausal`** gain certificate remains unformalized; the unrestricted `Causal` certificate is deliberately not claimed for it. Neither this packet nor the Lean build proves a completion-level root in `ℚ[[t]]`, a general Hensel lemma, a quadratic Newton rate, analytic convergence, or native realization in a different receiver. A compatible inverse-limit construction and a Lean proof of truncated convolution, divided differences and the concrete branch gain would be the next formalization steps. Extending from `ℚ` to a general complete local ring needs a separately certified unit test and effective quotient operations.

Verification commands:

```bash
python3 apoly/theory252_filtered_hensel.py
./lean-env.sh build EnvLean.FilteredSPC252
rg -n 'sorry|admit|axiom' env-lean/EnvLean/FilteredSPC252.lean
```

The last command should return no matches. No commit was made by this lane.
