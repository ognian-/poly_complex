from sage.all import *
from pathlib import Path
import importlib.util,json
D=Path(__file__).parent;B=matrix(QQ,json.load(open('campaign-code/theory415/integral-history/actual-graph-bidomain-v1.json'))['bidomain_matrix'])
spec=importlib.util.spec_from_file_location('q','campaign-code/theory416/analytic/quantum_haar_v1.py');mod=importlib.util.module_from_spec(spec);spec.loader.exec_module(mod);pi,G,_,_=mod.head();K=G.base_ring();P=PolynomialRing(K,'x');x=P.gen();f=P(B.charpoly());g=P(G.charpoly())
c=QQ(264)/185;h=f.gcd(c**81*g(x/c));assert h.degree()>=3
V=(B-QQ(132)/37*identity_matrix(QQ,81)).right_kernel().basis();W=(G-QQ(5)/2*identity_matrix(K,81)).left_kernel().basis();v=vector(K,V[0]);w=vector(K,W[0]);H=v.column()*w.row();assert B.change_ring(K)*H==c*H*G
J0=matrix(K,81,lambda i,j:pi[j]);assert H*vector(K,[1]*81)==0
eps=QQ(1)
while not all(J0[i,j]+eps*H[i,j]>0 for i in range(81)for j in range(81)):eps/=2
J=J0+eps*H;assert B.change_ring(K)*J==c*J*G and J*vector(K,[1]*81)==vector(K,[1]*81)
uniform=vector(K,[QQ(1)/81]*81);assert uniform*J==pi
assert J.rank()==2
maxmult=max(m for p,m in f.factor()if p!=x);assert maxmult==8
out={'schema':'Theory418ClockRescalingPartial-v1','status':'PASS','receiver':'same actual originalB81 and unequalPF G81','scale':str(c),'characteristic_gcd':str(h),'rank':J.rank(),'epsilon':str(eps),'strictly_positive_unital_state_preserving':True,'intertwining_equation':'B J=(264/185) J G','nonconstant':True,'witness_v':list(map(str,v)),'witness_w':list(map(str,w)),'uniform_to_pi':True,'all_scale_injective_obstruction':'For c>0, G has nonzero5/2 eigenspace of dimension77. B has maximum nonzero eigenvalue multiplicity8. Any intertwiner restricts its image into the c5/2 eigenspace ofB, hence loses at least69 dimensions and cannot be injective.','actual_maximum_B_nonzero_multiplicity':maxmult,'remaining':['nonlinear or changedgenerator fullinformation comparison','original cable energydomain map','one physicalclock','thisrank2map retains only one nonconstant statistic'],'automatic_promotions':0,'native_composable':False}
(D/'clock-rescaling-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS positive rank2 rescaled intertwiner; allscale injectivity obstruction')
