# A corpus degree mechanism on the actual polarized carrier

Candidate application of the pinned 2610.06518 source, s2.tex,
Proposition degreeBound and its norm-growth control. It supplies an equality
between polarized kernel/image degrees and the product of nonzero Rosati
singular values, followed by an upper bound. No global unlikely-intersection
statement is imported.

Use the literal right-i carrier of this campaign, lattice Z4 and alternating
form E of type(1,2). Its polarization degree as a cycle is L²=4. The positive
metric is S=EJ in the stored Kähler sign convention. A proposed integral matrix
M must commute with J before it is treated as an abelian endomorphism. Its
Rosati adjoint is S^(-1) M^transpose S. The saturation of the column lattice
gives the image elliptic lattice when rankM=2; the integral right kernel gives
the connected kernel lattice. Restrict E to either rank2 lattice to compute
its polarized degree. The nonzero Smith factors of M count kernel components.
Their product times the connected-kernel degree is the full kernel degree.

The source's projection example cannot simply be copied through the index2
isogeny B. The actual descended endomorphism used here is

    M=B diag(2,2,0,0) B^(-1).

It is integral and holomorphic, has image degree2, connected kernel degree2,
and two kernel components. Thus the full kernel degree is4. The nonzero
singular-value product is4 and the Rosati squared norm is8. The source equality
is 4*2=(4/2)*4; its first upper bound gives4<=8. This explicitly retains the
polarization and disconnected components rather than testing only matrix rank.

For the source's determinant-one shear family on the square elliptic cover,
use real matrices [[I,nD],[nD,(n²+1)I]], D=diag(1,-1), in quaternion coordinates.
The sign D is required by the second complex coordinate x2-i*x3. Conjugating
by B preserves the actual lattice for even n; n=1 is a hostile failure. The
companion checks n=0,2,4,10, each with full kernel degree1 and increasing norm.
This gives an actual-carrier counterexample to an increasing norm-only lower
bound, while all exact upper-bound identities pass. The underlying mechanism
is established in the source; the literal original-carrier descent and its
odd-n rejection are the new receiver-specific content.
