"""Prescribed DPPcondition: anychainlift obstruction andcoherent alternatives."""
from pathlib import Path
from itertools import product
from hashlib import sha256
import json
from sage.all import QQ,matrix,vector
R=Path(__file__).resolve().parents[3];D=Path(__file__).parent
def enc(A):return [[str(x) for x in row] for row in A.rows()]
def main():
 O=list(product(range(3),repeat=4));ix={x:i for i,x in enumerate(O)}
 B=matrix(QQ,81,324,sparse=True)
 for v,x in enumerate(O):
  for a in range(4):
   y=tuple((x[i]+int(i==a))%3 for i in range(4));B[ix[y],4*v+a]=1;B[v,4*v+a]=-1
 one=vector(QQ,[1]*81);P=matrix(QQ,81,81,lambda i,j:QQ(int(O[i][1:]==O[j][1:]))/3)
 T=P-P.column(0).column()*P.row(0).row()/P[0,0]
 assert T*T==T and T.transpose()==T
 obstruction=one*T*B;assert obstruction!=0
 witness=next(j for j,x in enumerate(obstruction) if x)
 # Every other-degree lift would havezero totalboundary; this prescribedP0doesnot.
 Q=matrix(QQ,81,81,lambda i,j:QQ(int(O[i][2:]==O[j][2:]))/9)
 assert Q*Q==Q and Q*one==one and one*Q*B==0
 Q1=matrix(QQ,324,324,sparse=True)
 for (i,j),v in Q.dict().items():
  for a in range(4):Q1[4*i+a,4*j+a]=v
 assert Q*B==B*Q1
 # Denominator/index: uniformaveragingon9orbits needs9, andon3orbits needs3.
 assert Q.denominator()==9 and P.denominator()==3
 # Actualgasket: conditioninganedge permitsa newvertexpartner evenwhenoldP0failed.
 src='campaign-code/theory391/root/experiments/positive-c-input-v1.json';raw=(R/src).read_bytes();g=json.loads(raw)
 b=matrix(QQ,g['boundary'])[:3,3:];K=matrix.identity(QQ,3)
 gasket=[]
 for selected in range(3):
  t=matrix(K);t[selected,selected]=0
  # NeednewP0withP0*b=b*t: necessaryt preservesker b; failurewitnessitscycle.
  cycle=b.right_kernel_matrix().row(0);defect=b*t*cycle
  assert defect!=0
  gasket.append(dict(conditioned_edge=selected,cycle=list(map(str,cycle)),boundary_of_conditioned_cycle=list(map(str,defect)),any_vertex_partner_exists=False))
 out=dict(schema='Theory397ConditionalDPPAnyChainLift-v1',automatic_promotions=0,
  periodic_vertex_projection=enc(T),lost_orbit=[i for i,x in enumerate(O) if x[1:]==O[0][1:]],
  totalboundary_obstruction=list(map(str,obstruction)),edge_witness=witness,witness_value=str(obstruction[witness]),
  no_any_degree1_partner=True,
  theorem='ForconnectedgraphB, a prescribedselfadjointP0hasalinearP1withBP1=P0B iffP0preservesthezerosumhyperplane iffP0*1 isconstant. Foraprojectionthatconstantis0or1. TheconditionedP0*1=1-orbitindicatorfails.',
  coherent_twoaxis_average=dict(rank=int(Q.rank()),denominator=9,chain_identity=True,unit_preserved=True,
    lattice='OnZ81 onlycoordinateswith9divisibility ofeachorbit summapintegrally;theintegral invariant latticeitself hasrank9. Theunscaledaverage isnotanintegralendomorphism.',
    mark_guard='Fixesonlythetwotorusmarkswhosemissingaxisistheothercoordinate;all81localboundariesarechanged.',
    cup_guard='Forvertexdeltaf, Q(f²)=1/9 onitsorbit whereas(Qf)²=1/81;cupdefect8/81. Noall85completion.'),
  original_gasket=dict(source=dict(path=src,bytes=len(raw),sha256=sha256(raw).hexdigest()),new_partner_obstructions=gasket,
    criterion='A prescribededgeoperatorT admitsanyP0withP0B=BT iffT preserveskerB. Eachsingleedgecondition violatesit.'),
  distinction='Twoaxisaverageisacoherentchangedobservation, nottherejectedDPPconditional law.',native_composition=False,whole_parent_closed=False)
 (D/'dpp-chain-extension-v1.json').write_text(json.dumps(out,sort_keys=True,indent=2)+'\n')
 print('PASS periodicnoanychainlift edge',witness,'gasket3anypartnerobstructions;positivechangedalternative rank',Q.rank())
if __name__=='__main__':main()
