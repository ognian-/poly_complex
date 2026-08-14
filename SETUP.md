# Research environments for `theory-1.md`

Two independent toolchains are set up:

- **Environment A — `apoly`** (conda: SageMath + Python stack) — the default for
  Stages I–III and most of §15–§17, §20.
- **Environment B — Julia + Oscar + Catlab** — for the categorical & rewrite
  layers (§14, §18) and a second, modern algebra/polytope engine.
- **Environment C — Lean 4 + Mathlib** — trusted formal-verification layer
  (§25.13).

---

## Environment A — `apoly` (conda)

The repository-level `environment-apoly.yml` pins the core versions used by
the audited experiments.  Create the environment with

```bash
conda env create -f environment-apoly.yml
```

The file pins the packages whose exact arithmetic or algorithmic behavior is
trusted by the work logs; Conda resolves their transitive dependencies from
`conda-forge`.

### Activate

```bash
source $HOME/miniforge3/bin/activate
conda activate apoly        # or: mamba activate apoly
```

Python kernels: register the env as a Jupyter kernel with
`python -m ipykernel install --user --name apoly`.

## Installed tools → sections of `theory-1.md`

| Tool | Version | Covers |
|------|---------|--------|
| **SageMath** | 10.7 | Core of everything. Polynomial rings `ZZ[X]`, polytopes, Newton polytopes, simplicial complexes + homology, braid groups, links & Jones polynomial, hyperplane arrangements, tropical varieties. Integrates the engines below. |
| ↳ Singular (via Sage) | — | Gröbner bases, ideals `J_inc`, syzygies → §15.2, §14, §25.11 |
| ↳ gfan (via Sage) | — | Gröbner fans, tropical varieties → §20.2, §25.11 |
| ↳ polymake interface (via Sage) | — | polytopes, triangulations, secondary polytopes → §4.2, §15.3, §20 |
| ↳ GAP (gap-core) | — | braid/pure-braid groups, fin. pres. groups → §16, §18 |
| **SymPy** | 1.14 | Lightweight exact polynomial arithmetic, fast Stage-I prototyping → §2–§3 |
| **NetworkX** | 3.6 | incidence/wiring graphs, rewrite graphs, connectedness of fibers → §19.1, §14, §25.10 |
| **NumPy / SciPy** | 2.4 / 1.17 | numerics, linear algebra backends |
| **GUDHI** | 3.13 | simplicial-complex Morse reduction, persistent homology → §21, §25.5 |
| **quimb** | 1.15 | tensor networks, gauge transforms, contraction order → §19, §25.5 |
| **Regina** | 7.4.1 | pinned complete 3-sphere/3-ball backend with an explicit opaque-trust boundary → §12, §25.2 |
| **JupyterLab** | 4.6 | notebooks for exploration/verification |

For Regina, the Python distribution metadata supplies the patch identity
`7.4.1`; the installed engine's coarser `regina.versionString()` is `7.4`.
`apoly.recognition.backend_identity()` records and checks both values.

Env size ~3.6 GB.

## Verified working (Stage-I core)

```python
# sage -c '...'
R = PolynomialRing(ZZ, names=("a","b","c")); a,b,c = R.gens()
p = a^2 - 3*b*c + 1
# Prop 4.1: minimal active-face count = coefficient l1 norm
sum(abs(cc) for cc in p.coefficients())            # -> 5
p.newton_polytope().vertices_list()                 # Sec 20.2
SimplicialComplex([[1,2,3],[2,3,4]]).homology()     # Sec 5
BraidGroup(3)                                       # Sec 16
Link(BraidGroup(3)([1,1,1])).jones_polynomial()     # Sec 17
```

## Not yet installed (optional, per stage)

| Tool | Stage / section | How to get |
|------|-----------------|------------|
| **TOPCOM** | §15.3 circuit flips, secondary polytopes | source build (Rambau) |
| **SnapPy** (knot 3-mfld) | §17 hyperbolic invariants | `snappy.computop.org` wheels (Sage already does Jones/braids) |
| **Macaulay2** | §15.2 incidence ideals, §15.4 Orlik–Solomon | source; Sage/Singular covers most |

(Catlab/AlgebraicRewriting and Lean 4 + Mathlib are now set up — see
Environment B and Environment C below.)

Most of §15–§17 and §20 is already reachable through Sage + Singular + polymake interface.

---

## Environment B — Julia + Oscar + Catlab (repo project `env-julia/`)

### Activate

```bash
./julia-env.sh            # interactive Julia REPL with Oscar/Catlab preloaded project
./julia-env.sh file.jl    # run a script
./julia-env.sh -e '...'   # one-liner
```
Under the hood this runs `julia --project=env-julia`. Julia 1.11.9 (via juliaup);
Julia 1.12 was tried first but segfaulted in Pkg's artifact downloader with Oscar's
large JLL binaries — 1.11 (LTS) is the stable target.

### Installed packages → sections of `theory-1.md`

| Package | Covers |
|---------|--------|
| **Oscar.jl** | one system wrapping Singular, polymake, GAP, Hecke, Nemo. Ideals/Gröbner, polytopes & triangulations, projective varieties, finite & finitely-presented groups → §15.1–15.2, §4.2, §12, §16 |
| ↳ Singular (via Oscar) | Gröbner bases, syzygies → §15.2, §14 |
| ↳ polymake (via Oscar) | polytopes, lattice points, facets → §20 |
| ↳ GAP (via Oscar) | groups, braid groups → §16, §18 |
| **Catlab.jl** | monoidal / symmetric-monoidal / **Hypergraph (Frobenius)** category theories; ACSets → §18 (ribbon, bimonoidal, copying §18.3) |
| **AlgebraicRewriting.jl** | DPO / typed-graph rewriting, critical pairs → §14, §25.10 coherence |

Depot size ~4.5 GB (`~/.julia`).

### Verified working

```julia
using Oscar
R, (a,b,c) = QQ[:a, :b, :c]
groebner_basis(ideal(R, [a*b-c, a^2-b]))   # Sec 15.2
projective_space(GF(101), 2)               # Sec 15.1
cyclic_polytope(2, 5)                       # Sec 4.2 / 20
order(symmetric_group(4))                  # Sec 16 (GAP)

using Catlab, AlgebraicRewriting
using Catlab.Graphs: path_graph; path_graph(Graph, 3)   # Sec 14 substrate
using Catlab.Theories                                   # Sec 18 theories
```

---

## Environment C — Lean 4 + Mathlib (repo project `env-lean/`)

### Activate

```bash
./lean-env.sh status       # versions + pinned Mathlib
./lean-env.sh build        # lake build
./lean-env.sh lake build EnvLean
```
Lean 4.33.0 + Lake 5.0.0 via `elan` (`~/.elan`). Mathlib is pinned to tag
**`v4.33.0`** in `lakefile.toml`; its post-update hook auto-fetches the prebuilt
`.olean` artifacts (8702 files), so Mathlib does **not** need to be built from
source. Total `.lake` footprint ~3.8 GB.

### Covers → sections of `theory-1.md`

Trusted proof layer (§25.13): formal verification of the algebraic core —
polynomial rings `ℤ[X]` (§1.1), the signed-monomial signature, conservation
laws for local moves (§9/§10.3, eq. 21), distributivity (§8), and equality by
coefficient comparison (Prop 2.1).

### Verified working (`env-lean/EnvLean/Basic.lean`)

```lean
import Mathlib
open Polynomial
#synth CommRing (Polynomial ℤ)                                 -- §1.1 : ℤ[X]
example (R) [CommSemiring R] (a b c : R) : a*(b+c) = a*b + a*c := by ring   -- §8
example (p q : Polynomial ℤ) : Decidable (p = q) := inferInstance         -- Prop 2.1
```
Build: `8708 jobs` succeed.

### Note

`lake update` exits 0 but (Lake 5.0.0 + Mathlib post-update interaction) does
not write `.lake/manifest.toml`. Reproducibility is still guaranteed by the
pinned `rev = "v4.33.0"` + pinned `lean-toolchain`.

---

## Quick reference

| Want to work on… | Env | Command |
|---|---|---|
| `c_K` / `Φ`, normal forms (Stages I–III) | A | `conda activate apoly; sage` |
| Incidence ideals / Gröbner (§15.2) | A or B | Sage-Singular or Oscar-Singular |
| Polytopes / Newton / tropical (§20) | A | `sage` (polymake interface) |
| Categorical / ribbon / rewriting (§14, §18) | B | `./julia-env.sh` (Catlab) |
| Knots / braids (§16, §17) | A | `sage` |
| Discrete Morse (§21) | A | GUDHI |
| Tensor nets (§19) | A | `python -c "import quimb"` |
| Complete `S3`/`B3` backend (§12, §25.2) | A | `python -c "from importlib.metadata import version; import regina; print(version('regina'), regina.versionString())"` |
| Trusted proof certs (§25.13) | C | `./lean-env.sh build` |
