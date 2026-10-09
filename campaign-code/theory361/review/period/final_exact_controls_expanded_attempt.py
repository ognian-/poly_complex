"""Small closing controls: quotient completeness and literal algebraic points."""
from pathlib import Path
import os,sys,json,hashlib,subprocess,datetime
os.chdir(Path(__file__).resolve().parents[4]);sys.path.insert(0,str(Path('apoly').resolve()))
from sage.all import ZZ,QQ,QQbar,matrix,diagonal_matrix,PolynomialRing
D=Path('campaign-code/theory361/period-frontier');R=Path('campaign-code/theory361/review/period')
d=json.loads((D/'graph-family-defect-comparison.json').read_text());A=matrix(ZZ,d['producer_quotient_native_matrix']);mods=d['producer_quotient_moduli'];S=A.stack(diagonal_matrix(ZZ,mods)).smith_form()[0];assert all(S[i,i]==1 for i in range(5))
# The intersection kernel has index729: surjection to specified quotient plus
# the verified index729 sublattice inclusion proves equality of quotient kernel.
ring=PolynomialRing(QQbar,'u');u=ring.gen()
def root(v):
 rs=[r for r in (u**3-v).roots(multiplicities=False) if r.real()>0 and r.real()**2>3*r.imag()**2]
 assert len(rs)==1;return rs[0]
zeta=QQbar.zeta(3);eta=QQbar.zeta(6);c=root(QQbar(QQ(1)/2))
def edge(axis,sx,sy,t):
 E=QQbar.zeta(t.denominator())**t.numerator();third=QQbar.zeta(3*t.denominator())**t.numerator();h=root(2-E)
 return (zeta**sx*c*third,zeta**sy*c*h) if axis==0 else (zeta**sx*c*h,zeta**sy*c*third)
pts=[edge(0,2,1,QQ(1)/4),edge(1,1,2,QQ(1)/3),edge(0,1,0,QQ(1)/6)]
for a,b in pts:assert a**3+b**3==1 and a!=0 and b!=0
(a,b),(e,f),(g,h)=pts;z=[eta*a,eta*b*e,eta*b*f*g,eta*b*f*h];assert 1+sum(q**3 for q in z)==0 and all(q!=0 for q in z)
seams=0
for axis in (0,1):
 for sx in range(3):
  for sy in range(3):
   p=edge(axis,sx,sy,QQ(1));q=edge(axis,(sx+int(axis==0))%3,(sy+int(axis==1))%3,QQ(0));assert p==q;seams+=1
# Normal-circle branch: q=1/7 times primitive sixth root; h is its analytic
# disk branch, selected by positive narrow-sector criterion.
q=QQbar(QQ(1)/7)*QQbar.zeta(6);h=root(1+q**3)
base=[eta*c,eta*c,eta] # cubes -1/2,-1/2,-1 => wrong sum; use three cubes sum-1
base=[eta*root(QQbar(QQ(1)/3))]*3
assert 1+sum(x**3 for x in base)==0
Z=[q,QQbar(1)]+[h*x for x in base];assert sum(x**3 for x in Z)==0 and all(x!=0 for x in Z)
extra=['apoly/theory345_overlap.py','apoly/theory347_primary.py','apoly/theory359_periods_checked.py','apoly/theory257_adjudication.py'];pins=[]
for p in extra:
 b=Path(p).read_bytes();before=subprocess.check_output(['git','show','b5d31573f6f6e40924d9aa5e151eb617dd34aebc:'+p]);assert b==before;pins.append({'path':p,'sha256':hashlib.sha256(b).hexdigest(),'unchanged_from_packet_baseline':True})
out={'schema':'Theory361FinalIndependentExactControls-v1','finished_utc':datetime.datetime.now(datetime.timezone.utc).isoformat(),'complete_quotient_map_surjective':True,'quotient_kernel_equals_index729_lattice':'surjective residual target has729elements; included lattice has index729','fresh_exact_algebraic_edge_points':3,'fresh_exact_nested_product_point':1,'all_literal_edge_endpoint_seams':seams,'fresh_exact_boundary_normal_circle_point':1,'extra_native_dependency_pins':pins,'automatic_promotions':0}
(R/'final-exact-controls.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
