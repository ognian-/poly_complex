from sage.all import *
import json,pathlib
P=pathlib.Path(__file__).parent
G=matrix(ZZ,[[3,3],[3,7]]);v=vector(ZZ,[42,-6]);assert list(G*v)==[108,84];M=matrix(ZZ,[[36,42],[0,-6]]);assert abs(M.det())==216
R=PolynomialRing(QQ,'u');u=R.gen();f=u*(1-u)*(1-2*u)*(1-3*u)*(1-4*u);assert f.discriminant()!=0
K=CyclotomicField(4);i=K.gen();c=1/(1-i);assert c==(1+i)/2 and c.norm()==1/2
# q-stability is checked in the degree convention stated in the proof.
q=[QQ(1)/4,-QQ(1)/4];assert all(0>x-QQ(1)/2 for x in q)
I=matrix(ZZ,[[1,0,0,0,0,0],[0,-1,0,-1,0,-1],[-1,0,0,0,1,0],[0,0,0,0,0,1],[1,0,1,0,0,0],[0,0,0,1,0,0]])
Omega=matrix(ZZ,6);Omega[0,1]=1;Omega[1,0]=-1;Omega[2,3]=-1;Omega[3,2]=1;Omega[4,5]=1;Omega[5,4]=-1;assert I*I==identity_matrix(6) and I.transpose()*Omega*I==-Omega
r=dict(moment_involution={'coordinate_order':['theta','xi','phi','t','psi','s'],'matrix':[list(map(int,v))for v in I.rows()],'square_identity':True,'anti_symplectic':True},cubic_inverse={'primitive_multiplier':-6,'ambient_multiplier':36,'scroll_pushforward':[42,-6],'scroll_pairings':list(map(int,G*v)),'image_matrix':[list(map(int,row))for row in M.rows()],'smith':list(map(int,M.smith_form()[0].diagonal())),'relative_index':216},ordered_cover={'multiplicity':6,'exceptional_polynomial':str(f),'discriminant':str(f.discriminant()),'genus':2,'H1_rank':4},centering={'order':4,'coefficient':str(c),'norm':str(c.norm()),'integral':False},separating_family={'q':list(map(str,q)),'multidegree':[0,0],'strict_stability':True,'Jacobian_base_map':'(id,0)','branch_swap':'(0,id)'},supported_open={'cotangent_rank':2,'H1_rank':3,'pi1':'F2 x Z','vertical_residues':[1,-1],'full_boundary_log_canonical_class':'pullback[P], nonzero'},automatic_promotions=0)
(P/'receiver-source-probes-v1.json').write_text(json.dumps(r,indent=2));print('PASS exactcubicinverse/index, genus2exceptional, order4centering andstability')
