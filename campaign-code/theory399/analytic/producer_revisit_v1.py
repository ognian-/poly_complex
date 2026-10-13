from pathlib import Path
import json,hashlib
D=Path(__file__).parent;ROOT=D.parents[2]
def pin(p):
 b=(ROOT/p).read_bytes();return {'path':p,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
rows=[
('campaign-code/theory399/integral-history/ternary-singular-witt-v1.json',[26,27],'The actual W2(F3[e]/e10) constants form Z/9. The residue e->0 is a unital ring map commuting with truncated F,V, and so composes with Z/9->Ainf/9. Inverse Frobenius on e is impossible; finitechar9 cannot unitally map to Ainf. The actual shifted F on perfect Ainf and singular Witt higher forms remain different coefficient receivers.','Repair V boundary and compare actual derived differentials; do not discard ker in degree-1.'),
('campaign-code/theory399/integral-history/charged-ternary-cover-clock-v1.json',[12,59,30,11,34],'Actual D3 degree81 transfer preserves full smooth charged core and scales horizontal coefficients by9, central coefficients by81. For both positive, a single unchanged physical time would simultaneously equal9 and81. D2,D3 endomorphism commutation is not E2,E3 expectation commutation.','Keep anisotropic newgenerator or supply original physical force/time; compare normalized states and original domain.'),
('campaign-code/theory399/integral-history/density-history-law-transport-v1.json',[8,11,30,49,52,65],'The literal triangular CDF transports new N3 density to uniform cube and recovers original eventmass20/81 only using the changed inverse threshold. The retained quintic branch cannot be replaced by naive identical threshold or affine rational event.','Implement branch/cost in native history and compare actual initialized physical observation; law equivalence is not EML equivalence.'),
('campaign-code/theory399/root/minimal-memory-output-v1.json',[8,11,30,52,62,65],'Actual changed merge partitions need hidden dimensions2,2,3 by exact weighted controllability/observability/Hankel ranks. The boundary-preserving edge projection is nonorthogonal. Requiring R-orthogonality would force [E,L]=0, false for actual averaging; trace clocks cannot remove the memory kernel or initial forcing.','Retain exact hidden forcing in any proposed law/history/time map.'),
('campaign-code/theory399/root/cable-metric-output-v1.json',[52,59,64,34,10],'The actual324-edge graph preserves all85 observables and full84 energy, with explicit flux-dependent ambient period shift and240 invisible cycles. Atomic speed1/81 onvertices and harmonicextension yield literalL as a traceform, but ordinarylengthheat has a different massmatrix.','Compare vertexlocaltime with originalphysicalclock and fullgeometry/finecup; preserve allmarks rather than scalarquotient.'),
('campaign-code/theory399/geometry/geometry-derivations-v1.md',[13,52,64],'Actual closed integral product cycles push through the finite K3chart without division, yielding4(1-zeta6^-2) times oldbranchperiod. A nonzero holomorphic2formperiod precludes an algebraic(1,1)cycle. The separate quotient/algebraiccorrespondence has2/3normalization andprimivity debt.','Verify integralprimitivity/orderedPhams for thecorrespondence andkeep it distinct from original84marking andprobabilisticlaw.')]
out=[]
for f,tests,argument,nxt in rows:
 p=pin(f)
 if f.endswith('.json'):json.load(open(ROOT/f))
 else:(ROOT/f).read_text()
 out.append({'producer':p,'consumer_tests':tests,'receiver_local_argument':argument,'next_required_operand':nxt,'producer_primary_credit_claimed':0,'original_parent_closed':False,'automatic_promotions':0})
(D/'producer-revisit-output-v1.json').write_text(json.dumps({'schema':'Theory399AnalyticProducerRevisit-v1','rows':out,'native_composition':False,'automatic_promotions':0},indent=2)+'\n')
print('changed producer comparisons',len(rows))
