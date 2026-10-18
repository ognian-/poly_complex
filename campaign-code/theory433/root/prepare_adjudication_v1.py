"""Transcribe reviewed root decisions; this does not publish or close a campaign."""
import json, hashlib, sys
from pathlib import Path
from adjudication_specs_v1 import QUALIFICATIONS, GEOMETRY_RECEIVERS, FAMILY_GROUPS

ROOT=Path(__file__).resolve().parents[3]
D=ROOT/'campaign-code/theory433'
sys.path.insert(0,str(D/'publication-engineering'))
from campaign_config_v3 import FILES

def read(p):
    p=Path(p); return json.loads((p if p.is_absolute() else ROOT/p).read_text())
def pin(p):
    p=Path(p); p=p if p.is_absolute() else ROOT/p
    b=p.read_bytes(); return dict(path=str(p.relative_to(ROOT)),bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def put(n,v):
    p=D/'root'/n; assert not p.exists(),str(p)
    p.write_text(json.dumps(v,ensure_ascii=False,indent=2)+'\n'); return pin(p)
def auth(v):
    return dict(v,root_adjudicated=True,adjudicated_by='root',automatic_promotions=0)

def main():
    assert len(sys.argv)==3 and sys.argv[1]=='--admit-reviewed-root-decisions'
    second=Path(sys.argv[2]); assert second.is_file()
    reviews=[pin(D/'review-root-geometry/advisory-v1.json'),pin(second),pin(D/'review-runtime/runtime-review-v1.json')]
    qual=put('receiver-qualifications-v1.json',auth(dict(schema='Theory433RootReceiverQualifications-v1',
      decisions=[dict(id=i,record_ids=['t433-'+r for r in ids],tests=[],decision=t)for i,ids,t in QUALIFICATIONS],
      independent_reviews=reviews,source_locator_correction=pin(D/'publication-engineering/source-locator-qualification-v1.json'))))
    rows=[]
    for role,fs in FILES.items():
        p=pin(D/fs['records'])
        for i,r in enumerate(read(p['path'])['records']):
            rows.append(dict(id=r['id'],decision='ADMIT-SCOPED-WITH-RECEIVER-QUALIFICATIONS',historical_candidate=dict(manifest=p,json_pointer='/records/'+str(i),full_record_preserved=True)))
    assert len(rows)==37
    covered={r for _,ids,_ in QUALIFICATIONS for r in ids}
    assert covered=={r['id'].removeprefix('t433-')for r in rows}
    math=put('mathematical-adjudication-v1.json',auth(dict(schema='Theory433MathematicalAdjudication-v1',status='ADMITTED-WITH-EXPLICIT-QUALIFICATIONS',
      method='Root receiver-local reading of literal derivations, exact source hypotheses, independent reconstructions and hostile controls. Advisory agreement itself confers no authority.',
      records=rows,receiver_qualifications=qual,independent_reviews=reviews,root_decision_specification=pin(D/'root/adjudication_specs_v1.py'),
      full_original_parent_closures=0,new_native_rules=0,new_native_interfaces=0,new_formal_proofs=0,
      novelty_boundary='Actual receiver constructions and source-scoped arguments are distinguished from known methods. No external priority certification or general Hodge algebraicity is claimed.')))
    a=read(D/'publication-engineering/normalization-admission-template-v5.json')
    assert a['configuration']==pin(D/'publication-engineering/campaign_config_v3.py')
    a.update(root_adjudicated=True,adjudicated_by='root',receiver_qualifications=qual,mathematical_adjudication=math,independent_reviews=reviews)
    for r in rows:
        ident=r['id']; a['record_families'][ident]=dict(id=ident,kind='software'if ident in ['t433-root-exact-ID-guard-preserving-retrieval','t433-root-C49-projector-useful-partial-trajectory']else'mathematical')
    for ids,name in FAMILY_GROUPS:
        for ident in ids:a['record_families']['t433-'+ident]=dict(id='t433-'+name,kind='mathematical')
    a['record_overrides']={r['id']:dict(callable_services=[])for r in rows}
    for short,receiver in GEOMETRY_RECEIVERS.items():a['record_overrides']['t433-geometry-'+short]['actual_receiver']=receiver
    a['record_overrides']['t433-analytic-npt']['actual_receiver']='The actual M27 direct-sum M27 conditional-marginal receiver, q=2/5, dephasing17/10 and reset1, extended to common-diagonal independent-coherence nonproduct corners.'
    a['record_overrides']['t433-analytic-bits']['actual_receiver']='A literal finite one-head unary multiplication table for selected actual Gamma exp-step numerator and denominator products; unread prefix and passive law registers retained.'
    services={'t433-root-C49-rational-projectors-CM15-boundary':['t433-C49-rational-graph-projector-checked-v1']}
    for short in ['cm','period','entropy','af','gamma','pd','physical','bits','npt']:services['t433-analytic-'+short]=['t433-'+short+'-checked-v1']
    actual=[r['id']for name in ['root/candidate-contracts-v1.json','analytic/candidate-contracts-v1.json']for r in read(D/name)['contracts']]
    assert sorted(v for ids in services.values()for v in ids)==sorted(actual)
    for ident,ids in services.items():a['record_overrides'][ident]['callable_services']=ids
    a['record_overrides']['t433-geometry-cm19']['additional_evidence']=[pin(D/'publication-engineering/source-locator-qualification-v1.json')]
    fam={r['id']for r in a['record_families'].values()};assert len(fam)==30
    put('normalization-admission-v1.json',a)
    print(json.dumps(dict(status='ROOT-ADJUDICATED',record_views=37,canonical_families=30,mathematical_families=28,software_families=2,services=10)))

if __name__=='__main__':main()
