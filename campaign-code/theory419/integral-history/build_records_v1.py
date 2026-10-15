from pathlib import Path
import json,hashlib,sys,os
sys.path.insert(0,str(Path(__file__).parent));from family_specs_v1 import FAMILIES,MAP
D=Path(__file__).parent
cache={}
def pin(p):
 p=str(p)
 if p not in cache:
  b=Path(p).read_bytes();cache[p]={'path':p,'bytes':len(b),'sha256':hashlib.sha256(b).hexdigest()}
 return cache[p]
def save(n,z):(D/n).write_text(json.dumps(z,indent=2,ensure_ascii=False)+'\n')
op=json.load(open('campaign-code/theory419/root/opening/integral-history-portfolio-v1.json'));ci=op['complete_inputs'];port=json.load(open(ci['successor_test_portfolio']['path']))['tests'];own=op['ordinal_list']
assert sorted(MAP)==own
records=[]
for n,ks in MAP.items():
 fs=[FAMILIES[k]for k in ks];t=port[n-1];ev=[]
 for f in fs:
  for p in f['evidence']:
   pp=p if p.startswith('campaign-code/')else str(D/p)
   if pp not in[p['path']for p in ev]:ev.append(pin(pp))
 records.append(dict(id=f't419-integral-history-{n:02d}',ordinal=n,lane='integral-history',record_kind='scoped-result',actual_receiver=t['actual_receiver'],statement=' '.join(f['statement']for f in fs),construction=' '.join(f['statement']for f in fs),family_ids=ks,guards=[f['guards']for f in fs],remaining_operand=' '.join(f['remaining']for f in fs),next_exact_test=' '.join(f['next_test']for f in fs),evidence=ev,proof=pin(D/'derivations-v1.md'),authority_class='written-receiver-local-derivation-with-exact-computational-certificates',authority='advisory; universal polynomial, integral lattice and source-reconstructed local proofs are distinct from finite samples; no formal or native authority',source_ids=sorted(set(s for f in fs for s in f['sources'])),parent_commitment_ids=t.get('parent_commitment_ids',[]),full_current_test={'manifest':ci['successor_test_portfolio'],'json_pointer':f'/tests/{n-1}','full_record_preserved':True},completed_inputs='All root-qualified418 and earlier exact completed clauses are inputs. Only changed outputs here earn credit; repeated cup reconstruction and peer consumption earn zero duplicate execution credit.',current_qualifications=ci['mandatory_current_receiver_qualifications'],predecessor_producer_precedence=ci['predecessor_extra_current_producer_precedence'],full_parent_closed=False,full_original_predicate_closed=False,native_ports=[],native_composable=False,semantic_executable=False,root_adjudicated=False,automatic_promotions=0,root_adoption_required=True))
save('proposed-records-v1.json',{'schema':'Theory419IntegralHistoryProposedRecords-v1','records':records,'automatic_promotions':0})
save('family-receiver-passes-v1.json',{'schema':'Theory419IntegralHistoryFamilyReceiverPasses-v1','families':FAMILIES,'test_family_map':MAP,'automatic_promotions':0})
print('PASS32 receiver-local proposed records')
