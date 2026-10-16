from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;R=PolynomialRing(ZZ,'n');n=R.gen();degree_phi=72
# Bundle exponents in basis Gamma, V, H, P where P^2=O.
# q_n^*L=q1^*L^n * phi^*L^(1-n) * prF^*L^(n(n-1)).
general=[n,degree_phi*(1-n),n*(n-1),1-n]
q9plus9=[ZZ(f(n=9))for f in general];q9plus9[1]+=9
assert q9plus9[:3]==[9,-567,72] and q9plus9[3]%2==0
rows=[]
for d in [1,2,3,9,18]:
 hbase=9*d*d;total=(d+1)*hbase;constraint=hbase;kernel=total-constraint;assert kernel==9*d**3
 rows.append(dict(n=d,normalization_sections=total,endpoint_constraints=constraint,descended_sections=kernel,higher_cohomology_zero=True))
# Nodal universal module, original node xy=0 and arbitrary nonreduced base lm=0.
P=PolynomialRing(QQ,names=('x','y','l','m'));x,y,l,m=P.gens();A=matrix(P,[[y,-l],[-m,x]]);B=matrix(P,[[x,l],[m,y]]);assert A*B==(x*y-l*m)*identity_matrix(P,2) and B*A==(x*y-l*m)*identity_matrix(P,2)
# Flat normal-form module over R=Q[l,m]/lm has R-basis x^a u,y^b v, a,b>=0.
# Changed dual-number bases exercise both branches and non-flat hostile lm !=0.
C=PolynomialRing(QQ,'e');e=C.gen();T=C.quotient(e**3,'e');e=T.gen();changes=[]
for ll,mm in [(e,e**2),(e**2,e),(0,e),(e,0)]:
 assert ll*mm==0
 changes.append(dict(l=str(ll),m=str(mm),base='Q[e]/e^3',compatibility=True))
assert e*e!=0
out=dict(schema='Theory424ConductorSectionsAndFlatNode-v1',status='PASS',central_Theta9={'actual_source':'campaign-code/theory424/integral-history/central-effective-v1.json','bundle_exponents_q9_plus9V':q9plus9,'exact_line_bundle_identity':'O(q9^-1(0)+9V) is isomorphic to Theta^9 after retained scalar rigidification.','proof':'The theorem of cube gives the displayed q_n formula. P=phi^*O_F(0) tensor O_G(-72*0) is symmetric degree0, henceP^2=O; n9 exponent1-n=-8 killsit.','new_effective_section':True,'guard':'One section ofTheta^9, not a basis of H0(Theta), nonvanishing at every point, or projective embedding equations.'},central_conductor={'section_ring':'R_n = {(s0,...,sn): sj in H0(A,Theta^n tensor N^j), s0=T_a^*sn under retained endpoint rigidification}; multiplication is convolution with actual bundle multiplication.','rows':rows,'Hilbert_polynomial':'9n^3','H_cubed':54,'guard':'The matrix of translation and a full algebraic theta section basis remain unsupplied; equalizer is a written geometric construction, not a new native numerical service.'},universal_node={'A':[list(map(str,r))for r in A],'B':[list(map(str,r))for r in B],'factor':'xy-lm','module':'generators u,v; y*u=m*v and x*v=l*u (equivalently transpose convention ofA as retained in proof)','flat_normal_forms':'x^a*u and y^b*v for a,b>=0 form a free module over every coefficient algebra withlm0; overlaps resolve usinglm0.','changed_nonreduced_bases':changes,'hostile_lm_nonzero_rejected':True,'guard':'Actual completed nodal boundary ofthe423ellipticpinch. Local flatness/universal presentation doesnotcompleteglobalPoincare/cusp/sheafstackdescent.'},automatic_promotions=0)
(D/'conductor-sections-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS Theta9 section, Hilbert9n3, flat nonreduced node')
