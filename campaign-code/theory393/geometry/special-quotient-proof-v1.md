# Special-fibre quotient: a degree-one integral pairing over F729

Advisory written proof for test 69. The receiver is the actual special fibre
`B=(J7 × J11)/<(δ7,δ11)>`, with each δ the retained nonzero branch 2-torsion
point. All constructions below are over k=F_(3^6). They do not descend to F3
by assertion, and say nothing about a relative or characteristic-zero projector.

1. Direct point counts of `C7:y²=x7−1` over F_(3^e), 1≤e≤6, give characteristic
polynomial `X6+27`. Cayley–Hamilton in the faithful Tate realization gives
`π7^6=[−27]`. For `E:y²=x³−x`, #E(F3)=4, so `πE²=[−3]` and likewise
`πE^6=[−27]`. Thus the k-Frobenius is the same scalar on both Tate modules.

2. For ℓ=2 and 5, the **integral** Tate homomorphism theorem over a finite
field identifies `Hom_k(A,A')⊗Zℓ` with the full Frobenius-commuting integral
Tate-module homomorphisms. Here every matrix commutes with the scalar.
Reference: Tate, *Endomorphisms of abelian varieties over finite fields*,
Inventiones 2 (1966), main theorem on p.134; primary scan
<https://pazuki.perso.math.cnrs.fr/index_fichiers/Tate66.pdf>, PDF page 0.
Using the integral theorem matters: rational surjectivity would not suffice.

3. Choose a Z2 basis of T2J7 whose first vector reduces to δ7; this is possible
because a nonzero vector modulo 2 has a primitive lift. Use any bases at 5
and of TℓE. Prescribe, modulo 2 and modulo 5, maps
`f:E→J7` with matrix `(e3,e4)` and `ψ:J7→E` with matrix `(e3ᵗ,e4ᵗ)`.
The integral theorem, reduction modulo ℓ, and CRT in the finitely generated
free abelian Hom groups produce **actual k-morphisms** f and ψ satisfying
both prescriptions. For precision: the map from Hom to its ℓ-adic completion
is dense, so its image modulo ℓ is all of the indicated finite matrix space;
the separate lifts can be combined by integer CRT coefficients. No numerical
equations for these morphisms are claimed.

Consequently ψ(δ7)=0 and ψf acts as the identity modulo both 2 and 5. This
nonzero elliptic-curve endomorphism is an isogeny, of degree d prime to 10
(its degree equals its determinant on either integral Tate module). Hence
gcd(d,20)=1. These conclusions do not require f itself to be an embedding.

4. Write φ:J7×J11→B. Since ψ kills δ7, ψ pr7 descends to an actual morphism
`barψ:B→E`. Likewise `2 pr11` kills the diagonal kernel and descends to
`barq:B→J11`. Define integral divisor classes
`D7=barψ*[0_E]`, `D11=barq*Θ11`, and integral 1-cycles
`Z7=φ_*(f,0)_*[E]`, `Z11=φ_*(0,i11)_*[C11]`.

The projection formula, including any degree of (f,0), gives

```
          Z7    Z11
D7         d      0
D11        0     20
```

Indeed `barψ φ(f,0)=ψf`; both cross composites are constant, whose pulled
back line bundles have degree zero. Finally `(2i11)*Θ11` has degree
`4·deg(i11*Θ11)=4·5=20`. No unproved full integral NS basis enters this step.

5. Choose a,b∈Z with ad+20b=1. Then the actual signed integral cycle
`Z=aZ7+bZ11` and divisor `D=D7+D11` satisfy `deg(D·Z)=1`. The correspondence
`Γ=Z×D ∈ CH^8(B×B)` therefore satisfies `Γ∘Γ=Γ` by the projection formula.
This is an actual integral Chow idempotent over F729. Positivity/effectivity
of Z is not claimed or needed. A convention interchanging source and target
uses the transposed correspondence and has the same idempotence proof.

The new rank calculation is compatible with this change of receiver:
geometrically J7 is isogenous to E³, hence has NS rank 3+4·3=15. J11 has
the retained NS rank25. Its slopes 1/5 and4/5 exclude Hom with supersingular
J7, so B has geometric NS rank40. The characteristic-zero rank8 and its
even-pairing theorem therefore cannot be transported to this special fibre.
This proof establishes a pairing without serializing the full integral rank40
order, without F3 descent, and without the original CM15 H1 or retained-t
comparison. Those are explicit successors.
