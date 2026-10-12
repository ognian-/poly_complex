from pathlib import Path
from fractions import Fraction as Q
from hashlib import sha256
import json
D=Path(__file__).resolve().parent;records=json.load(open(D/'candidate-records-v1.json'));families=[]
for r in records:
 group='source376-control-register-projective'if any(x in r['id']for x in('376','projective'))else r['canonical_family']
 families.append(dict(record_id=r['id'],mathematical_family=group,question=r['consumes_test'],evidence=r['evidence'],admissible_authority='proposal-only-until-root-review',guarded_partial=r['remaining_operand']))
t=Q(47,100);old=min(8*t/69,4*(1-t)/39);new=min(8*t/69,4*(1-t)/41)
out=dict(schema='Theory384IntegralTrajectoryAdvisory-v1',records=families,effective_sample_size=len(set(x['mathematical_family']for x in families)),companion_binding_rows_not_independent_examples=True,temporal_holdout='No untouched prospective holdout evaluated by this lane; allnew384 examples were usedinconstruction. Rootmaypartition frozenprecedessor/current families with chronology retained.',whole_lineage_holdout='No crosslineage generalization claim; group allsource376/projective/lengthcompanions together.',hostile_abstention=['Forbidden tabletuple rejectedbefore arithmetic','Nontrivialcharacter rejectsordinaryp chainmap','Index8 rationalboundary isnotintegralsaturation','Equalprojectivepairs rejectnaivevariablepower','Widerweightedendpoint39/80 rejectedtheproposedextension'],equal_checker_budget=dict(receiver='t=47/100, originalweightedWork2',checker_calls_each=2,symbolic_baseline_sectors=['zero','n0=-1,n41=1'],new_manual_proposal_sectors=['zero','n1=-1,n40=1'],baseline_radius=str(old),new_radius=str(new),gain=str(old-new),status='in-sample manual construction comparison, not learned gain or held-out success'),leakage_audit='Constructor choices saw predecessorresults; changedendpoint47/100 wasselected aftera failedwiderbound. Do not labelit a blindor temporalholdout.',learned_model_trained=False,return_conditioned_or_RL_ready=False,native_ports=0,automatic_promotions=0)
(D/'trajectory-advisory-v1.json').write_text(json.dumps(out,indent=2))
