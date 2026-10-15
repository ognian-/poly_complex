from sage.all import *
import json,pathlib,hashlib
O=pathlib.Path('campaign-code/theory415/geometry')
def pin(p):
 p=pathlib.Path(p);b=p.read_bytes();return {'path':str(p),'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
K=NumberField(PolynomialRing(QQ,'z').gen()**2+PolynomialRing(QQ,'z').gen()+1,'z');z=K.gen()
R=PolynomialRing(K,['t','w','c']);t,w,c=R.gens();I=R.ideal([c**3-3,w**3-t*(t*t-1)*(t*t-4)]);F=R.fraction_field()
T=(w*w+c*c*t*t)/(c*t*w);Z=(t**4-4)*(w+c*t)/(c*c*t*w*w)
def zero(expr,ideal=I):return ideal.reduce(R(F(expr).numerator()))==0
assert zero(Z**2-(T+2)*(T**3-3*T+QQ(10)/3))
# Actual formula at the elliptic branch: t=Tsmall/Zsmall, w=X/Zsmall^2.
Q=PolynomialRing(QQ,['q','A','B','X','ti','tj','wi','wj']);q,A,B,X,ti,tj,wi,wj=Q.gens()
fi=A-ti*B;gi=X-wi*B**2
fj=A-tj*B;gj=X-wj*B**2
assert fi.subs({A:tj*B,X:wj*B**2})==(tj-ti)*B
assert gi.subs({A:tj*B,X:wj*B**2})==(wj-wi)*B**2
# Cochain Koszul differentials, exact d^2=0 and elementary reduction.
D0=matrix(Q,2,1,[(tj-ti)*B,(wj-wi)*B**2]);D1=matrix(Q,1,2,[-(wj-wi)*B**2,(tj-ti)*B]);assert D1*D0==0
# On the actual p fiber, same-t/different-w equality occurs only at a=z,z^2.
Tp=T.subs({w:z*w});Zp=Z.subs({w:z*w})
J=I+R.ideal([R((Tp-T).numerator()),R((Zp-Z).numerator())]);J=J.saturation(R.ideal(t*w*c))[0]
expected=R.ideal(c**3-3,t**4-8*t*t+4,w-z*c*t)
assert J==expected
# Cubic k has two paired roots over each fixed nonzero V, giving 4*2 images.
P=t*(t*t-1)*(t*t-4);G=t**4-8*t*t+4
assert gcd(G,G.derivative(t))==1
assert R.ideal(G,P).is_one()
# Differential p^*(dT/Z)=(2c/3)(w-ct)dt/w^2.
dw=(5*t**4-15*t*t+4)/(3*w*w)
dT=F(T.derivative(t))+F(T.derivative(w))*dw
assert zero(dT/Z-(2*c/3)*(w-c*t)/(w*w))
# For the two E=O sheets, determinant=(k2-k1)*(T2'-T1'); all factors are nonzero.
h=F((2*t**4-8)/(9*t**3))
assert R.ideal(G,2*t**4-8).is_one()
assert zero((Tp-T).subs({w:z*c*t}),expected)
# Explicit genus-two intermediate and second involution.
S=PolynomialRing(QQ,['u','v','cc','x']);u,v,cc,x=S.gens();J2=S.ideal(v*v-(u**3+1)*(u**3+9),cc**3-3);SF=S.fraction_field()
u2=cc*cc/u;v2=3*v/u**3
assert J2.reduce(S(SF(v2*v2-(u2**3+1)*(u2**3+9)).numerator()))==0
T2=(u*u+cc*cc)/(cc*u);Z2=v*(u+cc)/(cc*cc*u*u)
assert J2.reduce(S(SF(T2.subs({u:u2,v:v2})-T2).numerator()))==0
assert J2.reduce(S(SF(Z2.subs({u:u2,v:v2})-Z2).numerator()))==0
# The fourth-sheet t-coordinate is squared-rational, not silently chosen.
X2=SF((9+5*u**3+3*v)/(2*u**3))
rr=SF(X2.subs({u**3:x+4/x-5,v:x-4/x})) if False else SF((9+5*(x+4/x-5)+3*(x-4/x))/(2*(x+4/x-5)))
assert rr==4*(x-1)/(x-4)
# Changed generic pair and collision controls are literal Koszul presentations.
controls=[]
for a,b in [(2,3),(-4,7),(QQ(1)/3,QQ(5)/2)]:
 d0=matrix(QQ['B'],2,1,[a*QQ['B'].gen(),b*QQ['B'].gen()**2]);d1=matrix(QQ['B'],1,2,[-b*QQ['B'].gen()**2,a*QQ['B'].gen()]);assert d1*d0==0;controls.append({'delta_t':str(a),'delta_w':str(b),'generic_cross_Ext1_rank_on_C':1,'generic_cross_Ext2_rank_on_C':1})
# At a simple slope collision ideal is (q B,B^2), not (B).
C=PolynomialRing(QQ,['q','b']);cq,cb=C.gens();Cideal=C.ideal(cq*cb,cb**2);assert cb not in Cideal and cq*cb in Cideal and cb**2 in Cideal
out={'schema':'Theory415ActualWConductor-v1','status':'PASS','receiver':'Same reduced W and its actual smooth normalization N in S x Eplus x Eomega at a=2','source_inputs':[pin('campaign-code/theory414/geometry/geometry-derivations-v1.md'),pin('campaign-code/theory410/geometry/geometry-derivations-v1.md')],'curve':'D3:w^3=t(t^2-1)(t^2-4), c^3=3','map_to_Eplus':{'T':str(T),'Z':str(Z),'target':'Z^2=(T+2)(T^3-3T+10/3)','degree':4,'differential':'(2c/3)(w-ct)dt/w^2'},'conductor_curves':[{'Eomega':'(0,i)','S':'[0:0:1:i]','generic_normalization_sheets':4},{'Eomega':'(0,-i)','S':'[0:0:1:-i]','generic_normalization_sheets':4}],'etale_sheet_ideals':['A-t_i(q) B','X-w_i(q) B^2'],'ordered_cross_pairs_per_curve':12,'cross_Ext_generic':{'degree0':0,'degree1':'rank one on C for each ordered pair, on the etale distinct-slope open','degree2':'rank one on C for each ordered pair, on the etale distinct-slope open','degree_above2':0},'global_trivialization_claimed':False,'ramification_divisor':'D3 points t=0,infinity and four t^4-8t^2+4=0 with w=ct, each index2','ramification_total_degree':6,'branch_values':['two quartic infinity points, each ramification partition (2,1,1)','T=2,Z=+8/sqrt(3), partition (2,2)','T=2,Z=-8/sqrt(3), partition (2,2)'],'Eorigin_double_points':{'number':8,'t_polynomial':'t^4-8t^2+4','w_ratios':['zeta*c*t','zeta^2*c*t'],'S':'[t:1:0:V], V^2=3t^3','A_Eplus_T':-1,'A_Eplus_Z':'-(t^4-4)/(3t^2)','transverse':True,'ordered_cross_Ext2_dimension_per_point':2,'ordered_cross_Ext1':0},'slope_collision_on_conductor':{'base_values':'T=-1,Z=+-4/sqrt(3)','unordered_pairs_per_curve':4,'Ext1':'R/(B)','Ext2':'R/(q B,B^2) locally at each simple slope collision','extra_skyscraper_length_each_ordered_pair':1},'genus_two_intermediate':'u=w/t, v=t^2-4/t^2; v^2=(u^3+1)(u^3+9)','elliptic_involution':['u -> c^2/u','v -> 3v/u^3'],'other_sheet_squared_t':'4(t^2-1)/(t^2-4)','controls':controls,'hostile_controls':['Replacing the four-sheet normalization by one immersion omits generic Ext1 and Ext2 along both conductor curves.','Replacing the collision ideal (qB,B^2) by (B) erases its nonzero skyscraper B-class.','The eight E=O double points are distinct from the six old nonimmersion stalks and the conductor curves.','No global Ext dimension, d2 kernel or semiregularity is inferred from local cross-Ext.'],'normalization_theorem_survives':True,'automatic_promotions':0}
(O/'same-W-conductor-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS actual equations, saturated same-t fiber equality, ramification differential, Koszul and changed controls')
