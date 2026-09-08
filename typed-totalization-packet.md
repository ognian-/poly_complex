# The typed observer--Kan totalization packet

Status: general finite-set theorem and typed synthesis at Work 2123.

A relative totalization problem is recorded as

\[
 \mathbb T=(C\xrightarrow K D,\ F,\ d,\ I_d,\operatorname{Tot},
             \kappa,\operatorname{Fib}(\kappa),\mathcal R),          \tag{2123.1}
\]

where `I_d` is the appropriate comma category, `Tot` is explicitly a limit
or colimit, `kappa` is the comparison/unit/counit map, and `R` retains its
object, isotropy, and comma-topology residuals.  This is one carrier, not a
claim that these coordinates are interchangeable.

The relative cell ranks are:

| rank | object |
|---:|---|
| 0 | boundary/source/target objects |
| 1 | addressed witnesses and their arrows |
| 2 | comparison maps between totalizations |
| 3 | Beck--Chevalley, Fubini, or naturality coherences |
| 4 | residual/coherence-between-coherences cells |

These are interface-relative ranks.  They do not assign an eternal absolute
dimension to a mathematical operation.

## Finite observer--totalizer theorem

For a map of finite sets `q:W->V`, the automorphisms of `W` invisible after
`q` are precisely independent permutations within its fibres:

\[
 \ker(\operatorname{Sym}(W)\to\operatorname{Map}(W,V))
 \cong\prod_{v\in V}\operatorname{Sym}(q^{-1}v),                    \tag{2123.2}
\]

and hence have order `prod_v |q^-1(v)|!`.  Moreover `q` is bijective exactly
when every target fibre has cardinality one.  This gives a sharp zero
criterion for the finite-set residual packet:

\[
 \mathcal R_{\rm Set}(q)=
 ((|q^{-1}v|-1)_v,\ \prod_v\operatorname{Sym}(q^{-1}v))=0
 \quad\Longleftrightarrow\quad q\text{ is bijective}.              \tag{2123.3}
\]

The exact witness `W={a0,a1,b}->V={A,B}` has fibre sizes `(2,1)`.  Its object
excess is `(1,0)` and its invisible symmetry group has order two.  Taking
only `V`, or only the scalar total, loses both the duplicated witness and its
exchange symmetry.

## Why this connects the next layers

- A toric fan diagram will provide `C`, affine charts will provide `F`, and
  scheme gluing will provide `Tot`.
- A subdivision or support inclusion provides `K`; its exceptional or
  outside-incidence term belongs to `R`.
- Branch lifts, torus stabilizers, Work2 filler choices, and BGP-supported
  objects live in fibre groupoids rather than coarse sets.

## Boundary

The zero criterion is proved only for finite sets.  Equivalence of groupoids
requires essential surjectivity and full faithfulness (or contractible
homotopy fibres under suitable hypotheses), not merely cardinal-one coarse
fibres.  Scheme gluing and derived totalization will be guarded adapters.

> **Freeze evidence, not ontology.**  The packet makes loss coordinates
> composable without declaring one universal ambient category.

