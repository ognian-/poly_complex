"""Fresh exact characteristic-zero Fano-chart investigation; finite watchdog outside."""
from sage.all import *
import ast,json,pathlib,hashlib,itertools,datetime
P=pathlib.Path(__file__).resolve().parent
def pin(p):p=pathlib.Path(p);b=p.read_bytes();return dict(path=str(p),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
assert (P/'before-constructor-seal-v1.json').is_file()
source=pathlib.Path('theory329-scroll-receiver.json');Fstr=json.loads(source.read_text())['integral_cubic']
# Use a new characteristic-zero full nine-variable chart, not old finite trees.
Q=PolynomialRing(QQ,names=['a'+str(i)for i in range(9)],order='degrevlex');a=Q.gens();T=PolynomialRing(Q,names=['u','v','w']);u,v,w=T.gens()
piv=[0,1,3];pos=[(i,j)for i in range(3)for j in range(6)if j not in piv];R=matrix(Q,3,6)
for i,j in enumerate(piv):R[i,j]=1
for k,(i,j)in enumerate(pos):R[i,j]=a[k]
coords=[sum(R[i,j]*[u,v,w][i]for i in range(3))for j in range(6)]
env={f'x{i}':coords[i]for i in range(6)};f=T(Fstr.replace('^','**'),**{}) if False else eval(Fstr.replace('^','**'),{'__builtins__':{}},env)
eq=[Q(f.monomial_coefficient(u**i*v**j*w**(3-i-j)))for i in range(4)for j in range(4-i)]
freeze=dict(schema='Theory375Cubic329NewCharacteristicZeroChartQuestion-v1',utc=datetime.datetime.now(datetime.timezone.utc).isoformat(),source=pin(source),source_exposure=pin(P/'before-constructor-seal-v1.json'),pivots=piv,all_nine_positions=pos,question='Compute exact QQ Groebner basis of literal Fano-plane chart containing inherited singular seed2; chart excludes directrix since coordinate e4 has zero pivot entries and cannot lie in row span. Unit ideal would exclude all algebraic-closure planes in this full chart, across all residue/Eisenstein fields; nonunit ideal supplies a new construction route.',polynomial_equations=[str(e)for e in eq],guards=['Only this full chart; no other chart or other surface claim','Exact Groebner ideal identity, not bounded 2-adic tree','Proper CH2 plane/cycle and physical residual needed if producer exists'],automatic_promotions=0)
(P/'cubic329-char0-chart-question-v1.json').write_text(json.dumps(freeze,indent=2)+'\n');print('FROZEN chart QQ',flush=True)
I=Q.ideal(eq);G=I.groebner_basis();print('GB length',len(G),flush=True)
unit=(len(G)==1 and G[0]==1)
out=dict(schema='Theory375Cubic329CharacteristicZeroFullChart-v1',question=pin(P/'cubic329-char0-chart-question-v1.json'),pivots=piv,Groebner_basis=[str(x)for x in G],unit_ideal=bool(unit),dimension=None if unit else int(I.dimension()),exact_scope='Entire QQbar plane scheme in this nine-variable open Grassmann chart',no_plane_in_this_chart=bool(unit),other_19charts_pending=True,other_surface_cycles_pending=True,proper_cycle_produced=False,automatic_promotions=0,nativeports=0)
(P/'cubic329-char0-chart-receipt-v1.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(dict(status='PASS-EXACT-CHART',unit=bool(unit),basis_length=len(G))),flush=True)
