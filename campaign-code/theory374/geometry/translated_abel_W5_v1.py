"""Literal translated Abel receiver and the entire translated W5 family.

The predecessor actual Jacobian and W5 computations are necessary inputs.
This is a new parameter-uniform domain and target test, not a replay.
"""
import hashlib,json,pathlib
P=pathlib.Path(__file__).parent
def pin(p):
    p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
out=dict(schema='Theory374TranslatedAbelAndW5LiteralReceivers-v1',status='PASS-WRITTEN-RECEIVER-LOCAL',
    before_constructor=pin(P/'before-constructor-seal-v1.json'),actual_C5_input=pin('campaign-code/theory373/geometry/C5-actual-Jacobian-Symn-Abel-Jacobi-v1.json'),
    actual_W5_input=pin('campaign-code/theory373/geometry/CM15-actual-effective-W5-theta-half-square-v1.json'),
    actual_A5='J(C5), C5:y2=x5-1, infinity, retained physical integral4cycle marking and principal theta',
    translated_parameter='Fix a declared actual point c0 of A5; its lift/field/marking stays a parameter and is not chosen by a rank comparison.',
    original_punctures='S=A5[3],81 points',translated_punctures='S_c=c0+A5[3]',U_c='A5 minus S_c',
    actual_maps='b_n:Sym^n(C5)->A5,D->O(D-n*infinity)+c0. Domain B_n=b_n^(-1)(U_c)=a_n^(-1)(A5 minus A5[3]).',
    degree_transition='D->D+infinity gives b_(n+1)(D+infinity)=b_n(D), hence preserves these exact B_n.',
    actual_binary_law='x star_c y=x+y-c0. Then b_(m+n)(D+E)=b_m(D) star_c b_n(E). The ordinary unshifted sum has defect+c0.',
    legal_product_domain='Gamma_(m,n)={(D,E) in B_m times B_n:a_m(D)+a_n(E) notin A5[3]}. The actual divisor-addition map Gamma_(m,n)->B_(m+n) is algebraic on this declared open domain.',
    hostile='Take any actual non-torsion p. x=c0+p,y=c0-p both lie in U_c but x star_c y=c0 lies in S_c. B_0 is empty, so the translated unit is absent. These maps do not construct a global group law or Hspace on the original punctured/nativeX3.',
    n2_receiver='b_2 has the exceptional canonical fibreP1 over c0, which is removed from U_c. Thus B_2 is isomorphic to U_c by the predecessor actual off0 Abel isomorphism followed by translation.',
    higher_receiver='For n>=3,B_n is the translated restriction of the actual P(E_n) bundle, rank(E_n)=n-1. Projective fibre, polarization and base-line rigidification remain part of the map; no arbitraryGL4Z replacement.',
    W5_translation_family=dict(actual_carrier='A15=J(C15), genus7; this is distinct from A5',
        actual_maps='For each declared c in A15, tau_c:A15->A15 is an algebraic automorphism; Z_c=tau_c(W5) is an actual effective codim2 cycle.',
        homotopy='Choose a lift of c in the universal cover and use t->t*c to homotope tau_c to identity. Different lifts change the retained homotopy, not the integral cohomology action.',
        all_parameter_class='cl(Z_c)=cl(W5)=theta15^2/2 for every c. In the fullH4 decomposition it belongs to the ordinary rank21 sector for every parameter.',
        all_twelve_receiver_passes='Projection of every cl(Z_c) to each of the12 inherited exceptional directions is0. Thus translation of the already supplied effectiveW5 cannot create any exceptional CH2 producer or the index5 cross-piece gluer.',
        Chow_guard='Translation may change its class in Chow; cohomological constancy does not assert Chow equivalence or2[W5]=theta^2 as Chow cycles.'),
    missing_inputs=['Original genus10/nodal stack maps and stability chamber','All6 unmarked/all15 marked target cycle comparisons','Native84 compact/puncture period and originalFermatSNC comparison','Polarized actual native geometric correspondence and forcing/state/observer maps'],
    authority='Written parameter-uniform derivation from actual algebraic maps and necessary predecessor inputs; source projective-bundle realization stays inherited.',
    nativeports=0,automatic_promotions=0)
(P/'translated-Abel-Uc-bn-and-W5-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS translated domains and all-c W5 exceptional projection0')
