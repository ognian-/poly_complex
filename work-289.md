# Work 289 — Bounded Constructible Root Data

Status: complete.

Date: 2026-08-28.

The root carrier now has explicit two-stratum coefficient data.  The nearby
stalk is `V=Q^2`, the branch stalk is `W=Q`, and monodromy on `V` is the swap
matrix `M`.  With

```text
eta(1)=(1,1),       epsilon(a,b)=a+b,
```

both maps commute with monodromy.  The image of `eta` is `ker(M-I)`, the image
of `M-I` is `ker(epsilon)`, and `epsilon eta=2`.  Thus the displayed four-term
sequence is exact over `Q`, invariants and coinvariants both have dimension
one, and `(epsilon/2) eta=1` supplies a normalized split.

The trivial double cover has dimensions `(2,2)`.  The anti-invariant sign
component is acyclic over `Q` and has branch rank zero.  In characteristic
two, sign becomes trivial and `epsilon eta=0`, so the normalized split is not
available.  These are direct coefficient-sensitive controls.

```text
report identifier  Coh_poly/work289-constructible-root-local-system/v1
report digest      8e25aedea770cebfd891a52c4fc571eccc8e79a60b97547a4519458059958abd
source             c7d3db3ef16014487482884bc962a62cc73dc78ee13ba8d870af28cb49711645
```

This is a bounded nearby/branch-stalk model, not a general theorem about
constructible sheaves.
