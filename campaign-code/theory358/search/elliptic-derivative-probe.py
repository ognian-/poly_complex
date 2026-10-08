from fractions import Fraction as F
from pathlib import Path
import json
D=Path(__file__).resolve().parent
P=(F(3),F(5));Q=(F(3),F(-5))
def oncurve(p):return p is None or p[1]**2==p[0]**3-2
def add(p,q):
 if p is None:return q
 if q is None:return p
 x,y=p;u,v=q
 if x==u and y==-v:return None
 slope=(3*x*x)/(2*y) if p==q else (v-y)/(u-x)
 z=slope*slope-x-u;w=slope*(x-z)-y
 assert oncurve((z,w));return z,w
assert oncurve(P) and oncurve(Q)
double=add(P,P);opposite=add(P,Q)
assert double==(F(129,100),F(-383,1000)) and opposite is None
out={'schema':'Theory358EllipticDerivativeRoleProbe-v1','curve':'y^2=x^3-2','P':list(map(str,P)),'Q':list(map(str,Q)),'doubleP':list(map(str,double)),'PplusQ':'pointatinfinity','same_x_coordinate_input_pair':['3','3'],'different_actual_group_results':True,'x_only_group_law_incompatible':True,'retained_y_or_sheet_role_required':True,'Weierstrass_relation':'X=wp(z),Y=wpprime(z)/2,g2=0,g3=8','actual_wp_uniformization_constructed':False,'native_originalpoly_adapter':False,'authority':'exactrationalcurve/groupcalculation pluscoordinateforgettingcounterexample; noanalyticinverse/sourcecharttransport','automatic_promotions':0}
(D/'elliptic-derivative-probe.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
print('Actualrationalellipticaddition andx-onlyforgotten-sheetcollisionPASS')
