from pathlib import Path
import json
D=Path(__file__).parent
contracts={
 'SIntegerKernel':dict(ring='Z[1/2]',prime=5,coefficient='Z',presentation=[22,31],H1_torsion=[5,5,15]),
 'JointNativeSelector':dict(source='original conditional h',selector_denominator=81,retained_state=True,clock='primitive machine steps',law='two independent Bernoulli4/9'),
 'WeightedResidue':dict(carrier='original U',coefficient='R',weight_alpha=3,domain='maximal weighted Hodge form'),
 'ActualPFModule':dict(receiver='actual-labelled-interleaved-PF-AF',component=3,copy_order=[0,2,4,1,3,5],state='retained PF base density',output='matrix-valued H-observable')}
def admit(kind,x):
 if kind not in contracts:raise ValueError('unknown registered receiver')
 if x!=contracts[kind]:raise ValueError('receiver identity, field, order, state, domain or clock mismatch')
 return dict(status='identity-guard-accepted',mathematical_promotion=False)
rows=[]
for kind,c in contracts.items():
 rows.append(dict(kind=kind,input=c,result=admit(kind,c)))
 key={'SIntegerKernel':'ring','JointNativeSelector':'clock','WeightedResidue':'domain','ActualPFModule':'copy_order'}[kind];bad=dict(c);bad[key]={'SIntegerKernel':'Z','JointNativeSelector':'original physical time','WeightedResidue':'minimal weighted Hodge core','ActualPFModule':list(range(6))}[kind]
 try:admit(kind,bad);raise AssertionError('hostile incorrectlyaccepted')
 except ValueError as e:rows.append(dict(kind=kind,input=bad,result=dict(status='rejected',reason=str(e))))
out=dict(schema='Theory397CurrentReceiverIdentityFieldContracts-v1',literal_source=23,contracts=contracts,changed_probes=rows,boundary='Theseexactfieldchecksconditioncandidateexecution; theydonotprovearesearchresult orreplacepublicsearchranking. Rootownssearchbackendandtrajectoryevaluation.',search_terms={k:' '.join(str(v)for v in c.values())for k,c in contracts.items()},prospective_search='prospective-search-v1.json contains actualatlas/corpusquestionsearchbeforeconstructors; thisguardpacketaddsnewcurrentreceiverfieldsafterdiscoveries.',automatic_promotions=0)
(D/'receiver-identity-guards-v1.json').write_text(json.dumps(out,indent=2)+'\n');print('fourtypedreceiverpositive andfourhostilerejections')
