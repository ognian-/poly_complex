"""Fresh crystal quotient identification, residue filtration, and period consistency."""
from sage.all import *
from pathlib import Path
import json
D=Path(__file__).parent;S=D.parent/'integral-history';out={}
# Identify E0 by its actual quotient functions and Frobenius trace, not a reused row number.
R=PolynomialRing(GF(3),['y','v']);y,v=R.gens();f=v**3-v-y**4+y**2;r=y*y+v;w=y**3-y
assert w*w-r**3+r==-f
assert len([(a,b)for a in GF(3)for b in GF(3)if b*b==a**3-a])+1==4
Q=PolynomialRing(QQ,'T');T=Q.gen();p0=T*T+3;p1=T*T+3*T+3;e=-T*p1/9
assert e%p0==1 and e%p1==0 and (e*e-e)%(p0*p1)==0
out['crystalline']={'status':'PASS-QUALIFIED','trace_zero_quotient_in_old_indexing':'a=2,c=0','actual_map':['r=y^2+v','w=y^3-y'],'curve_equation_verified_mod3':True,'E0_F3_points':4,'Frobenius_polynomial':'T^2+3','integral_multiple':'q_E0^* q_E0,*=3e0','authority':'Actual quotient functions reconstructed; degree3 and isogeny character decomposition retained input; correspondence action is functorial. No explicit embedded Dieudonne basis computed.','naming_guard':'q_E0 is not the old a=0 quotient; old a=0 has trace -3.'}
# Original residue N, saturation and the still-distinct extension index9.
p=json.load(open('campaign-code/theory402/integral-history/marked-residue-extension-v1.json'));C=matrix(ZZ,p['compact_H3_action']);B=matrix(ZZ,p['residue_extension_block']);F=block_matrix([[C,matrix.zero(ZZ,4,80)],[B,identity_matrix(ZZ,80)]]);N=F-identity_matrix(ZZ,84);assert N*N==0
z=json.load(open(S/'residue-filtration-v1.json'));Wm=matrix(ZZ,z['saturated_Wminus_columns']);W0=matrix(ZZ,z['Wzero_kernel_columns']);assert Wm.column_module()==N.column_module()and W0.column_module()==N.right_kernel();diag=[abs(a)for a in N.smith_form()[0].diagonal()if a];assert diag==[1,1]
assert N*W0==0 and N*Wm==0 and Wm.column_module().saturation()==Wm.column_module()
out['residue']={'status':'PASS','N_square_zero':True,'smith':list(map(int,diag)),'actual_image_and_kernel_checked':True,'image_rank':2,'kernel_rank':82,'index9_splitting_obstruction_not_changed':True}
# Independently compare 768-bit full period matrices for the explicitly ordered roots.
CB=ComplexBallField(768);X=PolynomialRing(QQ,'x');x=X.gen();periods=[]
def matrix_for_roots(roots,shift,sg):
 a,b,c=[CB(z+shift/3)for z in roots];width=a-c;m=(b-c)/width;root=width.sqrt();I=CB.gen(0)
 w1=m.elliptic_k()/root;w2=I*(1-m).elliptic_k()/root;eta1=root*m.elliptic_e()-a*w1;eta2=-I*root*(1-m).elliptic_e()-c*w2
 return matrix(CB,[[sg*4*w1,sg*4*w2],[sg*(-eta1-shift*w1/3),sg*(-eta2-shift*w2/3)]])
for label,a2,a4,a6,sg,U,pre in [('Eplus',QQ(9),QQ(-8),QQ(16)/9,-1,matrix(ZZ,[[-1,1],[-1,0]]),-identity_matrix(ZZ,2)),('Eomega',QQ(0),QQ(0),QQ(-1),1,matrix(ZZ,[[1,1],[0,1]]),matrix(ZZ,[[1,-1],[0,1]]))]:
 roots=(x**3+a2*x*x+a4*x+a6).roots(QQbar,multiplicities=False);real=next(z for z in roots if z.imag()==0);upper=next(z for z in roots if z.imag()>0);lower=next(z for z in roots if z.imag()<0)
 inherited=matrix_for_roots([real,upper,lower],a2,sg)*pre
 # Use exact algebraic lexicographic order, without a floating root conversion.
 ordered=sorted(roots,key=lambda z:(z.real(),z.imag()),reverse=True)
 changed=matrix_for_roots(ordered,a2,sg)
 diff=changed-inherited*U;assert all(z.contains_zero()for z in diff.list())and not inherited.det().contains_zero()and abs(U.det())==1
 assert (changed.det()-2*CB.pi()*CB.gen(0)).contains_zero()
 periods.append({'curve':label,'precision_bits':768,'integer_change':list(map(list,U.rows())),'all_four_period_differences_contain_zero':True,'period_determinant_nonzero':True,'proof_boundary':'Ball overlap checks analytic consistency; exact Betti basis identification requires the inherited primitive cycle construction, not rounding alone.'})
out['periods']={'status':'PASS-CONSISTENCY','rows':periods}
(D/'secondary-sage-receipts-v1.json').write_text(json.dumps(dict(schema='Theory406SecondarySageReview-v1',checks=out,automatic_promotions=0),indent=2,default=str)+'\n');print('PASS crystal identification, actual84 residue, full768-bit elliptic periods')
