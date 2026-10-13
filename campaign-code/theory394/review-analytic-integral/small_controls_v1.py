from pathlib import Path
from fractions import Fraction as F
import json,hashlib,itertools
D=Path(__file__).parent;P=Path('campaign-code/theory394');x=json.load(open(P/'integral-history/two-independent-wall-fibres-v1.json'));rows=[]
for r in x['rows']:
 for kind,c in r['counter_inputs'].items():
  n=len(c['free_addresses'])
  if n>16:continue
  cons=c['constraints'];count=sum(all(lo<=((a&p).bit_count()-(a&q).bit_count())<=hi for p,q,lo,hi in cons)for a in range(1<<n));assert count==r['fixed_counts'][kind];rows.append({'parameters':r['parameters'],'subgroup':kind,'free_variables':n,'recount':count})
central=x['rows'][4]['exact_stabilizer_counts'];assert central['full']+sum(central['order3'].values())+central['trivial']==71319424;assert central['trivial']%9==0
# Distinct fresh rational density checks by polynomial coefficient arithmetic in SymPy.
import sympy as s
z,u,h,L=s.symbols('z u h L',positive=True);Z=s.Rational(15,16)*(z-s.Rational(2,3)*z**3+z**5/5+s.Rational(8,15));U=s.Rational(3,4)*(u-u**3/3+s.Rational(2,3));rho=s.Rational(45,128)*(1-z*z)**2*(1-u*u);assert s.expand(s.diff(Z,z)*s.diff(U,u)/2-rho)==0
xv=s.symbols('x',positive=True);V=-xv**2/4+xv/2-s.log(1+xv)/2;assert s.simplify((1+xv)*s.diff(V,xv)+xv**2/2)==0
# Recompute finite-dimensional global Gram det beyond author's7x7 test.
G=s.Matrix(10,10,lambda i,j:s.Rational(1,i+j+1)if(i+j)%2==0 else 0);det=G.det();prod=s.prod(s.Rational(2**(2*j),(2*j+1)*s.binomial(2*j,j)**2)for j in range(10));assert det==prod and det>0
out={'schema':'Theory394IndependentSmallControls-v1','two_wall_bruteforce':rows,'full40variable_total_scope':'Central total71,319,424 checked through primary exact-counter algorithm and source constraints, not independently exhaustively recounted; all53 other subgroup/stratum counts independently brute-forced.','density_Jacobian':True,'same_force_stress':True,'global_Gram10_determinant':str(det),'automatic_promotions':0}
(D/'small-controls-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('small controls PASS',len(rows))
