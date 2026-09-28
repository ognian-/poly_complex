"""Receiver-local obligation changes; unchanged branches remain visible."""
from theory257_adjudication import ROOT,install,json_data,file_sha

def build():
    rows=[]
    for name,before,after,left,path in [
      ('Fermat rational cycles','specific octic fourfold exhausted','all even Fermat8 dimensions have native block-CI cycle producers','general/deformed fibres; numerical basis and integral denominators','theory301-hodge.md'),
      ('metric fold fibre','positive-dimensional passive isoresponse fibres','finite addressed mass probes reconstruct exact native geometry','unknown incidence and noisy stability','theory301-metric.md'),
      ('probe complexity','new observations needed','arbitrary-list bound binomial(m,2)+1 and exact sharpness family','adaptive optimality and numerical design','theory301-metric.md'),
      ('native coefficient multiplication','endpoint-only right-K localizations not claimed closed','all-prefix native restricted graded tensor algebra, injective in every degree','full right-H and whole associated graded','theory301-native.md'),
      ('filtered coefficient lifting','commutative degree-zero K only','graded tensor presentation separates the missing filtered section','native commutation-corrected section and completion','theory301-native.md'),
      ('integral products','boundary correction still fails raw staircase','unchanged; no unsupported comparison constructed','coherent normalized or moved comparison','theory301-main-integration.md'),
      ('integral halves and graph columns','native integral and calibration debts','unchanged by rational block cycles','actual halves and absolute graph coordinates','theory301-main-integration.md'),
      ('RDIC compatible gauges and Heisenberg','finite compatible strata and continuous higher receiver','unchanged; active metric model supplies a new finite observer tool','literal simplicial and full chain-family comparison','theory301-main-integration.md'),
      ('search','134/140/54 literal boundary','137/143/54; activeinverse, finiteprobes and blockrecipe','no automatic source binding or learned-ranking improvement','theory301-search.md')]:
        rows.append({'obligation':name,'before':before,'after':after,'remaining':left,
                     'argument':{'path':path,'sha256':file_sha(ROOT/path)}})
    install('theory301-obligation-transitions.json',json_data({'rows':rows,
      'global_hard_obligations_discharged':0,'automatic_promotions':0}))

if __name__=='__main__':build()
