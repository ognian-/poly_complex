# Coherent Fibered Descent Atlas

## Purpose

This atlas is the operational map for Works 230–242. It records what each
carrier supplies, which equations are generic, which meanings are admitted,
where exact obstructions live, and which datum would reopen each boundary.

## The common spine

```text
typed carrier
    │
    ├── fold F : presentation → released essence
    │       └── Fib(F) records lost distinctions and nullhomotopies
    │
    ├── presentation change (R,S)
    │       └── Q repairs GR-SF = dQ+Qd
    │               └── N_Q = [[R,0],[-Q,S]] on fibers
    │
    ├── composition
    │       └── Q_21 = Q_2 R_1 + S_2 Q_1
    │
    ├── comparison of correction choices
    │       └── Q_direct-Q_paste = dH-Hd
    │               └── T_H is the fiber homotopy
    │
    ├── coefficient transport u : Z^k → Z^l
    │       └── R,S,Q,H tensor u
    │
    ├── closed sparse observation
    │       └── restriction / overlap / compatible union
    │
    └── admitted semantics
            └── factor, ETP, EML, branch, history, metric, cost
```

The spine is generic algebra. Meaning is attached by typed constructors.

## Forced formulas

| duty | formula | status | nearby failure |
|---|---|---|---|
| fiber differential | `[[d_C,0],[-F,-d_A]]` | proved | dropping degree `-1` loses the repair coordinate |
| corrected map | `[[R,0],[-Q,S]]` | proved | missing or `+Q` leaves rank-one residuals |
| pasted correction | `Q2 R1 + S2 Q1` | proved | reversed order is generally ill-typed/noncommuting |
| secondary boundary | `Qd-Qp=dH-Hd` | conditional on supplied `H` | a Hom-complex class need not be a boundary |
| coefficient change | upper `⊗Z^k`, lower `⊗Z^l`, vertical `⊗u` | proved for every integral `u` | transport is not equivalence when `u` is noninvertible |
| sparse gluing | literal compatible union | proved as a finite support lemma | conflicting overlap is rejected |

## Carrier atlas

| carrier | local geometry | fold/fiber meaning | `Q` | `H` | coefficient structure | admitted boundary |
|---|---|---|---|---|---|---|
| polynomial/factor | occurrence graph and factor-resolution blocks | forgotten factor presentation | graph correction | requested-block contractible thickening | COPY diagonal/conormal | factor proof and completeness |
| ETP | typed rewrite/proof boundaries | released proof endpoint | rewrite:2 | rewrite:3 | signature adapter | declaration, trace, orientation |
| EML | uniform occurrence diamonds | released elementary-function output | sheet-aware route correction | rank-skipped branch filler | two-sheet module | logarithm domain and branch chart |
| HDAG/Work2 | realization vertices, transitions, history cells | fold to six released realizations | strict/transition comparison | history or formal filler | lineage incidence | actual historical witness |
| virtual indexed | symbolic block families and halos | requested observation | sparse local correction | sparse local coherence | entrywise tensor tags | closure/gluing axiom |
| extraction | direct, pasted, and full macrocomplexes | chosen realization | required interface | optional/required proof depth | target cost algebra | measured hardware semantics |

## Factor path

```text
factor occurrence complex
    → factor fold/resolution
    → nonzero graph Q
    → child Q1,Q2 and pasted Q
    → supplied nonzero H
    → factor ETP proof adapter
    → COPY diagonal [1,1]^T
    → anti-normal parity obstruction
```

Reopening points:

- replace the successful thickening by an intrinsic factor coherence;
- fill the remaining native-triangle and conormal-relative proof boundaries;
- change coefficients to test the determinant-two obstruction;
- connect factor resolution to an EML macro implementing the same function.

## EML/branch path

```text
EML occurrence diamond
    → two-sheet lift
    → guarded local logarithm branch
    → EML Q
    → simultaneous deck step
    → pasted Q
    → rank-skipped branch H
    → lazy closed overlap schema
```

Load-bearing controls:

- `y=0` is excluded;
- one-sided deck action fails;
- values, first jets, and locally constant branch shifts remain distinct;
- a rank skip is a successful realization, not a universal ontology.

## Fold/HDAG path

```text
40 lineage vertices
    → fold to 6 released realizations
    → raw fiber H0 rank 34
    → 34 transition-forest edges
    → exact integral contraction
```

For pairwise histories without a joint history:

```text
unfilled relation loop → H1 rank 1
formal proof 2-cell    → kills H1 algebraically
semantic joint history→ requires an independent witness
```

This distinction should be preserved when transferring the theorem to the
external HDAG project.

## Rectangular coefficient atlas

| map | interpretation | exact consequence | obstruction |
|---|---|---|---|
| `[1,1]^T : Z→Z²` | COPY diagonal / coefficient duplication | transports `Q`, `H`, and proof cell | noninvertible; symmetric integral retraction impossible |
| sheet permutation | branch deck action | simultaneous action intertwines `Q` | one-sided action fails |
| zero rectangular map | nonfaithful transport control | still gives a valid chain map | cannot reflect conflicts/equivalence |
| `v=[2,-1]` after `[1,1]^T` | sequential test with `vu=1` | coefficient change commutes with paste | order remains typed |

## Geometry atlas

| support | measured shape | useful signal | nonclaim |
|---|---|---|---|
| factor `Q` | star | concentration of correction around a shared role | not factor semantics by itself |
| EML `Q` | edge | compact route correction | not analytic validity |
| conormal | parallel rank-one `K_{3,2}` pattern | diagonal versus anti-normal separation | not an integral splitting |
| branch | rank-two orthogonal matching | independent sheet directions | not global continuation |
| HDAG transition | 60° same-fiber, 90° cross-fiber contacts | resolution organization | not history semantics |
| factor/EML `H` | isometric active graph | common coherence duty | identical graph does not identify carriers |

## Extraction atlas

Within each semantic family:

| representation | retains | loses/hides | favored by example policy |
|---|---|---|---|
| direct lazy macro | exact `N_Q`, closed interface | child route and `H` | compact-local |
| pasted lazy macro | child provenance and paste | direct-versus-paste filler | intermediate diagnostics |
| full lazy bundle | direct, paste, children, `H`, guards/proofs | nothing required by full query | reuse-diagnostic |

Typing precedes cost. Factor and EML candidates are never compared as though
they implement the same semantic function without an explicit adapter.

## Obstruction and reopening atlas

| tempting claim | exact obstruction | reopening datum |
|---|---|---|
| literal kernel naturality | `Rc` has nonzero `G` image | strict square or homotopy fiber |
| every correction cycle has `H` | nonzero Hom-complex class | add degree-two target or declared proof cell |
| all semantic carriers descend | only two four-observation panels | admitted support functor plus arbitrary-cover proof |
| `Q/H` determine meaning | branch/proof/history guards are independent | faithful semantic reconstruction theorem |
| coefficient change is equivalence | rectangular and zero maps | explicit inverse/retract/quasi-isomorphism |
| direct equals pasted | nonzero `dH-Hd` in both carriers | vanishing discrepancy or chosen normalization |
| support metric classifies semantics | isometric `H` supports with different meanings | proven dynamic/semantic invariant |
| formal filler is historical witness | algebraic 2-cell lacks recorded event | joint-history constructor |
| symmetric integral COPY split | determinant/parity two | invert 2 or choose an asymmetric side |
| fixed object-per-dimension ontology | rank skip and thickening realize the same duty differently | a universality theorem for geometric realization |

## Object-per-coherence-degree

The evidence supports the following working correspondence:

```text
degree 0  state / value / occurrence
degree 1  map / dependency / transition / fold
degree 2  correction Q / relation / rewrite witness
degree 3  secondary H / proof filler / homotopy
higher    coherence among fillers and transformation cubes
```

This is a discovery guide, not a frozen cell-dimension law.

## Creative frontier

1. Find a third carrier with intrinsic `H`.
2. Test a triple overlap and its Čech obstruction.
3. Measure geometry dynamically under paste and contraction.
4. Build one factor↔EML semantic adapter for a small polynomial identity.
5. Transfer the fiber-resolution criterion to an external HDAG fold.
6. Vary coefficients to expose torsion and characteristic-two behavior.
7. Add one symbolic affine schedule transformation to a virtual coherent
   carrier.

The atlas should expand when new evidence appears. It should not be used to
close these alternatives prematurely.
