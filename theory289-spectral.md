# Theory289 — an augmentation anchor recovers short words and unknown scale

Fix the parent F₂ coordinates and L=4−x−x⁻¹−y−y⁻¹. Let
B=[[L,cαw],[0,L]], Δ=B*B, c>0, |α|=1 and |w|≤R. Observe all
coefficients A′ᵥ=V*AᵥV in the ball B(R+1), where V is an unknown CONSTANT
scalar unitary. Write dᵥ=[L²]ᵥ and fᵥ=[Lw]ᵥ. Then

    Aᵥ=dᵥI + [[0,cαfᵥ],[c conjugate(α)fᵥ⁻¹,c² 1ᵥ₌ₑ]].

The residual coefficient support is contained in B(R+1). Augmentation of
L is zero, hence both sums of f are zero. Consequently

    S=Σᵥ(A′ᵥ−dᵥI)=c²P,   P=V*diag(0,1)V.

Thus c²=tr S and P=S/tr S are recovered without knowing w, c, α or V.
Also c²=tr A′ₑ−40, providing a second scale observer. For every v in B(R),
INCLUDING e, ||(I−P)A′ᵥP||=c|fᵥ|. This has a unique peak 4c at w and
four neighbors of height c on the full coefficient ball B(R+1); the
candidate-ball restriction may omit some neighbors but retains the unique
peak. The result includes w=e and all one-letter
words, precisely where the parent identity-coefficient projector failed.

This is a proved receiver-local reconstruction, not a universal inverse
spectral theorem. Its cost is the larger full-support address ball B(R+1),
of size m=2·3^(R+1)−1. A missing address invalidates the augmentation
argument. A variable/group-valued frame is not allowed. The parent's exact
diagonal gauge still proves phase unidentifiability.

## Noise and an observable scale gate

Assume every addressed matrix has operator-norm error ≤ε. Hermitianize
the summed anchor; its error is ≤η=mε. If η<c²/2, its upper eigenspace
projector P̃ satisfies ||P̃−P||≤δ=η/(c²−η). One elementary proof projects
the top eigenvector equation to ker P: its eigenvalue is at least c²−η,
so its transverse component is at most η/(c²−η).

For all coefficients including e the score error is at most

    ε+(8c+c²)δ.

Indeed the off-diagonal residual has norm at most 4c and changing either
projector costs at most 4cδ. The diagonal term c²P at e costs ≤c²δ;
scalar dᵥI is killed exactly by any orthogonal cross-block. If the displayed
bound is <3c/2 the unique maximum is unchanged.

This can be checked without knowing c: t=tr(sym Ãₑ)−40 obeys |t−c²|≤2ε.
Put l=t−2ε>0, u=t+2ε. It suffices that η<l/2 and

    ε+(8√u+u)η/(l−η) < (3/2)√l.

The scale estimate √t has error ≤2ε/(√t+√l). Parent finite-response
differentiation can supply ε, but a bound on ||Δ|| there requires a declared
upper scale prior; the recovered scale is not a circular prior for that
upstream estimate. k response times require 4km scalar complex entries.

## Evidence and limits

[Exact companion](theory289-spectral.json) evaluates all words of length≤2
plus two length-three words under two nonintegral scales and two phase/frame
pairs, independently recovering word and scale. Zero scale and incomplete
addresses reject. These finite checks illustrate the argument, not replace
it. No improvement in atlas ranking or infinite-dimensional frame recovery
is claimed. automatic_promotions=0.
