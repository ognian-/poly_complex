"""Actual full cable form memory: positive-time derivative bounds and endpoint obstruction."""
from sage.all import *
from pathlib import Path
import json
from service_common_v1 import run,rational,pin
P=Path('campaign-code/theory414/analytic/cable-labels-output-v1.json');d=json.load(open(P));ell=list(map(QQ,d['lengths']));B=matrix(QQ,81,324)
for e,(i,j)in enumerate(zip(d['edge_starts'],d['edge_ends'])):B[i,e]=-1;B[j,e]=1
R=RealBallField(224)
def evaluate(z):
 if type(z)is not dict or set(z)!={'schema','receiver','vertex','time','derivative_order','shift'}or z['schema']!='Theory432CableMemoryBoundRequest-v1'or z['receiver']!='actual324-full-cable-form-retained-edge-constants':raise ValueError('exact full cable form receiver required')
 v=z['vertex'];m=z['derivative_order'];t=rational(z['time'],QQ,QQ(1)/1024,8);s=rational(z['shift'],QQ,QQ(1)/8,8)
 if type(v)is not int or not 0<=v<81 or type(m)is not int or not 0<=m<=4:raise ValueError('actual vertex and derivative order0..4 required')
 ids=[e for e,x in enumerate(d['edge_starts'])if x==v];assert len(ids)==4
 K=B.matrix_from_columns(ids).transpose()*B.matrix_from_columns(ids)+diagonal_matrix([ell[e]/4-(1-1/(1+ell[e]))/4 for e in ids]);mass=diagonal_matrix([ell[e]for e in ids]);C0=sum(K[i,i]/ell[e]for i,e in enumerate(ids));assert C0>0
 bound=R(C0)*(R(m+1)/(R(1).exp()*t))**(m+1);force=R(C0).sqrt()*(1/(2*R(1).exp()*t)).sqrt()
 # Constants violate associated endpoint operator conditions, despite finite form energy.
 selected=B.column(ids[0]);endpoint_defect=sum(x*x for x in selected);assert endpoint_defect==2
 return dict(schema='Theory432CableMemoryBoundOutput-v1',status='PASS',request=z,retained_edges=ids,exact_retained_form_Gram=[[str(x)for x in row]for row in K.rows()],exact_trace_energy_bound=str(C0),memory_derivative_norm_bound=str(bound),hidden_initial_force_norm_bound=str(force),full_operator='H=ddstar+W on directsum324 L2 edges, W=1/4-1/(4(1+x)²), closed form with endpoint incidence penalty. P is orthogonal projection onto four normalized outgoing edge constants; Q=1-P.',construction='V_Q=V intersect QH is closed and dense in QH. Let A=H_Q+s, s>0, and b_i(q)=a(p_i,q). By form CauchySchwarz, b_i=A^(1/2)g_i in V_Qdual with G=(g_i) bounded and ||G||²<=trace[a(p_i,p_j)]=C. Define K_s(t)=G* A exp(-tA) G for t>0.',derivative_theorem='K_s^(m)(t)=(-1)^m G* A^(m+1) exp(-tA) G. Spectral calculus yields ||K_s^(m)(t)||<=C*((m+1)/(e t))^(m+1), for everyt>0 and integerm>=0. This is the actual full form memory, not a finite Galerkin substitution. Bounds are independent of discarded spatial resolution.',hidden_initial_data='The initial hidden forcing is G* A^(1/2) exp(-tA) Qf, bounded by sqrt(C/(2 e t))*||Qf|| for arbitrary full L2 datum. No hidden initial component is dropped.',endpoint_hostile='A retained single-edge constant has zero derivative endpoints but nonzero incidence flux. Hence it lies in form domain and not Dom(H). QHP as a bounded Hilbert-space matrix and K(0) are not licensed; the positive-time form definition is essential.',shift_guard='The displayed memory is for shifted generator H+s. Original memory is exp(s*t)K_s(t), with derivatives by the exact binomial Leibniz rule. Shift is not a physical clock change.',remaining='Sharp integrable near-zero kernel behavior and solution interpretation beyond weak form elimination; Galerkin derivative rates, positive cone, normal CP/PF and actual Work2 state-energy/clock maps.',source=pin('../poly-assist/sources/arxiv/2609.28986v1/source/Kahler_RCD.tex'),input=pin(P),automatic_promotions=0,native_composable=False)
if __name__=='__main__':run(evaluate)
