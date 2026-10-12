"""Freeze literal receiver questions before any admitted public execution."""
from runtime_common_v1 import *
import argparse,copy

def main():
 ap=argparse.ArgumentParser();ap.add_argument('--config',required=True);args=ap.parse_args()
 cfg=read(args.config);reg=read(cfg['checked_source_services']['manifest']);old=read(read('theory386-baseline.json')['checked_services'])
 assert reg['schema']=='CheckedSourceServiceRegistry-v2' and reg['services'][:len(old['services'])]==old['services']
 rows=reg['services'][len(old['services']):];assert {r['id'] for r in rows}==set(GROUPS)
 analytic={r['service_id']:r for r in read('campaign-code/theory386/review-analytic/reviewed-service-contracts-v1.json')['services']}
 cases=[]
 def add(row,role,data,terminal=None,fixture=None):
  ident=row['id']+'--'+role;ref=write('inputs/'+ident+'.json',data)
  cases.append(dict(id=ident,service=row['id'],canonical_family=GROUPS[row['id']][0],question=GROUPS[row['id']][1],role=role,input=ref,expected_terminal=terminal or ('invalid' if role=='hostile' else 'validated'),fixture=fixture))
 for row in rows:
  for role in ['positive','changed','hostile']:
   ref=row.get(role+'_example',row.get(role+'_input'))
   if ref is None and row['id'] in analytic:ref=analytic[row['id']].get(role+'_input')
   assert ref,(row['id'],role)
   add(row,role,read(ref),fixture=ref)
 # Extra independent partial/negative receivers are visible before policy execution.
 byid={r['id']:r for r in rows}
 def pos(sid):return copy.deepcopy(read(next(c['input'] for c in cases if c['service']==sid and c['role']=='positive')))
 d=pos('t386-angular');d['q']='991/200';add(byid['t386-angular'],'unresolved-threshold',d,'useful-partial')
 p=write('inputs/missing-native-H1.json',dict(schema='UnsuppliedNativeGeometricH1Source-v1',source_maps=None,target='four actual rational geometric H1 maps'))
 cases.append(dict(id='missing-native-H1',service=None,canonical_family='missing-native-producer',question='Construct missing rational geometric H1 maps through native composition',role='hostile-native',input=p,expected_terminal='bounded-no-path',fixture=None))
 b=read('theory386-baseline.json')
 write('case-freeze-v1.json',dict(schema='Theory386RuntimeProspectiveCases-v1',status='FROZEN-BEFORE-PUBLIC-EXECUTION',baseline=pin('theory386-baseline.json'),repository_commit=b['repository_commit'],atlas=b['written_atlas'],grammar=b['written_grammar'],coordinates=b['coordinates'],inherited_registry=b['checked_services'],configuration=pin(args.config),registry=cfg['checked_source_services']['manifest'],root_admission=cfg['checked_source_services']['admission'],families=[dict(id=r['id'],canonical_family=GROUPS[r['id']][0],description=GROUPS[r['id']][1],input_schema=r['input_schema'],output_schema=r['output_schema'],implementation=r['implementation']) for r in rows],cases=cases,policies=['typed-schema-then-id','lexical-overlap-then-id'],checker_budget_per_question=1,blindness=False,training=False,learned_model=False,fixture_independence_claimed=False,automatic_promotions=0))
 print(json.dumps(dict(status='FROZEN',services=len(rows),cases=len(cases))))
if __name__=='__main__':main()
