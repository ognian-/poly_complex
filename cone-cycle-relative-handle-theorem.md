# Cone--Cycle Relative Handle Theorem

Status: proved in the campaign's relative strong-matching model. Date: 2026-09-09.

Let `C_n` be the simplicial cycle with `n>=3` vertices, let `t*C_n` be its
cone, and let

```text
R_n = SM(t*C_n rel C_n)
```

denote the downward closure of filtration-generated strong matchings after
pointwise-fixed boundary pairs are removed.  Let `r_a=({t},{t,a})` and let
`S_n` be the induced root-free subcomplex.

## Theorem

1. Tip deletion gives a simplicial isomorphism `S_n ~= SM(C_n)`.
2. No simplex contains two roots.
3. For every boundary vertex `a`,
   `link_Rn(r_a) ~= SM(P_(n-2))`.
4. There is a quotient homeomorphism

   `R_n/S_n ~= wedge_(a in C_n) Suspension SM(P_(n-2))`.

5. For `n>=4`, the pure relative complex simplicially collapses to
   `SM_pure(C_n)`.

The first three statements follow directly from the two surviving pair species
and vertex-filtration transport.  The fourth partitions each simplex by its
unique root, if present.  For the fifth, the pure path link is a collapsible
chain of top simplices; lifting its collapse through each root cone leaves the
spine fixed.  At `n=3`, the pure link is `SM(P_1)=S^0`, so the collapse claim is
correctly excluded.

Using Proposition 6.2 and Theorem 6.6 of
[Knudson--Owens-White](https://arxiv.org/abs/2609.06844v1), the quotient is
contractible for `n=0,1 mod 4`, a wedge of `n` spheres `S^(2k)` for
`n=4k+2`, and a wedge of `n` spheres `S^(2k+1)` for `n=4k+3` (with `n=3`
handled by `P_1`).

The theorem resolves Questions Q1--Q4.  It does not identify the absolute
homotopy type of the full relative complex and does not assert that a
contractible cofiber makes the pair trivial without the usual cofibration
interpretation.

