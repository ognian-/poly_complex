"""Freeze exact pilots separately from the main/source-scoped proof authority."""
from theory257_adjudication import ROOT,file_sha,install,json_data
from theory265_hodge import surface_packet,product_dual_complex,produce_detector,detector
from theory265_inputs import make_sufficient_statistic,check_restricted_fold
from theory264_search import clean

def build():
    h=surface_packet()
    h['alternative_order']=product_dual_complex([(5*i+7)%36 for i in range(36)])
    h['complete_detector']=produce_detector([[0,1,0],[0,0,0],[0,0,0]],[0,0,7])
    h['complete_detection']=detector(**h['complete_detector'])
    p='../poly-assist/sources/arxiv/1809.05633/source/Limits_and_Singularities_of_Normal_Functions.tex'
    h.update(schema='Theory265HodgePilot-v1',source_pins={s:file_sha(ROOT/s) for s in
        (p,'theory265-hodge.md','apoly/theory265_hodge.py','apoly/theory264_plane_cover.py',
         'apoly/theory262_semistable.py','apoly/theory263_leaf_information.py','apoly/theory264_fisher.py')},
        authority='exact finite corroboration; geometry proved in main manuscript and regulator foundations source-scoped')
    install('theory265-hodge.json',json_data(clean(h)))
    context={'carrier_id':'t265-parameter-plane','support_ids':['00','10','01','11']}
    m={**context,'masses':[1,3,2,6],'features':[[0,0],[2,0],[0,3],[2,3]]}
    chart={**context,'columns':[[1,0]]}
    result=make_sufficient_statistic(m,chart)
    r={'schema':'Theory265ProducedInput-v1','measure':m,'chart':chart,'producer':result,
       'receiver':check_restricted_fold(m,result['statistic'],chart),
       'source_pins':{s:file_sha(ROOT/s) for s in ('theory265-inputs.md','apoly/theory265_inputs.py',
          'apoly/theory264_fisher.py','apoly/theory264_search.py')},'automatic_promotions':0,
       'authority':'named exact finite instance plus separately proved all-parameter theorem'}
    install('theory265-inputs.json',json_data(clean(r)))

if __name__=='__main__':build()
