# Theory339 — arbitrary-parameter ordinary splitting and a native shear obstruction

Parent closure0bf3b5e4c062cf6dea2a504aee0be67dadee5f11; questions frozen
at96fd22705; fresh blind packet c3dd0334815551377e8fb933102b352ec9266a6cf1f8f3cdb57cea1842b86744.
Keep A=k[[x]], K=k((x)), D=direct-sum_j K/A and the declared global-discrete
and coordinate-discrete subspace topologies. This is ordinary module
mathematics, not a topological quotient or a solid/derived comparison.

## 1. The defined section comparison splits abstractly for every parameter space

For **any topological T**, define Xu=C(T,D_u), Xw=C(T,D_w),
Wu=C(T,W_u), Ww=C(T,W_w), W=direct-sum_r D, and

    Hu=Xu^N/(Wu+Delta Xu), Hw=Xw^N/(Ww+Delta Xw).

Continuous maps into W have pointwise finite outer support. There is an
ordinary A-linear comparison F:Hu->Hw. Unlike the compact case, do not
identify Wu with the direct sum of the Xu; its sections may have locally
varying unbounded support. We assert a theorem of these defined section
quotients, not a new identification with noncompact unbounded tower cohomology.

The copywise negative-Laurent shift R_x of338 is k-linear and continuous on
both target topologies. It preserves Wu, Ww, Xu, Xw and their diagonals,
irrespective of compactness, and therefore descends to both quotients. As
in338, x R_x=Id and F R_x=R_x F. Thus any v in kerF has a preimage R_x v
**inside the same kernel**. Multiplication by a unit and its inverse also
preserve that kernel and the section topologies. Every nonzero a=x^n u
therefore divides elements of Hu, Hw, kerF and ImF. These are divisible
ordinary A-modules; the already proved principal-ideal Baer/Zorn argument
makes kerF and ImF injective. Both image exact sequences split. Consequently

    Hu ≅ kerF ⊕ ImF, Hw ≅ ImF ⊕ cokerF, F(k,i)=(i,0)

for every topological T, and the bounded two-term complex is abstractly
homotopy equivalent to kerF[0] ⊕ cokerF[1]. Empty T gives the zero case.
No compact kernel decomposition, uniform finite support, surjectivity or
continuous choice was used. This extends338's compact conclusion by its
alternate direct-kernel proof, not by changing old evidence.

For infinite discrete T all maps to either underlying target set are
continuous. Hence Xu=Xw and Wu=Ww as sets/modules; F is the identity
under the evident identifications. This case has a native unique inverse.
Yet the section w_r(n)=d if r=n and0 otherwise lies in Wu and has no
global finite outer bound. Thus Wu=direct-sum_r Xu is **false** here.
This is the exact control preventing misuse of the compact classification.
The known general compact non-surjectivity example is unchanged.

## 2. The space of sections and its exact shear action

For any split short exact sequence0->M --i--> E --F--> B->0,
ordinary A-linear sections of F form a torsor for Hom_A(B,M). Indeed the
difference of two sections has image in kerF=i(M), so uniquely equals i h;
conversely s+i h is again a section. No selected zero point is inherent.

For h:B->M put N_h=i h F and S_h=Id_E+N_h. Since F i=0,
N_h N_g=0. Therefore S_h S_g=S_(h+g) and S_h^-1=S_(-h).
Each S_h fixes i(M) pointwise and leaves F unchanged, but sends every
section s to s+i h. If h!=0, no section is invariant under S_h. This
is a genuine extension-automorphism obstruction, not a sampled failure of
an implementation and not a claim about a narrower geometric functor.

## 3. Nonzero shears exist in the actual omega+1 comparison

Retain the actual compact T=N union{infinity}, where333 proved F onto.
Define j_alt:D->Hw by constant sections with outer rows0,d,0,d,... .
It is A-linear and injective: evaluating a relation Ww+Delta(Xw) at any
point would force that alternating row family eventually constant. For
d!=0 this is impossible. D is divisible/injective by copywise Laurent
division. Extend Id_D across j_alt to an abstract A-linear retraction
p:Hw->D; this uses Baer/Zorn, not a chosen continuous map.

Define j_esc:D->kerF using the actual family
y_r(n)=d if n=r, y_r(infinity)=0, all in the same inner copies. Every row
is globally discrete-continuous. Every fixed outer/inner coordinate is
continuous at infinity, each point has at most one nonzero outer row, so
y is a Ww-section and F[y]=0. Its class in Hu is nonzero for d!=0:
any uniform denominator has globally bounded outer support by compactness,
and eventual zero rows force any diagonal term to be0. Thus j_esc is
A-linear and injective. This uses the necessary333 infinite support proof;
finite truncations of y all vanish and cannot establish injectivity.

Now h=j_esc p:Hw->kerF is nonzero, since h j_alt=j_esc. The shears above
are actual ordinary automorphisms of Hu preserving its native comparison
F and fixing its kernel pointwise. **There is no section invariant under
all these ordinary extension automorphisms.** An abstract split therefore
cannot be called canonical in that category. This does not exclude a
chosen section after extra structure, a continuous section under a new
topology, or naturality restricted to a smaller explicitly specified class.

Replacing h by j_esc a p for a in A gives additive shears. On the embedded
principal parts, h_a j_alt(d)=j_esc(a d), so the action is exactly
computable there despite the unspecified retraction on the rest of Hw.
The finite receiver computes this named restriction, not the global p or s.
If a d=0 the selected class does not move; zero observation on one class
is not absence of all shears.

For an exact finite coefficient control use D_B=x^-B A/A in one inner
copy. It is cyclic with generator x^-B and annihilator(x^B), hence every
A-linear endomorphism is multiplication by a unique a modulo x^B.
Consequently End_A(D_B) has k-dimension B and cardinality ell^B, whereas
all k-linear endomorphisms have dimension B^2 and cardinality ell^(B^2).
For B=2 in the basis(x^-1,x^-2), x has matrix[[0,1],[0,0]], and commuting
matrices are precisely[[a0,a1],[0,a0]]. The nine F_3 shears are therefore
not the81 arbitrary field-linear maps. The induced four-by-four shear on
D_2 ⊕ D_2 is[[Id,a],[0,Id]]. This is a chosen finite principal-part
restriction, not a finite truncation proof of the infinite nonzero class.

## 4. Executable boundary and next frontier

The literal companion records the written arbitrary-T existence theorem,
computes finite addressed principal-part shear restrictions and inverse/
composition laws, and supplies the actual infinite-discrete support control.
It never manufactures the global Baer retraction or comparison section.
Canonical/continuous/solid casts, finite-support truncation used as an
infinite injectivity proof, and general compact onto casts are rejected.

The next frontier is the category of **augmented splitting data**: specify
which coefficient/address maps preserve the extra chosen retractions and
quantify their Hom-valued descent residuals. This could yield useful natural
subreceivers without pretending that the automorphism obstruction vanished.
Noncompact tower/cohomology or solid realization requires separate native data.
