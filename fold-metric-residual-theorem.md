# Fold Metric Residual Theorem

Status: proved for finite-dimensional real inner-product folds at Work 2519.

Let (A:(V,G)\to(W,H)) be linear.

1. The induced coimage map
   (V/\ker A\to\operatorname{im}A) is an isometry for the metric transported
   through (A).  For fixed metrics it is an isometry precisely when its
   nonzero singular values are all one.
2. Kernel, marked cokernel, pullback Gram operator (A^*HA), and the polar
   partial isometry form a loss packet.  The singular multiset alone classifies
   only up to independent orthogonal changes of frame.  The Gram operator
   restores marked source distortion; the polar sidecar restores marked output
   orientation.
3. With
   (R(A;G,H)=A^*HA-G), composable folds satisfy

   \[
     R(BA;G,K)=R(A;G,H)+A^*R(B;H,K)A.
   \]

   Thus alternative factorizations redistribute local metric debt while
   retaining the endpoint residual.
4. If an ETP occurrence fold sums fibres of sizes (m_\ell), the target metric
   `diag(1/m_l)` makes it a quotient isometry.  Its residual energy is exactly
   within-fibre variance, so occurrence addressing has intrinsic metric
   content independent of operation arity.
5. For EML, value-domain guards and first-jet conditioning are distinct.  The
   tree (E(t,E(t,1))=e^t-t) has nonzero local Jacobian gains and zero composite
   derivative at (t=0).  Operator norms remain submultiplicative, but lower
   singular-value bounds require quantitative transversality of each incoming
   image to the next kernel.

These conclusions answer prospective Q17--Q19.  Q17 is a guarded theorem;
Q18 is false in marked coordinates but true for unmarked orthogonal orbits;
Q19 is false under domain guards alone and becomes valid after the appropriate
rank/transversality guard.

Cell incidence by itself does not create a metric.  It selects the source and
target spaces on which transported metrics, Gram residuals, and angles can be
typed.  Hessian and curvature transport remain second-jet obligations rather
than consequences of the first-jet theorem.
