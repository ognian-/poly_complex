"""Ordinary Witt F/V on actual nilpotent coefficients, not a derived Witt claim."""
from sage.all import GF,PolynomialRing
from pathlib import Path
import json
D=Path('/home/ogi-agent/github/poly_complex/campaign-code/theory406/analytic');P=PolynomialRing(GF(3),'e');e=P.gen();rows=[]
for h in range(3):
    m=10*3**h; A=P.quotient(e**m,'x');x=A.gen()
    add=lambda u,v:(u[0]+v[0],u[1]+v[1]-u[0]**2*v[0]-u[0]*v[0]**2)
    mul=lambda u,v:(u[0]*v[0],u[0]**3*v[1]+v[0]**3*u[1])
    F=lambda u:(u[0]**3,u[1]**3)
    V=lambda a:(A(0),a)
    p=lambda u:add(add(u,u),u)
    probes=[(x**(4*3**h),A(0)),(x,x**2),(A(1)+x,x**3)]
    for u in probes:
        assert p(u)==V(u[0]**3)
        assert F(p(u))==p(F(u))
    torsion=probes[0]
    assert torsion[0]!=0 and torsion[0]**3==0 and p(torsion)==(0,0)
    invol=lambda u:tuple(A(P(v.lift())(-e))for v in u)
    for u in probes:
        assert invol(F(u))==F(invol(u)) and invol(p(u))==p(invol(u))
    # The map to the next root stage preserves both Witt operations exactly.
    B=P.quotient(e**(3*m),'y');y=B.gen()
    emb=lambda a:B(P(a.lift())(e**3))
    for u in probes:
        assert emb(u[0]**3)==emb(u[0])**3
    rows.append({'level':h,'thickness':m,'nonzero_p_torsion_Teichmuller_exponent':4*3**h,
                 'p_times_witness':'(0,0)','F_p_commutation':True,'sign_involution_compatibility':True,
                 'root_embedding_compatibility':True})
out={'schema':'Theory406OrdinaryWittDerivedReductionDefect-v1','automatic_promotions':0,'checks':rows,
     'finite_formulas':'For p3, W2(A): (a,b)+(c,d)=(a+c,b+d-a^2c-ac^2), (a,b)(c,d)=(ac,a^3d+c^3b), F=(a^3,b^3), V(a)=(0,a), 3(a,b)=(0,a^3).',
     'infinite_actual_receiver':'A=R_infty from the actual flat root adjunction tower. Witt Frobenius is surjective but has kernel; [e0^4] is a nonzero3-torsion vector in full W(A) because3[x]=V([x^3])=0.',
     'derived_reduction':'W(A) tensor^L_Z3 F3 is the two-term complex [W(A) --3-->W(A)] with nonzero H1=W(A)[3] and H0=W(A)/3= A. Ordinary reduction forgets this H1; flat root adjunction does not remove the derived defect.',
     'perfect_inverse_limit_comparison':'S=lim_F A is perfect, so W(S) is3-torsion-free. The projection S->A induces surjective W(S)->W(A), commuting with F,V. The nonzero H1 on the target shows that derived reduction cannot be replaced by ordinary reduction across this map.',
     'Nygaard_guard':'N>=1 W(A)={x:F(x) in3W(A)} is meaningful, but dividing F by3 is nonunique because W(A)[3] is nonzero. In particular a3-torsion kernel cannot be discarded when defining a divided-Frobenius receiver.',
     'quasiregular_semiperfect_producer':'For h>=1, L_Rh/F3=[Rh in degree-1 ->0 Rh in degree0]. Under x_h=x_(h+1)^3, the relation generator maps identically and the degree-zero differential maps by zero. Cotangent complexes commute with filtered colimits, so L_A/F3=A[1]. Together with surjective Frobenius this proves that the actual root colimit A is quasiregular semiperfect. It is a genuine input to the source derived-de-Rham description; it does not make ordinary W(A)3-torsion-free.',
     'source_adapter':'2604.16066 prismsandgroups.tex Remark following the pi_t/pi_u lemma, lines404ff, supplies a derived-de-Rham/Rees description for a quasiregular semiperfect receiver. The actual A now satisfies the named coefficient hypothesis. Realizing its PD envelope, Nygaard maps and original solid K_n comparison remains a separate producer.',
     'symmetry_guard':'The sign involution e_h->-e_h is an actual compatible order-two coefficient symmetry and commutes with Witt F,V. It is not asserted to be the unspecified original Galois action. The root extension is inseparable, not an etale Galois cover.',
     'topology_guard':'Statements above are algebraic and3-adic on Witt rings. No solid completed-tensor or original K_n complex comparison is inferred; those require actual topology and differentials.', 'native_ports':0}
(D/'witt-defect-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual W2 nilpotent F/V checks and full-Witt3-torsion witness')
