# Three exact higher-rank reconstruction folds

Status: proved on the ((1,2,1)) fork. Date: 2026-09-07.

The noncommuting chart (a=(1,0)), (b=(1,1)) supports three distinct
lossy shadows, each repaired by a different residual.

First, arrow partition is lost by the sum (S=P+Q).  With
(D=P-Q) and (2) invertible,

\[
 P=\frac{S+D}{2},\qquad Q=\frac{S-D}{2}.                   \tag{HRA.1}
\]

The ambient linear kernel is every pair ((H,-H)); positivity and the
rank-one equations cut a nonlinear fibre inside it.  This is the first
matrix-valued factorization fibre in the campaign.

Second, endpoint BGP reflection replaces (P) by its complement
(K=pI-P).  Retaining (p=\operatorname{tr}P) gives

\[
 P=pI-K.                                                    \tag{HRA.2}
\]

Third, adjacency flattening loses the vertex-idempotent partition.  Work
1746 supplies

\[
 K_{\rm flat}\longmapsto(K_{\rm src},R_{\rm cross}),qquad
 K_{\rm flat}=K_{\rm src}+R_{\rm cross}.                   \tag{HRA.3}
\]

Equations (HRA.1--3) share the fold pattern

\[
 \text{rich object}\longmapsto(\text{declared shadow},
                                  \text{typed kernel coordinate}),          \tag{HRA.4}
\]

but their residuals—arrow difference, complement scale, and off-block
interference—are not interchangeable.  This makes the “residual transfer is
universal” question precise: the *form* (HRA.4) is reusable; its coordinate
is determined by the map and type.

All inverses and a generic sum-kernel element are checked over exact
rationals.  The result strengthens factorization, BGP, and fold at once and
prepares the response fibration: response can be stored on the shadow while
the fibre retains exactly the information required to lift it.

> **Freeze evidence, not ontology.**
