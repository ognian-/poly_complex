# Derived behavior carrier schema

Status: executable native schema. Date: 2026-09-05.

The first campaign gate selects a **filtered derived behavior flag**, not a
bare complex and not a tuple of unrelated invariants.

## Native address

A carrier has address

\[
\mathfrak D(R;U,X,E,S,\mathcal R,q;
 h,m,e,\tau,\lambda\mid\Gamma,H_{\rm parent}),
\tag{1}
\]

where:

- (R) is the coefficient ring or field;
- (E=[U\oplus X\to X^*]) is the internal Euler complex;
- (S=H^0(E)) is the witness object;
- (S\to\mathcal R\to U) is the polarized boundary flag;
- (h) is silent-witness rank or module data;
- (m) is visible multivalue rank or module data;
- (e) is composition trajectory excess;
- (	au) is the torsion/Fitting profile;
- (lambda) is the determinant-line address;
- (Gamma) records field, projectivity, flatness, saturation, orientation,
  and formal-completeness guards;
- (H_{\rm parent}) retains a chosen fold or presentation history.

The coordinates are intentionally not totalized into one dimension.
Homological degree says where a defect occurs; filtration says how it meets
the semantic boundary; relative ranks say how large it is.

## Native maps

The schema distinguishes:

1. chain isomorphism or quasi-isomorphism of Euler complexes;
2. isomorphism of the full filtered flag;
3. equality of the boundary-relation shadow;
4. equality after rationalization or another scalar extension;
5. equality of determinant/Fitting observers;
6. equality of a finite jet or formal inverse tower.

Each downward map is an observer with a named kernel. In particular, silent
stabilization is invisible to item 3 but visible to items 1--2, while a
nonunit stabilization becomes invisible under rationalization but is visible
to integral torsion.

## Gate-one separators

| Collision | Coarse observer | Separating coordinate |
|---|---|---|
| regular / signed vertical | Euler homology dimensions | polarized (M) complex |
| signed vertical / mixed | boundary projection dimensions | silent Euler/witness (H) |
| nondegenerate / zero stabilization | relation shadow | quasi-isomorphism and (H) |
| unit / nonunit stabilization | rationalized complex | integral torsion and Fitting ideal |

These controls define the minimum loss contract of every later derived-fold
observer. A downstream theory may use a smaller shadow only when its forgotten
coordinates are irrelevant under explicit guards.

> **Freeze evidence, not ontology.**
