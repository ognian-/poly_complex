# DGR equations, saturation and graded section deficits

The independent Appendix C transcription specializes the printed source
equations to a=0. Its four cubics and six quartics vanish identically after
z=phi, h=H, g=G, without point sampling. On the fibers(h,g)=(1,1),(2,5),
the printed homogeneous ideal I has projective dimension2, degree12 and Hilbert
polynomial6n². The explicit missing quartic u satisfies u not in I but every
z_i*u in I. The corrected ten generators, replacing the redundant third printed
quartic, generate I:m^infinity=I:z0^infinity. The Hilbert-series difference is
t^4. This is a one-dimensional irrelevant-ideal torsion class at the cone
vertex, so Proj is unchanged. Root independently reconstructed these assertions
from the displayed coefficients and rejected a perturbed quartic.

These exact calculations establish corrected saturated homogeneous ideals on
the two named fibers. Saturation and Hilbert data alone do not prove smoothness,
primality, equality with the source parameterized image or an original integral
marking. Those conclusions need their own geometric hypotheses or comparisons.
No assertion about a nonzero deformation or every parameter is made here.

There is a further compiler distinction between the saturated coordinate ring
and the full section ring. Under the source's smooth abelian-surface and ample
type(1,6) identification, h0(nL)=6n² for n>0. Subtracting the calculated saturated
coordinate Hilbert series from the section-ring series gives exactly

    3*t^2 + 2*t^3.

Thus the degree-one coordinate language misses three classes in degree2 and
two in degree3. The latter are not another failure of ideal saturation: the
comparison already uses the saturated ideal. On(1,1) and the changed fiber(3,2),
the56 cubic monomials in the six phi sections have exact rank52. The144 products
phi_i*psi_j of the six degree-one sections and repaired24 degree-two sections
have rank54. Adding phi0*P and phi1*P raises the cubic-image ranks52→53→54.
Their affine functions are P and QP. These are **graded sections of3L**, not
polynomials required to have ordinary total degree3; P already represents a
section of2L in the preceding construction. Pole bounds add under multiplication,
so the new products have pole at most3. The source-conditioned dimension54
then certifies completeness on those fibers.

The bounded prototype `dgr_section_constructor_v1.py` returns repaired24 sections
and exact coefficients for selected quadratic H/G Wronskians on each accepted
request. Root tested(1,2),(3,2) and eight hostile requests; independent review
used(-1,3) and a separately transcribed polynomial model. Invoke it as

```bash
bash campaign-code/theory361/run-python.sh campaign-code/theory430/root/dgr_section_constructor_v1.py campaign-code/theory430/root/dgr-prototype/changed.json
```

This is an explicitly unregistered prototype, separate from the18 admitted
Theory430 service contracts. It supplies neither the original marking nor a
uniform parameter theorem. The next compiler task is to compute the graded
multiplication maps between the degree2 and degree3 deficits, identify the
corrected projective image, and build the literal original coordinate/period/H1
comparison. The precise exceptional locus and a-nonzero deformation remain
persistent research commitments.
