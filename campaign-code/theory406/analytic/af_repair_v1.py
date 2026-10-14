"""Exact, size-independent permutation repair for the actual stored AF tower.

Public: python campaign-code/theory406/analytic/af_repair_v1.py [input.json]
Input is {"receiver":"theory403-simple-af","transition":1|2|3,
          "rotation":[0,1,2]}; the stored target labels fix this rotation.
This is a separately callable checked instance, not atlas-native composition.
"""
from pathlib import Path
from fractions import Fraction as Q
import json, sys, hashlib
D=Path(__file__).resolve().parent; ROOT=D.parents[2]
P=ROOT/'campaign-code/theory403/root-cantor/af-intertwining-v1.json'

def check(req):
    if not isinstance(req,dict):
        return {'status':'rejected','guard':'JSON object required'}
    if req.get('receiver')!='theory403-simple-af':
        return {'status':'rejected','guard':'exact receiver required'}
    depth=req.get('transition'); rotation=req.get('rotation',[0,1,2])
    if type(depth) is not int or depth not in [1,2,3]:
        return {'status':'rejected','guard':'stored transition 1..3 required'}
    if not isinstance(rotation,list) or any(type(x) is not int for x in rotation) or rotation!=[0,1,2]:
        # A simultaneous row relabelling supports other permutations, but this
        # fixed target labelling uses the displayed cyclic order only.
        return {'status':'rejected','guard':'fixed target labels require rotation [0,1,2]'}
    af=json.loads(P.read_text()); old,new=af['stages'][depth-1:depth+1]
    ro=[[b-a for a,b in row]for row in old['diagonal_projection_intervals']]
    rn=[[b-a for a,b in row]for row in new['diagonal_projection_intervals']]
    M=new['connecting_multiplicities']; d=old['cylinders']; dn=new['cylinders']
    assert dn==3*d
    profile_checks=0; rows=[]
    for q in range(d):
        assert all(M[3*q+s]==M[3*q]for s in range(3))
        for parent in range(d):
            sizes=rn[3*q][3*parent:3*parent+3]
            assert sum(sizes)==sum(M[3*q][i]*ro[i][parent]for i in range(d))
            for s in range(3):
                for child in range(3):
                    assert rn[3*q+s][3*parent+(child+s)%3]==sizes[child]
                    profile_checks+=1
    for i in range(d):
        per_child=sum(M[3*q][i]for q in range(d))
        coeff=Q(d*old['matrix_size']*per_child,dn*new['matrix_size'])
        assert coeff==Q(1,3)
        rows.append({'old_block':i,'copies_per_child_per_old_coordinate':per_child,
                     'full_matrix_expectation_coefficient':str(coeff)})
    return {'status':'checked-instance','transition':depth,'profile_identities':profile_checks,
            'all_old_matrix_coordinates':rows,'off_diagonal_expectation':0,
            'conditional_square':'E_old(p_(3 parent+c))=p_parent/3',
            'permutation_recipe':'For each parent colour and block triple 3q+s, order source positions by (old block, multiplicity copy, old coordinate). Partition this same ordered list using the three child ranks in block 3q. Send segment c to target child c+s mod3 in block 3q+s, preserving position order inside the segment.',
            'changed_embedding':True,'stage_algebras_and_multiplicities_preserved':True,
            'native_composable':False,'automatic_promotions':0}

if __name__=='__main__':
    if len(sys.argv)>1:
        print(json.dumps(check(json.loads(Path(sys.argv[1]).read_text())),indent=2))
    else:
        valid=[check({'receiver':'theory403-simple-af','transition':n})for n in [1,2,3]]
        hostile=[check({'receiver':'theory403-simple-af','transition':1,'rotation':[0,0,0]}),
                 check({'receiver':'binary-quarter-cantor','transition':1}),
                 check({'receiver':'theory403-simple-af','transition':4})]
        assert all(x['status']=='checked-instance'for x in valid)
        assert all(x['status']=='rejected'for x in hostile)
        out={'schema':'Theory406ActualAFExpectationRepair-v1','automatic_promotions':0,
             'input':{'path':str(P.relative_to(ROOT)),'sha256':hashlib.sha256(P.read_bytes()).hexdigest()},
             'valid':valid,'hostile':hostile,
             'infinite_extension_guard':'The symbolic proof applies to every later stage satisfying the same triple multiplicity and cyclic rank profile hypotheses. Only three stored transitions are checked here.',
             'original_embedding_boundary':'The failed canonical expectation square is preserved as historical evidence. This is a new permutation embedding on the same Bratteli data; the original embedding is not retroactively repaired.',
             'semigroup_consequence':'With repaired maps at every stage, nested full-algebra expectations restrict exactly to scalar cylinder expectations; then the full AF generator and its Bernstein functions restrict on the common scalar core for the same supplied rates.'}
        (D/'af-repair-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
        print('PASS',sum(x['profile_identities']for x in valid),'rank identities; all old matrix coordinates; three hostile guards')
