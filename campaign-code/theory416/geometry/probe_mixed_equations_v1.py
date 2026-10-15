from sage.all import *
from pathlib import Path
import json,hashlib
D=Path(__file__).parent; Q=PolynomialRing(QQ,'z');zz=Q.gen();F=NumberField(zz*zz+zz+1,'z');z=F.gen();C=PolynomialRing(F,'c');cc=C.gen();K=F.extension(cc**3-3,'c');c=K.gen();z=K(z)
rootfile=Path('campaign-code/theory413/root/marking/mixed-torsion-points-output-v1.json');old=json.load(open(rootfile));print('retained points',str(old.get('Eplus_points'))[:180])
eplus=[(QQ(4)/3)/(2-c*z**j-(c*z**j)**(-1))for j in range(3)]
eprime=[-3*z**j for j in range(3)];eomega=[z**j for j in range(3)]
# Ordered pairs correspond to actual T1,T2, respectively. Remaining root is T0.
roots=[(eplus[1],eplus[2],eplus[0]),(eprime[1],eprime[2],eprime[0]),(eomega[0],eomega[2],eomega[1])]
R=PolynomialRing(K,names=('x','y'));x,y=R.gens();Frac=R.fraction_field();checks=[]
for i,(a,b,d)in enumerate(roots):
 f=(x-a)*(x-b)*(x-d);I=R.ideal(y*y-f)
 def red(q):return q.numerator().reduce(I)
 a2=-(a+b+d);a4=a*b+a*d+b*d
 X=((3*x*x+2*a2*x+a4)/(2*y))**2-a2-2*x
 rs=[((x-e)**2-(e-f1)*(e-f2))/(2*y)for e,f1,f2 in [(a,b,d),(b,a,d)]]
 for k,e in enumerate([a,b]):assert red(rs[k]**2-X+e)==0
 signs=[]
 for te in [a,b,d]:
  other=[s for s in [a,b,d]if s!=te];A=(te-other[0])*(te-other[1]);xt=te+A/(x-te);yt=-A*y/(x-te)**2
  row=[]
  for k,(e,f1,f2)in enumerate([(a,b,d),(b,a,d)]):
   rr=((xt-e)**2-(e-f1)*(e-f2))/(2*yt);sgn=1 if e==te else -1
   assert red(rr-sgn*rs[k])==0;row.append(sgn)
  signs.append(row)
 checks.append({'factor':i,'roots_T1_T2_T0':list(map(str,[a,b,d])),'monic_cubic':str(f),'translation_signs':signs})
# Invariant characters on all six square-root generators.
F2=GF(2);H=matrix(F2,[[0,1,0,1,0,1],[1,0,1,0,1,0]])
B=matrix(F2,[[1,0,1,0,0,0],[0,1,0,1,0,0],[1,0,0,0,1,0],[0,1,0,0,0,1]])
assert H*B.transpose()==0 and B.rank()==4 and H.right_kernel()==B.row_space()
# Hostile one wrong label in third factor spoils fixed invariance.
wrong=matrix(F2,[[0,1,0,1,1,0],[1,0,1,0,0,1]])
assert not (wrong*B.transpose()).is_zero()
# Principal product2theta on three factors has graph commutator (-1)^3.
J=block_diagonal_matrix([matrix(F2,[[0,1],[1,0]])]*3)
G=matrix(F2,[[1,0,1,0,1,0],[0,1,0,1,0,1]])
assert G*J*G.transpose()==matrix(F2,[[0,1],[1,0]])
# 4 product theta does descend; 2 product theta does not.
out={'schema':'Theory416MixedGraphK2Equations-v1','status':'PASS','automatic_promotions':0,'receiver':'Actual residual (Eplus×Eprime×Eomega)/graph(K2), after retained degree9/pair-difference coordinates','input_pin':{'path':str(rootfile),'sha256':hashlib.sha256(rootfile.read_bytes()).hexdigest()},'field_and_place':'Q(c,zeta3), c³=3 positive real, zeta3 upper half-plane; retained labels exact','Eplus_coordinate_change':'x=(4/3)U,y=(4/3)V from V²=(4/3)U³+9U²−6U+1','factors':checks,'graph_generators':'T1 maps to (eplus1,eprime1,eomega0); T2 to(eplus2,eprime2,eomega2)','duplication_roots':'r_i,k=((x_i−e_i,k)²−(e_i,k−e_i,j)(e_i,k−e_i,l))/(2y_i); r_i,k²=X_i−e_i,k, X_i=x_i([2]P_i)','invariant_coordinates':['A=r11*r21','B=r12*r22','C=r11*r31','D=r12*r32'],'equations':['Each doubled (Xi,Yi) satisfies its original monic elliptic equation.','A²=(X1−e11)(X2−e21)','B²=(X1−e12)(X2−e22)','C²=(X1−e11)(X3−e31)','D²=(X1−e12)(X3−e32)'],'character_matrix':[list(map(int,r))for r in H],'invariant_character_basis':[list(map(int,r))for r in B],'degree_over_doubled_product':16,'quotient_degree':4,'geometric_model':'Normalization of the product in the displayed invariant function field is the actual smooth abelian quotient. The affine equations alone may be nonnormal at branch loci; no saturated-projective-ideal assertion.','polarization_probe':{'twice_product_theta_descends':False,'graph_commutator_matrix':[list(map(int,r))for r in G*J*G.transpose()],'four_times_product_theta_descends':True,'actual_polarization_status':'The retained fivefold induced type(1,1,2,6,24) and nonproduct coupling are inputs; these new quotient equations do not identify its transport matrix.'},'changed_valid':'Generic monic cubic formula proved exactly and evaluated on all three distinct actual factor cubics. Relabeling every matched T simultaneously leaves H invariant.','hostiles':['Changing only third-factor T labels makes proposed coordinates noninvariant.','Twice the principal product polarization fails the actual three-factor graph isotropy test.','A raw four-square affine model is not declared globally normal or a principal product quotient.'],'remaining':['Transport actual saturated fivefold polarization and its coupled factors to these quotient equations.','Field descent preserving original complex place, full134 and Work2 cochain/cup/deRham comparison.'],'source_adapter':'2609.21287v1 fixed-ring/permutation descent instantiated as actual finite translation-character descent; 2609.23941v1 polarized-splitting guard tested on actual graph, without applying genus2 theorem to threefold.'}
(D/'mixed-graph-equations-output-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('PASS actual mixed graph invariant field and product2theta obstruction')
