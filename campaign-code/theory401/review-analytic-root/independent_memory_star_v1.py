"""Independent reconstruction of original-mark bases, one-step spans, and radial poles."""
from sage.all import QQ,ZZ,QQbar,RealIntervalField,matrix,vector,block_diagonal_matrix
from pathlib import Path
import json
D=Path(__file__).parent;R=RealIntervalField(180)
data=json.load(open('campaign-code/theory401/root/integral-retained-memory-output-v2.json'))
M=matrix(ZZ,json.load(open('campaign-code/theory393/root/experiments/double-periodic-cup-v1.json'))['full_marked_comparison']['columns'])
W=matrix.diagonal(QQ,[(1+QQ(i%3)/5)**2 for i in range(324)]);L=M[:,:81].transpose()*W*M[:,:81]
assert M.rank()==84 and M*vector([1]*81+[0]*4)==0
bases=[]
for row in data['nested']:
    S=matrix(ZZ,row['basis']);assert abs(S.det())==1 and S.inverse().denominator()==1
    U=block_diagonal_matrix(S,matrix.identity(ZZ,4));assert M*U*U.inverse()==M
    assert M*U*vector(ZZ,row['sole_relation'])==0
    assert S.transpose()*S==matrix(QQ,row['metric'])
    a=row['dimensions'][0];J=S[:,:a]
    read=(J.transpose()*J).inverse()*J.transpose()*S
    assert read[:,:a]==matrix.identity(QQ,a) and read[:,a:]!=0
    bases.append(dict(determinant=int(S.det()),average_denominator=int(read.denominator()),dimension=a))
spans=[]
for row in data['DPP_Krylov']:
    merged=row['merged'];seen={x for g in merged for x in g};old=merged+[[x] for x in range(81) if x not in seen]
    refined=[]
    for group in old:
        keep=[x for x in group if x in row['selected']]
        rem=[x for x in group if x not in row['selected']]
        if keep:refined.append(keep)
        if rem:refined.append(rem)
    J=matrix(QQ,81,len(refined),lambda i,j: int(i in refined[j]))
    assert J.rank()==row['join_rank'] and J.augment(L*J).rank()==81
    spans.append([int(J.rank()),81])

star=json.load(open('campaign-code/theory401/analytic/star-spectrum-output-v1.json'))['changed_exact_coincident_family']
radii=[1,3,5];mass=[QQ(1)/2,QQ(1)/4,QQ(1)/4];poles=[]
for entry in star['poles']:
    p=entry['frequency'];H=matrix(QQbar,4)
    for j in range(3):
        # e^(i p pi/(2 r_j)); algebraic trig at every saved integer pole.
        u=QQbar.zeta(4*radii[j])**p;c=(u+u.conjugate())/2;s=(u-u.conjugate())/(2*QQbar.gen())
        H[j,j]=c;H[j,3]=-1;H[3,j]=mass[j]*radii[j]*s
    null=4-H.rank();assert null==entry['radial_pole_dimension']
    poles.append(dict(frequency=p,radial_nullity=int(null)))
for root in star['radial_nonpole_roots']:
    lo,hi=map(QQ,root['frequency_interval'])
    def f(x):return sum(R(m*r)*(R.pi()*R(x)/(2*r)).tan() for m,r in zip(mass,radii))
    assert f(lo).upper()<0 and f(hi).lower()>0

# Evaluate all retained integer nodes in their declared operation order.
tapes=json.load(open('campaign-code/theory401/analytic/native-integer-tapes-v1.json'))['tapes'];nodes=0
for tape in tapes:
    for key,values in tape.items():
        if not key.endswith('_integer_tape'):continue
        vals=[]
        for node in values:
            args=[vals[k] for k in node['args']]
            if node['op']=='integer':value=int(node['value'])
            elif node['op']=='mul':value=args[0]*args[1]
            elif node['op']=='add':value=args[0]+args[1]
            elif node['op']=='sub':value=args[0]-args[1]
            else:raise AssertionError(node['op'])
            assert value==int(node['value']);vals.append(value);nodes+=1
assert nodes==2600
out=dict(schema='Theory401IndependentMemoryStar-v1',bases=bases,Krylov_one_step_ranks=spans,radial_full_boundary_matrix=poles,nonpole_brackets_checked=len(star['radial_nonpole_roots']),integer_nodes=nodes,original_boundary_chain_import_not_replayed=True,automatic_promotions=0,native_ports=0)
(D/'independent-memory-star-output-v1.json').write_text(json.dumps(out,indent=2)+'\n')
print('PASS',len(bases),'bases',len(spans),'Krylov spans',len(poles),'radial poles and',nodes,'integer nodes')
