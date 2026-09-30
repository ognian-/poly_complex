"""Main-received declaration contacts: relevance, not historical theorem audits."""
import json
from collections import Counter
from theory257_adjudication import ROOT,install,json_data,file_sha

DIRECT={
 'Q1':{'P45201','T322-ROUTE-Hodge','t322-Hodge','T226-RESIDUAL-BENCHMARK-HODGE-GLOBAL-CYCLE-SPAN','T232-RESIDUAL-BENCHMARK-HODGE-GLOBAL-CYCLE-SPAN','T133-OPEN-08'},
 'Q2':{'P41424','P42505','P42504','coord-t228-primitive-mf','coord-t244-cone-hodge'},
 'Q3':{'P45246','t130-work-3930','t134-work-4380','T129-OPEN-07','T120-OPEN-FILTRATION-FLATNESS','T242-RESIDUAL-03'},
 'Q4':{'coord-t327-minimal-filling','P45266','P45251'},
 'Q5':{'T327-ROUTE-tropical','t327-tropical'},
 'Q6':{'t143-work-5538','P4670','RKRR-010','T143-WORK-5538'},
 'Q7':{'T327-ROUTE-rdic','t327-rdic','RnfmMetricSign','P14923'},
 'Q8':{'T327-ROUTE-specialization','t327-specialization','coord-t200-circle-limit'},
 'Q9':{'t180-profinite-completion','t180-completion-separator','t183-e-work-13146','P15650'},
 'Q10':{'tok-meta-h00103','P1094','ncd-p1093'},
 'Q11':{'T327-ROUTE-wave41','t327-wave41','T226-RESIDUAL-GREEN-LICENSE'},
 'Q12':{'eag-comparison-h10','CNL-WORK2-REPAIR-PROFILE-00001','CNL-WORK2-REPAIR-PROFILE-00002','CNL-WORK2-REPAIR-PROFILE-00008'}}
REASONS={
 'Q1':'Actual quadric antecedent and global cycle-span debts; new plane ideals/full cubic comparison require mathematics.',
 'Q2':'Primitive/full span contracts and other degree8 profiles do not identify the cubic class receiver; interval boundary unrelated.',
 'Q3':'Gauss-Manin, local cut and normalization obligations; none supplies the actual ambient ruled strip or scalar regularization.',
 'Q4':'Parent minimal-filling and complete-moment producer relevant; perfect-complex/Kahler rank coincidences not segment minima.',
 'Q5':'Parent marked isogeny lift useful; polygon counts and modular base changes do not supply phase-fibre Gysin.',
 'Q6':'Log/Tate/gauge comparison antecedents; blowup Chow dimensions do not realize this all-arity native action.',
 'Q7':'Actual mixed response and named metric-sign contracts relevant; incidence-only higher cell not an operator response.',
 'Q8':'Parent local-system cover and circle log limit useful; EML monodromy and toric Bell names not a nonabelian determinant.',
 'Q9':'Existing restricted-product lineage is an actual reopening, not a novel raw algebraic pattern; new native skyscraper plus Koszul-masking client strengthens it.',
 'Q10':'Inertia/root-stack contracts expose full-character guard; no global coarse bundle follows from names.',
 'Q11':'Actual smooth coordinate potential and effectivity boundary relevant; period frame is not Kummer metric operator.',
 'Q12':'Linear repair counts useful warning: rank profile is not a native filler; class-span/comparison holes need exact constructors.'}


def build():
    rows=[];pins={}
    for q in json.loads((ROOT/'theory328-source-probes.json').read_text())['questions']:
        for arm in ('metadata','reviewed_roles'):
            for c in q['result'][arm]['portfolio']:
                s=c['source'];assert file_sha(ROOT/s['path'])==s['sha256'];pins[s['path']]=s['sha256']
                rows.append({'question':q['id'],'arm':arm,'record_id':c['id'],'source':s,
                    'visible_passage':c['text'],
                    'verdict':'scoped antecedent, separator or open obligation' if c['id'] in DIRECT[q['id']] else 'partial thematic or nonresponsive declaration',
                    'reason':REASONS[q['id']],'underlying_proof_recertified':False,
                    'native_record_binding':False,'automatic_promotions':0})
    assert len(rows)==72
    install('theory328-source-adjudication.json',json_data({'schema':'Theory328SourceAdjudication-v1',
        'contacts':rows,'counts':dict(Counter(r['verdict'] for r in rows)),'source_pins':pins,
        'scope':'72 displayed declarations reviewed for relevance; not72 independent mathematical proof audits',
        'automatic_promotions':0}))
    print('PASS declaration relevance',Counter(r['verdict'] for r in rows))


if __name__=='__main__':build()
