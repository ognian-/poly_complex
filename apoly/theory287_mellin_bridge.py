"""Necessary old jet input independently compared with new analytic receiver."""
import json
import sympy as s
from theory286_mellin import collision,packet,VARS,Z
from theory287_mellin import P,ROOT
def build():
    rows=[]
    for r in range(1,5):
        v=packet([(1,0,1)]*r+[(-1,1,1)]*r,p='1')
        c=collision(v)
        expr=s.sympify(c['residue_polynomial']['expression'],locals={str(v):v for v in VARS})
        expr=s.expand(expr.subs(Z[2],s.pi**2/6))
        assert s.simplify(expr-(-1)**r*P[r])==0
        assert c['signed_pole_order']==r and c['required_jet_order']==r-1
        rows.append({'r':r,'input':v,'local_packet':c,'equals_analytic_residue_polynomial':True})
    (ROOT/'theory287-mellin-bridge.json').write_text(json.dumps({'schema':'Theory287JetContourBridge-v1',
      'rows':rows,'old_input_replayed_because':'necessary input to new analytic proof instance',
      'new_analytic_guards':'theory287-mellin.md','automatic_promotions':0},indent=2)+'\n')
    print('PASS four actual local-jet to analytic-residue comparisons')
if __name__=='__main__':build()
