# Theory356 finite relative-entropy tangent obstruction

Retain the exact Theory355 M81 clock, tau=Tr/81, fixed-algebra expectation E and principal matched symbol Psi from Theory353. This tests the actual scalar relative-entropy constant; it makes no diffuse/domain identification or tensorization theorem.

Let A be diagonal in the native vertex basis, with A_x=cos(2pi*x1/3): value1 at x1=0 and -1/2 otherwise. Literal translation averaging gives E A=0, tau A=0 and tau A^2=1/2. The degree-one character and its conjugate are graph-Laplacian eigenvectors with eigenvalue3; the inherited positive subordinated clock therefore satisfies G0 A=-Psi(3)A. This necessary inherited spectral input is tied to the actual receiver; it is not a general gap-to-entropy implication.

For real -1<epsilon<2, rho_epsilon=I+epsilon A is strictly positive with tau rho=1 and E rho=I. Its relative entropy and faithful production are exactly

D(epsilon)=[(1+epsilon)log(1+epsilon)+2(1-epsilon/2)log(1-epsilon/2)]/3,

EP(epsilon)=Psi(3)*epsilon*[log(1+epsilon)-log(1-epsilon/2)]/3.

The production formula follows by differentiating rho_t=I+epsilon exp(-t Psi(3))A; no matrix-log approximation is used. Taylor expansion on the admitted interval gives D=epsilon^2/4+O(epsilon^3) and EP=Psi(3)*epsilon^2/2+O(epsilon^3). Thus EP/D tends to2Psi(3).

Consequently any uniform inequality EP>=c D on this actual receiver must satisfy c<=2Psi(3); under EP>=2alpha D it must satisfy alpha<=Psi(3). Every uniform finite-complete constant has the same upper bound because amplification n=1 is included. Together with the already proved finite-complete lower bound c*=81q4 this gives the nonoptimal interval c*<=c_opt<=2Psi(3). It neither proves the upper endpoint optimal nor that the lower endpoint is strict. Psi(3) is the inherited Gamma/determinant response, not a substituted log6.

The exact character, positivity range, trace and series check are retained in theory356-gamma-evidence.json. At epsilon=2 a zero eigenvalue invalidates this faithful log/production calculation. At epsilon=0 the quotient is0/0 and only the limit is used. A fixed nonscalar density from N is not this E-centered perturbation. No diffuse RDIC, unbounded generator or Fox-H heat kernel is supplied.

A fresh independent review found the stronger finite witness epsilon=1/2. Its exact eigenvalues are3/2 (27 times) and3/4 (54 times), with

D=log(9/8)/2, EP=Psi(3)log(2)/6.

Therefore c_opt<=Psi(3)log(2)/(3log(9/8))<2Psi(3). The strict inequality is equivalent to2<(9/8)^6, verified by9^6=531441>524288=2*8^6. This sharpens the interval with a genuine positive density; it still proves no optimal endpoint or native tensorization. Under the EP>=2alphaD convention halve both bounds.
