"""Chern correction and support uniqueness, never a fabricated geometric input."""
from copy import deepcopy
from theory317_transfer import rational
from theory257_adjudication import ROOT,install,json_data,file_sha

def fixture():
    return {'receiver':'rank-two-Chern-root-and-support-check','coefficient':'Q',
      'dimension':4,'codimension':2,'omitted_dimension':0,'twist':3,
      'root1':'2','root2':'-2','line_class':'1'}

def receive_packet(p):
    if type(p) is not dict or set(p)!=set(fixture()):raise ValueError('exact Chern/support fields')
    if p['receiver']!=fixture()['receiver'] or p['coefficient']!='Q':raise ValueError('formal Chern/support receiver only')
    n,k,d,m=(p[x] for x in ('dimension','codimension','omitted_dimension','twist'))
    if any(type(x) is not int for x in (n,k,d,m)) or not(1<=k<=n<=20 and 0<=d<n and 0<=m<=100):raise ValueError('bounded integer support data')
    a,b,h=(rational(p[x]) for x in ('root1','root2','line_class'))
    c1=a+b;c2=a*b;shift=m*h;twisted=(a+shift)*(b+shift)
    mixed=shift*c1;square=shift*shift
    assert twisted==c2+mixed+square
    return {'schema':'NativeChernSupportCheck-v1','input':deepcopy(p),
      'c1':str(c1),'c2':str(c2),'twisted_c2':str(twisted),
      'mixed_correction':str(mixed),'divisor_square_correction':str(square),
      'untwisted_c2':str(twisted-mixed-square),
      'dimension_inequality_for_unique_Chow_extension':d<n-k,
      'actual_geometric_producer_supplied':False,'cycle_constructed_by_this_service':False,
      'authority':'exact Chern-root evaluation and support criterion; geometric theorem conditional on actual maps and bundle',
      'automatic_promotions':0}

if __name__=='__main__':
    r=receive_packet(fixture());assert r['dimension_inequality_for_unique_Chow_extension']
    bad=receive_packet({**fixture(),'dimension':2});assert not bad['dimension_inequality_for_unique_Chow_extension']
    general=receive_packet({**fixture(),'root2':'1'});assert general['mixed_correction']=='9'
    install('theory319-producer.json',json_data({'schema':'Theory319Producer-v1','normalization_check':r,
      'removed_point_surface_hostile':bad,'mixed_term_control':general,
      'proof':{'path':'theory319-producer.md','sha256':file_sha(ROOT/'theory319-producer.md')},
      'scope':'conditional written Chow construction; finite companion has no geometric input binding',
      'automatic_promotions':0}))
    print('PASS Chern correction and codimension-sensitive uniqueness')
