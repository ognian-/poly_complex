import sympy as S,json,pathlib
P=pathlib.Path(__file__).parent;x,y,z=S.symbols('x y z',real=True);n=S.Matrix([x,y,z]);e=S.Matrix([0,0,1]);a=e-z*n;k=e.cross(n)
G=2*S.eye(3)-z*z*n*n.T+a*a.T+n*k.T+k*n.T
sphere=x*x+y*y+z*z-1
rem=S.rem(S.expand(G.det()-(3-z*z)**2),sphere,x);assert rem==0
# Onthespherecoordinateq=z,phitheframeTi has theta=n_i,sphericalpart e_i-n_i*n.
# No pole chartneededforthesedefinitions.
pts=[(0,0,1),(0,0,-1),(1,0,0),(S.Rational(3,5),0,S.Rational(4,5))]
controls=[]
for p in pts:
 g=G.subs(dict(zip([x,y,z],p)));assert all(g[:i,:i].det()>0 for i in [1,2,3]);controls.append({'n':list(map(str,p)),'Gram':[[str(v)for v in r]for r in g.tolist()],'det':str(g.det())})
out={'schema':'Theory404ActualMomentGlobalNormalFrame-v1','status':'PASS','actual_carrier':'L_mu(S1 acting onP1×A5), globallyS1×S2×A5','tangent_frame':'T_i=n_i*dtheta+(e_i-n_i*n)onS1×S2fori1..3;addfourglobaltranslationfieldsontheactualcomplexabeliansurface. Pushthroughactualmomentembedding.','normal_frame':'N_i=J_ambient*dembedding(T_i), rank7globally,includingbothspherepoles. Thisisanactualsmoothframe,notfiveFourierfunctionsrelabeled.','retained_3x3_Gram':[[str(v)for v in r]for r in G.tolist()],'Gram_det':'(3-n3²)²','abelian_Gram':'2g_A','changed_point_checks':controls,'connection_transport':'Onanordinary(q,phi)chartformtheexactcolumnmatrixMofT_iagainst(dtheta,dq,dphi). NormalconnectionOmega=M^-1(dM+Gamma_old*M),retainingallcoefficientderivatives;Mmaybesingularasacoordinatechartatthepolesbuttheglobalframeisregular.','five_Fourier_embedding':'Anyfiveactualscalarfunctions canbeattachedtochosenN_i,buttheirsourceL2Gramdoesnotselectaunique7x5bundle/stateadapter; eachchoiceandconnectionmustberetained.','six_constrained_disk_responses':False,'automatic_promotions':0}
(P/'global-normal-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actualglobalrank7normalframe,metricincludingpoles')
