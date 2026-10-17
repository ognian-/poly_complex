"""Full degree-one cable: a positive-cone obstruction unaffected by scalar shifts."""
from sage.all import *
from pathlib import Path
import json
from service_common_v1 import run,rational,pin
p=Path('campaign-code/theory414/analytic/cable-labels-output-v1.json');x=json.load(open(p));starts=x['edge_starts'];ends=x['edge_ends']
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','vertex','vertex_mass','scalar_shift'}or z['schema']!='Theory428CableConeRequest-v1'or z['receiver']!='actual324-degree1-cable-flux-form':raise ValueError('exact degree1 full cable receiver required')
 v=z['vertex'];m=rational(z['vertex_mass'],QQ,1,1);shift=rational(z['scalar_shift'],QQ,-100,100)
 if type(v)is not int or not 0<=v<81:raise ValueError('literal vertex0..80 required')
 outgoing=[i for i,s in enumerate(starts)if s==v];assert len(outgoing)==4
 e,f=next((e,f)for e in outgoing for f in outgoing if e<f and ends[e]!=ends[f])
 cross=1/m;assert cross>0
 return dict(schema='Theory428CableConeOutput-v1',status='PASS',request=z,actual_edge_pair=[e,f],distinct_terminal_vertices=[ends[e],ends[f]],test_functions='On edge e or f respectively, take a nonnegative H1 hat equal1 at its common initial vertex and0 before its terminal vertex; all other edges0. Supports are disjoint in edge L2.',cross_form=str(cross),cross_L2_pairing='0',shifted_cross_form=str(cross),argument='The full degree1 form has vertex term v_a(f)*v_a(g)/m_a. Both outgoing traces have sign-1, so q(f,g)=1/m_a>0. Interior derivative/potential terms have disjoint edge supports. If exp(-tH) preserved the ordinary edge-positive cone, <f,exp(-tH)g>>=0 and the closed-form limit q(f,g)=lim_t<t^-1 f,(I-exp(-tH))g> would be<=0, contradiction.',all_scalar_shifts='Subtracting any scalar lambda changes cross form by -lambda<f,g>=0. Thus a spectral shift alone cannot repair positivity.',positive_Doob_guard='Conjugating by a strictly positive multiplication with the corresponding weighted L2 measure preserves the ordinary cone; if this gives a well-defined semigroup similarity, positivity would be equivalent and is impossible here.',remaining='A different cone, signed/vector transfer, degree0 Kirchhoff receiver, compression with retained memory or approximate comparison changes the problem and remains available. The exact Work2 norm/readout and new energy-adapted embeddings are not denied.',input=pin(p),automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
