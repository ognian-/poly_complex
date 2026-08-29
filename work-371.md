# Work 371 — Explicit A_k Fourier–Vanishing Adapter

Status: complete. Date: 2026-08-29.

The first genuine geometric comparison maps are now present. For
`f(z)=z^n`, the Milnor fiber over `1` is the cyclic set of `n` roots. After
choosing a root phase, the map

```text
z^(m-1) dz  |->  (1/n) sum_r zeta^(-mr) [root_r]
```

lands in the augmentation kernel of the finite-fiber chain complex. Character
orthogonality supplies a literal inverse, so this is a chain
quasi-isomorphism—not a reused dimension equality.

Twelve `A_k` comparisons are exact. Every map is monodromy-equivariant, and
the `1/n` normalization identifies the Grothendieck residue anti-diagonal with
the reduced-chain dot pairing across 78 rows. Thirty-six coordinate-phase
squares commute, and eight rows recover the existing Work2/Fox tame defect.

The map is not canonical on an unlabelled root set. Cyclic relabeling acts by
the corresponding character, so the phase choice is retained as an order-`n`
torsor. This is positive evidence for a natural comparison on an enriched
carrier and negative evidence for a basis-free direct map from `Jac(f)[0]`.

```text
report  Coh_poly/work371-ak-fourier-vanishing-adapter/v1
digest  ccc7e161a4a2661957ac714c7b07daacd220b4802d18c1a4e8dd4e40a9bc768d
source  0144f23f6d6781d63409bdb1b27879dbc34f0ba895f1622f34cd0bdd6d9f6478
```

> **Freeze evidence, not ontology.**
