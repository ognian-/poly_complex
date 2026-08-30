# Work 411 — MF Socle Naturality and Its First Periodic Defect

Status: complete. Date: 2026-08-30.

The family factorization has explicit closed odd cocycles

```text
theta_x=wedge_x-x*iota_x-lambda*x*y*iota_y,
theta_y=wedge_y-y^2*iota_y.
```

Their product has naïve boundary--bulk form

```text
-12*x*y^2 - 4*lambda*y^4 + 2*lambda^2*x^2*y^2.
```

At `u=0`, HPL reduction identifies this with the constant Jacobian socle, so
the special-fiber MF–Jacobian–Moser square commutes.  The localized MF
intertwiner from Work 404 is also exact.

Periodically, however, the HPL lift of this naïve form differs from horizontal
Gauss--Manin transport.  The first mismatch occurs at `lambda^3*u`, followed
by three further exact rational coefficients through `lambda^7,u^2`.  There
are no mismatches at `u=0` or through deformation order two.

This is a valuable localization: an MF isomorphism transports objects, but
the horizontal periodic Chern character also needs the higher Hochschild /
Getzler correction isolated in Work 410.  No periodic naturality square is
claimed yet.

```text
report  Coh_poly/work411-e6-mf-moser-naturality/v1
digest  cd7295a1c4431189e729dd4a47fb92b35714b9782c7c977f73ffe7c27d576635
```

> **Freeze evidence, not ontology.**
