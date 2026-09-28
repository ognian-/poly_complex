# Theory306 — trace dimension of an actual deformation module

The coefficient algebra is the finite von Neumann factor N=M_n(C), with
normalized trace tau=Tr/n. For an actual rank-k orthogonal projection p,
E=pN is a right N-module of dimension k/n, not a cell of dimension k/n.
Extend the scalar marked-ruler complex of theory306-deformation.md to
E^3 -> E^4 -> E by the scalar matrices J and S. These maps commute with
right multiplication; S J=0. Scalar changes of basis split the complex, so
its reduced cohomology is E, E, 0. There are no closure issues in this finite
client. Its chain dimensions are (3k/n,4k/n,k/n), in integer degrees (0,1,2).

The obstruction r tensor p remains nonzero: the same cokernel covector
ell=(3,1,2,0) pairs to 4p. In particular n=2,k=1 supplies cohomology dimensions
(1/2,1/2,0) and retains a genuine obstruction. Independently flattening E
into its k*n matrix entries gives ordinary complex ranks; dividing by n^2
recovers these module dimensions. Dividing ordinary dimensions by n instead
would use the wrong normalization.

Left multiplication by a unitary U identifies pN and (UpU*)N as right modules.
Right multiplication by a noncentral matrix generally does not: the explicit
E11,E12,diag(1,2) control fails right-linearity. Erasing p changes the ranks.

This is a native module client for the *linearized complex and obstruction*,
not a nonlinear polynomial geometry on noncommuting matrix variables. In
particular we do not claim its derivative is obtained by naively replacing
scalar variables in the marked-ruler equations by matrices. The argument
extends conditionally to any actual projection in a finite von Neumann algebra;
no new irrational-trace projection, infinite spectral limit, or fractional
point-set cell is constructed. Authority: written algebraic argument, exact
flattened matrix checks, independently reviewed within Theory306.
