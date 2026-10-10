"""New receiver-local sheaf/Rees/coefficient/ordered-tensor guard constructions."""
import hashlib,json,pathlib
from sage.all import *
P=pathlib.Path(__file__).parent
def pin(p):
    p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def mat(M):return [[int(x)for x in r]for r in M]
# Divisorial valuation on the second blowup at tangent y=x versus first blowup.
R=PolynomialRing(QQ,['s','t']);s,t=R.gens();Q=PolynomialRing(QQ,['x','y']);x,y=Q.gens()
first=Q.hom([s,s*t],R);second=Q.hom([s,s+s*s*t],R)
def order(f):return min(int(e[0])for e,c in f.dict().items()if c)
valuation_rows=[]
for f in[x,y,y-x,x*x+y*y, x*y]:
    valuation_rows.append(dict(f=str(f),first_blowup=order(first(f)),second_blowup_y_equals_x=order(second(f))))
assert valuation_rows[0]['first_blowup']==valuation_rows[0]['second_blowup_y_equals_x']==1
assert valuation_rows[1]['first_blowup']==valuation_rows[1]['second_blowup_y_equals_x']==1
assert valuation_rows[2]['first_blowup']==1 and valuation_rows[2]['second_blowup_y_equals_x']==2
# Exact ordered Clifford operators. Neither a rank nor a nonzero map fixes a tensor.
L1=matrix(ZZ,[[0,1,0,0],[1,0,0,0],[0,0,0,1],[0,0,1,0]])
L2=matrix(ZZ,[[0,0,1,0],[0,0,0,-1],[1,0,0,0],[0,-1,0,0]])
I=identity_matrix(ZZ,4)
assert L1*L1==I and L2*L2==I and L1*L2==-L2*L1 and L1!=L2
K=GF(4,'w');w=K.gen();assert w**3==1 and w!=1 and w*w!=w
assert 2%3!=0 and 2*2%3==1
out=dict(schema='Theory374GeometryLiteralReceiverGuardConstructions-v1',status='PASS-EXACT-AND-WRITTEN-SOURCE-RECONSTRUCTION',
    before_constructor=pin(P/'before-constructor-seal-v1.json'),
    nodal_sheaf=dict(source=pin('../poly-assist/sources/arxiv/2610.01829/source/CohomologyJbar2_v2.tex'),spans=[[473,499],[502,518]],
        actual_family='S=P1_Q. C_i=(E:y2=x3-x) times S, smooth node sections0_E. Glue these sections to form a constant connected separating-node genus2 family.',
        stability='Chosen fine polarization q1=q2=-1/2, total Euler characteristic-1. On each proper component the degree0 restriction has chi0>q_i; general stability excludes equality. Stability convention chi(I_Y)>q_Y retained.',
        actual_sheaf_inputs='I1=O_C1 tensor pi1^*O_S(1), I2=O_C2 tensor pi2^*O_S(2). Each fiber restriction degree0 is stable.',
        gluing_falsifier='Node fibres O_S(1),O_S(2) are not isomorphic. A would-be everywhere-invertible gluing section of O_S(1) has a zero. Unrigidified naive product cannot glue these inputs by a base-independent identity.',
        actual_normalization='Ihat_i=I_i tensor pi_i^*(p_i^*I_i)^(-1)=O_Ci. Then I=ker(nu_*(Ihat1 directsum Ihat2) -> j_*O_S), map(f1,f2)=f1(p1)-f2(p2).',
        local_node_module='Over O_S[u,v]/(uv), pairs(f(u),g(v)) with f(0)=g(0) identify with the free rank1 local ring. Hence the glued sheaf is locally free at the node and its Euler characteristic is0+0-1=-1.',
        reverse_maps='Restrict I to the two branches and normalize along p_i. They recover Ihat_i. Re-gluing an already rigidified I recovers it via the actual node exact sequence.',
        retained_automorphism='Two identical components have S2 exchanging factors; the unique separating edge is preserved. Work on the labelled cover before taking invariants. Different graph edge or stability chamber requires its own induced data.',
        genus10_guard='This actual genus2 pilot supplies no genus10 target pairing or all6 unmarked/all15 marked same-stack CH2 classes. Products of ranks or Hodge–Euler polynomials cannot replace these maps.',
        authority='Written independently reconstructed pilot with source compactified-Jacobian representability/stability imports; not full universal-stack cycle theorem.'),
    oriented_Rees=dict(source=pin('../poly-assist/sources/arxiv/2609.22737v1/source/KV-affineCY.tex'),spans=[[1091,1117],[1143,1272],[1290,1312],[1355,1392],[1410,1512]],
        all_function_valuation_probe=valuation_rows,hostile='The proposed oriented inequality v_second<=v_first passes x,y and fails y-x. A generator-only check cannot implement the source forall f in O(U) criterion.',
        actual_multigraded_family='A=Q[x,y]. Extended monomial multi-Rees for weights x:(1,0,1), y:(0,1,1) is Q[s,t,r,X=x/(sr),Y=y/(tr)] subset A[s^+-1,t^+-1,r^+-1]. It is a polynomial algebra Q[s,t,r,X,Y] since the substituted monomials are algebraically independent.',
        flatness='Free polynomial algebra over Q[s,t,r] is flat. Its central fibre is Q[X,Y], integral and smooth. The actual maps are x=srX,y=trY; parameter multiplicities and orientation are retained.',
        boundary='Separate proper source-guard model: X=(P1)^2,D=all four toric divisors,Delta=D/2. Then K_X+D=0, (X,Delta) is klt and -(K_X+Delta)=D/2 is ample with full boundary support. The source common open is(Gm)^2. The displayed A2 Rees family is an affine chart calculation, not a global multi-degeneration of this proper triple.',
        dependent_weight_hostile='Weight(1,1) is the sum of the two weight vectors but the corresponding valuation is not the pointwise sum on functions: v_10(x+y)=v_01(x+y)=0 while v_11(x+y)=1.',
        residual='This chart supplies no arbitrary nonmonomial valuations, proper global three-parameter model, excess exceptional cycle specialization, all nearby monodromy/weight maps or non-isotrivial source comparison.'),
    characteristic_two_coefficients=dict(actual_branch_ring='Z2[w,pi]/(w2+w+1,pi^e-2(u+v*pi)), residue GF4',
        residue_unit_generator='w has exact order3 and Frobenius sends w to w^2. K1^M(GF4)/3=GF4^*/(GF4^*)^3 is Z/3; induced Frobenius is multiplication2, invertible of order2.',
        de_Rham='Omega^1_GF4/F2=0 because GF4 is finite separable. Thus mod2/deRham zero is not vanishing of the mod3 Milnor receiver.',
        actual_values=[str(w),str(w*w),str(w**3)],scope='This is the actual new branch residue field; no integral Witt/Milnor higher comparison or arbitrary native Cartier/Frobenius map is asserted.'),
    ordered_KS_guard=dict(basis=['1','e1','e2','e1e2'],q='diag(1,1)',left_e1=mat(L1),left_e2=mat(L2),
        exact_comparison='Both left operators square toI and have rank4; their ordered entries differ and their products anticommute. Equal rank/nonzero evaluation does not identify a prescribed ordered KS tensor.',
        normalization='q(e_i,e_i)=1 permits a receiver-local inverse. With isotropic w over an extension q(w,w)=0, the left square is0 and this inverse is invalid.',
        residual='This explicit Cl2 guard is not the prescribed Kuga–Satake correspondence. Actual algebraic initial map, target quadratic space, polarization/twist, ordered contractions and every target coefficient are required.'),
    double_cover_parity=dict(source=pin('../poly-assist/sources/arxiv/2609.35157/source/main.tex'),spans=[[160,169]],
        actual_odd_chart='OverQ blow up the origin of A2 in z2=x3+y3. In the chart x=s,y=su, z=szprime gives zprime2=s(1+u3). The exceptional divisor s=0 belongs to the normalized branch divisor, multiplicity3 mod2=1.',
        actual_even_chart='For z2=x4+y4 the same chart and z=s2zprime give zprime2=1+u4. Multiplicity4 mod2=0 excludes the exceptional branch divisor.',
        retained_intersections='Strict transform factors1+u3 or1+u4 meet the exceptional divisor at distinct characteristiczero geometric points. The odd case has crossing branch components and still needs the chosen subsequent resolutions.',
        residual='These actual local covers do not supply the original CM7 semistable model, global central cycle lift or all ordered excess components.'),
    nilpotent_map=dict(source=pin('../poly-assist/sources/arxiv/2609.30586v1/source/arxiv_v1.tex'),spans=[[1114,1152]],
        actual_receiver='R=F2[lambda]/lambda2, alpha2=Spec R[x]/x2 with primitive Hopf coordinate x.',
        actual_map='x maps to lambda*x. It is an R-linear Hopf algebra endomorphism because(lambda*x)^2=0 and Delta(lambda*x)=lambda*x tensor1+1tensorlambda*x.',
        nonzero_witness='In the F2 basis1,lambda,x,lambda*x, the image of x is the nonzero fourth basis vector; its square as an endomorphism is0.',
        source_guard='The pinned source explains why the ordinary cokernel Cartier realization loses this nilpotent map. Reproducing that statement as an actual derived target comparison requires the source formal-Lie resolution and left/opposite Cartier conventions.',
        residual='Neither a characteristiczero CM matrix nor the residue GF4 field has this nonreduced alpha2 receiver; original full integral/native derived maps remain unsupplied.'),
    character_centering=dict(source=pin('../poly-assist/sources/arxiv/2609.17506v1/source/Singular-hitting-measure.tex'),spans=[[455,593]],
        actual_parameters='Genus2 group<a1,b1,a2,b2|[a1,b1][a2,b2]=1>. Take chi(a1)=zeta3 and other generators1. The actual chi-cocycle has s(a1)=1 and the other three values0; each commutator has cocycle0, so the relation is satisfied. mu is uniform on all8 generators and inverses, genuinely generating with finite first word moment.',
        exact_generating_probe='s(a1_inverse)=-zeta3_inverse=-zeta3^2. E_mu chi=(zeta3+zeta3^2+6)/8=5/8 and E_mu s=(1-zeta3^2)/8. The source centering correction is(E_mu s)/(1-E_mu chi)=(1-zeta3^2)/3.',
        integral_falsifier='Norm_Q(zeta3)/Q(1-zeta3^2)=3, so the correction norm is1/3. An algebraic integer has integer norm; the correction is outsideZ[zeta3]. The full source generation/nontrivial-character guards hold and integrality still fails.',
        residual='Finite order character/finite cover does not give an integral harmonic-Laurent target correspondence or an algebraic standing-target divisor map.'),
    ruled_relative_spin=dict(source=pin('../poly-assist/sources/arxiv/2609.12033/source/main.tex'),spans=[[216,218],[450,454]],
        actual_carrier='Y=P(O_E directsum L) over ellipticE with degreeL=1, the original compact ruled carrier; retain actual positive Kahler profile and zero flat twist.',
        computation='c1(TY)=2xi-pi^*c1(L) (up to the retained lines/quotients convention), so w2(Y)=pi^*c1(L) mod2, nonzero by pullback to the retained degree1 section.',
        actual_relative_background='Moment graphL=S1 timesY has w2(TL)=prY^*w2(Y). In the signed product(T*S1)^- timesY^- timesY, background b=pr_firstY^*w2(Y) restricts to this exact class; a relative-spin lift can therefore be chosen.',
        source_guard='The invoked source theorem assumes closed spinY. A relative-spin background does not prove that theorem for this nonspinY. Inversion exchanges the two ambient Y backgrounds; their restrictions agree because the Hamiltonian action is homotopic toidentity, while full brane/Nielsen coherence remains a separate choice.',
        residual='No b=0 bounding cochain, disk count, product/Kunneth, quilt continuation or original forcing/response object follows from this relative-spin existence.'),
    signature_and_metric=dict(actual_example='The normal graph embedding x->(x,x^2) pulls Euclidean metric to(1+4x^2)dx2; duplicate output x->(x,x^2,x^2) pulls it to(1+8x^2)dx2.',
        exact_receiver_probe='Atx=1 their metric coefficients are5and9 and volume densities sqrt5and3. The declared embedding of one graph into the other is not an isometry, although both encode the same coordinate polynomial.',
        residual='A prior, normalization volume, declared metric, chart transition and native object map must be supplied before original Gamma/RDIC/heat or higher-variety comparison. No standard/transported complex structure is silently identified.'),
    automatic_promotions=0,nativeports=0)
(P/'receiver-local-guards-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS',len(valuation_rows),'ordered matrices, actual node and Rees derivations')
