"""An exact central test of the ACTUAL colour-matched AF scalar square."""
from pathlib import Path
from fractions import Fraction as Q
import json, hashlib
D=Path(__file__).parent
p=Path('campaign-code/theory403/root-cantor/af-intertwining-v1.json')
af=json.loads(p.read_text()); rows=[]
for old,new in zip(af['stages'],af['stages'][1:]):
    ro=[[b-a for a,b in row] for row in old['diagonal_projection_intervals']]
    rn=[[b-a for a,b in row] for row in new['diagonal_projection_intervals']]
    M=new['connecting_multiplicities']; dp=old['cylinders']; dn=new['cylinders']
    # For each parent colour, canonical equal-colour matching orders old blocks
    # by block index, then multiplicity copy. New child colours are consecutive.
    tests=[]
    for parent in [0,dp-1]:
        for child in range(3):
            overlaps=[0]*dp
            for j in range(dn):
                a=sum(rn[j][3*parent:3*parent+child]); b=a+rn[j][3*parent+child]
                pos=0
                for i in range(dp):
                    end=pos+M[j][i]*ro[i][parent]
                    overlaps[i]+=max(0,min(end,b)-max(pos,a));pos=end
                assert pos==sum(rn[j][3*parent:3*parent+3])
            actual=[Q(x,dn*new['matrix_size']) for x in overlaps]
            desired=[Q(ro[i][parent],3*dp*old['matrix_size']) for i in range(dp)]
            defect=[a-b for a,b in zip(actual,desired)]
            assert sum(actual)==Q(1,dn) and sum(defect)==0
            assert any(defect)
            tests.append(dict(parent=parent,child=child,central_actual=list(map(str,actual)),central_scalar_expectation=list(map(str,desired)),defect=list(map(str,defect)),L1_defect=str(sum(map(abs,defect)))))
    rows.append(dict(from_depth=old['depth'],to_depth=new['depth'],tests=tests))
out=dict(schema='Theory405ActualAFScalarSquare-v1',automatic_promotions=0,
 input=dict(path=str(p),sha256=hashlib.sha256(p.read_bytes()).hexdigest()),checks=rows,
 consequence='For the actual canonical colour-matching AF embeddings, E_A_n(iota(p_child)) differs from iota(E_C_n(p_child)). Pairing with old central block projections already separates them. Thus the full AF generator does not restrict to the scalar cylinder hierarchy with the same individual spectral projections.',
 proof='Trace-duality of E_A_n pairs E_A_n(x) with every old block central projection z_i as tau(z_i x). The displayed overlap counts compute this exactly; conditional scalar averaging sends each of the three equal-measure children to one third of its parent. Nonzero defects disprove this specific commuting square.',
 guards=['The inherited flags commuting_square_verified in Theory403 refer to algebra-embedding refinement, not trace-conditional-expectation commuting squares.','This does not rule out a different colour matching, different compatible filtration or a scalar-only compression.','The actual boundary has first branching four and subsequent branching three, not the binary quarter-Cantor receiver.','Original Gamma/Pearson-Bellissard clocks and noninvariant free-group action remain separate.'],native_ports=0)
(D/'af-square-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS 18 exact failed actual conditional squares at three successive stages')
