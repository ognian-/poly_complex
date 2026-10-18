"""Record explicit root source associations and bounded execution judgments."""
from prepare_adjudication_v1 import D,read,pin,put,auth

MAP={
 'root:0':['root-C49-actual-canonical-representation'],
 'root:1':['root-C49-rational-projectors-CM15-boundary'],
 'root:2':['root-octic-universal-excess-locus'],
 'analytic:0':['analytic-cm'],
 'analytic:1':['analytic-entropy','analytic-npt'],
 'analytic:2':['analytic-af'],
 'analytic:3':['analytic-pd'],
 'analytic:4':['analytic-bits'],
 'analytic:5':['analytic-gamma'],
 'geometry:0':['geometry-theta'],
 'geometry:1':['geometry-theta'],
 'geometry:2':['geometry-conic','geometry-support'],
 'geometry:3':['geometry-conductor-resolution'],
 'geometry:4':['geometry-cm11'],
 'geometry:5':['geometry-cm19'],
 'geometry:6':['geometry-filtered-crystal'],
 'integral-history:0':['integral-localization'],
 'integral-history:1':['integral-connection'],
 'integral-history:2':['integral-machine'],
 'integral-history:3':['integral-unit'],
 'integral-history:4':['integral-localization'],
 'integral-history:5':['integral-localization']}

def main():
    selected=D/'publication-engineering/root-inputs-v1/selected-records-input.json'
    a=read(D/'publication-engineering/source-normalization-admission-template-v5.json')
    a.update(root_adjudicated=True,adjudicated_by='root',selection=pin(selected))
    assert a['implementation']==pin(D/'publication-engineering/prepare_source_inputs_v4.py')
    aliases={
      'Huybrechts-K3-RR-pencil':'huybrechts-k3-nef-pencil-proposition3.10',
      'Kani-graph-divisor-2609.23941':'2609.23941v1',
      'Milne-AV-weight1':'Milne-Abelian-Varieties-Cor5.3',
      'Pridham-1208.3111v4':'Pridham1208.3111v4',
      'candelori-1712.02437':'candelori-1712.02437-SIGMA2018'}
    a['aliases'].update(aliases)
    a['application_records']={k:['t433-'+r for r in rs]for k,rs in MAP.items()}
    a['application_execution']={k:k not in ['root:2','geometry:6']for k in MAP}
    q=put('source-hypothesis-qualification-v1.json',auth(dict(schema='Theory433RootSourceHypothesisQualification-v1',
      mathematical_adjudication=pin(D/'root/mathematical-adjudication-v1.json'),receiver_qualifications=pin(D/'root/receiver-qualifications-v1.json'),
      source_locator_correction=pin(D/'publication-engineering/source-locator-qualification-v1.json'),
      explicit_alias_additions=aliases,
      identity_boundary='Aliases identify the same work, not interchangeable source bytes or theorem versions. Every actual source-body digest and anchor remains in its application; the Candelori arXiv and SIGMA versions remain separately pinned.',
      decisions=[
       dict(application='root:2',execution=False,reason='Shioda-Katsura comparison motivates excess or moving images; no Segre contribution or new source construction has been executed.'),
       dict(application='geometry:6',execution=False,reason='Positive-characteristic Ree source has no supplied adapter to the actual characteristic-zero filtered receiver.'),
       dict(application='integral-history:1',execution=True,reason='Unlike the earlier comparison-only campaign, the actual complete radial metric now satisfies all explicit local approximate-action/sewing hypotheses, with quantitative constants and hostile norm correction. Global gluing and original metric comparisons remain.'),
       dict(application='integral-history:5',execution=True,outcome='failed-direct-adapter',reason='Actual degree-zero and differential obstruction executes and rejects the direct Omega-module binding. This is an attempted source adaptation with a rigorous obstruction, not a successful filtered geometric construction.'),
       dict(application='geometry:3',execution=True,outcome='finite-receiver-adapter-and-global-gap',reason='Actual dual trace numerators are constructed and compared against the precise global source target; the four missing global maps remain. No semiregularity transfer to all16 directions is admitted.')],
      other_rows='The other seventeen rows have the explicit bounded constructions or proofs in the reviewed author packets. Source rows and repeated consumers are not independent research families.',
      counts=dict(application_rows=22,execution_associated_rows=20,comparison_only_rows=2,successful_global_benchmark_transfers=0),
      new_native_rules=0,new_formal_proofs=0)))
    a['source_hypothesis_qualification']=q
    assert set(a['application_records'])==set(a['application_execution'])==set(MAP)
    put('source-normalization-admission-v1.json',a)
    print('ROOT-SOURCE-ADMITTED22ROWS20EXECUTION-ASSOCIATED2COMPARISON')

if __name__=='__main__':main()
