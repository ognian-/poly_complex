# Theory271 — a branch sector, and two genuinely different boundary contours

This is a new guarded extension of Theory270's actual common family, not a
claim that finite jets determine a family. Put Theta(s)=Gamma(s)^3 Gamma(a-s),
take 1<Re(a)<2, and supply L with exp(L)=z!=0. Integrate upward on Re(s)=c,
where c=+1/2 or -1/2. Write H_c=(2 pi i)^(-1) times this integral;
the right-minus-left formula below is H_(1/2)-H_(-1/2), not raw integrals.
Parameters range over compact subsets of the stated
domain. Pole locations leave just the triple pole s=0 between these contours.

Uniform vertical Stirling estimates give, for y of either sign,

    |Theta(c+iy) exp(-(c+iy)L)|
      <= C (1+|y|)^(2c+Re(a)-2) exp(-2pi|y|+y Im(L)).

There are matching leading asymptotics with a nonzero coefficient. Parameter
derivatives in a add powers of log(2+|y|); derivatives in L add powers of y.
Thus both contours and the horizontal closing segments have locally uniform
exponential decay when |Im(L)|<2pi. Differentiation is justified on compact
subsets of this OPEN branch sector, and right minus left is

    Gamma(a)/2 * ((L+3 EulerGamma+psi(a))^2 + psi1(a) + pi^2/2).

This is the actual oriented contour-transfer identity, with the chosen sheet
retained. Replacing L by L+2pi i may leave the allowed sector; a formal
polynomial residue still exists but the old integral representation may not.
The foundation is the complex-sector Stirling expansion and gamma Laurent
expansion, [DLMF5.11](https://dlmf.nist.gov/5.11),
[DLMF5.7](https://dlmf.nist.gov/5.7). Theory270 records the residue derivation.

At Im(L)=+/-2pi one tail loses its exponential decay. On the left contour
the remaining power is Re(a)-3 in (-2,-1), so the integral still converges
absolutely, locally uniformly in a and Re(L). Derivatives in a remain
permitted. Arbitrary derivatives in L are NOT justified by this bound.

On the right contour the remaining power is Re(a)-1>0. The ordinary
improper integral does not converge. Indeed Stirling gives on that tail a
nonzero leading amplitude C y^p, p=Re(a)-1>0, and a smooth phase with
derivative 2 log y+O(1) (reverse its sign on the opposite tail). On intervals
of length epsilon/log y, for fixed small positive epsilon, the phase changes
by at most a small constant and the amplitude is uniformly comparable to
y^p. After rotating by its initial phase, the real part of the tail integral
is bounded below by c y^p/log y, which tends to infinity. The Cauchy criterion
fails. This is not merely failure of absolute convergence. The same argument
with an exponentially growing amplitude excludes ordinary convergence beyond
the sector on the bad tail. Analytic continuation or regularized values are
different receivers and are not excluded.

The boundary therefore separates two contours which share the same local
residue formula: left still exists absolutely; right needs a new definition.
That is a concrete Work2 formal-versus-native separator and a branch-aware
Fox-H/EML guard, not a new claim about all Mellin-Barnes integrals.
