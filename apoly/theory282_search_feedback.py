"""Execute the source-reviewed pole mechanism retrieved by the frozen search."""
import json
from fractions import Fraction
from theory257_adjudication import ROOT,install,json_data,file_sha
from theory213_mellin import fox_packet,separation_strip

def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def run():
    selected=json.loads((ROOT/'theory282-search-pinch-off.json').read_text())['reserved']['ids']
    assert 't250-tech-fox-ordered-pole-registry-v1' in selected
    rows=[]
    for name,a,r in [('separated',Fraction(1,5),3),('pinched',Fraction(0),3),('erased',Fraction(0),1)]:
        p=fox_packet(a=[(1-a,1)],b=[(0,1)]*r,m=r,n=1,contour='1/10',branch=0,
                     sector='abs(Im(Log z))<2pi for triple receiver',name=name)
        zero=[v for v in p['pole_registry']['occurrences'] if v['value']=='0']
        row={'case':name,'packet':p,'strip':separation_strip(p),
             'zero_sides':{s:sum(v['side']==s for v in zero) for s in ('left','right')}}
        rows.append(row)
    p=fox_packet(b=[(0,1)]*4,m=4,contour='1/10',branch=0,name='same-side-four')
    rows.append({'case':'same-side-four','packet':p,'strip':separation_strip(p),
      'zero_sides':{'left':4,'right':0}})
    assert rows[0]['strip']['contour_separates']
    assert not rows[1]['strip']['nonempty'] and rows[1]['zero_sides']=={'left':3,'right':1}
    assert not rows[2]['strip']['nonempty'] and rows[2]['zero_sides']=={'left':1,'right':1}
    assert rows[3]['strip']['nonempty'] and rows[3]['packet']['pole_registry']['maximum_multiplicity']==4
    assert rows[1]['packet']['pole_registry']['maximum_multiplicity']==4
    refs=['theory282-search-design.json','theory282-search-pinch-off.json','theory250-techniques.json',
          'apoly/theory213_mellin.py','theory213-higher-pole-residue-jets.md','theory282-mellin.md',
          'apoly/theory282_search_feedback.py']
    install('theory282-search-feedback.json',json_data({'schema':'Theory282SearchMechanismFeedback-v1',
      'pins':[pin(p) for p in refs],'cases':rows,'actual_local_checks':4,
      'finding':'same total pole multiplicity4 can be separated4+0 or pinched3+1; parameter order3 comes from independent analytic proof, not registry count4',
      'first_origin':'retrieved existing pole registry; target triple pinch was independently manually chosen before search',
      'atlas_record_to_port_binding':False,'production_native_rule_added':False,
      'automatic_promotions':0}))
    print({'actual_pole_packet_checks':4,'equal_multiplicity_hostile':True})
if __name__=='__main__':run()
