"""Finite exact Laurent-form receiver; residue-free is not inferred from closedness."""
from fractions import Fraction as Q
from copy import deepcopy
from theory317_spectral import rational
from theory257_adjudication import ROOT,install,json_data,file_sha
def intvec(v,n,limit):
    if type(v) is not list or len(v)!=n or any(type(x) is not int or abs(x)>limit for x in v):raise ValueError('bounded literal integer vector')
    return v
def receive_packet(p):
    if type(p) is not dict or set(p)!={'coefficient','receiver','basis','terms'}:raise ValueError('exact Laurent packet')
    if p['coefficient']!='Q' or p['receiver']!='two-torus-finite-isogeny-Laurent-forms':raise ValueError('characteristic-zero declared torus receiver')
    B=p['basis']
    if type(B) is not list or len(B)!=2:raise ValueError('two by two basis')
    B=[intvec(r,2,16) for r in B];d=B[0][0]*B[1][1]-B[0][1]*B[1][0]
    if not d:raise ValueError('full-rank character lattice')
    def inv(v):return [Q(B[1][1]*v[0]-B[0][1]*v[1],d),Q(-B[1][0]*v[0]+B[0][0]*v[1],d)]
    terms=p['terms']
    if type(terms) is not list or len(terms)>32:raise ValueError('bounded term list')
    acc={}
    for t in terms:
        if type(t) is not dict or set(t)!={'exponent','coefficients'}:raise ValueError('exact Laurent term')
        m=tuple(intvec(t['exponent'],2,16));v=t['coefficients']
        if type(v) is not list or len(v)!=2:raise ValueError('two dlog coefficients')
        a=list(map(rational,v));acc[m]=[x+y for x,y in zip(acc.get(m,[Q(0),Q(0)]),a)]
    descended=[];primitives=[];res=[Q(0),Q(0)];defects=[]
    for m,a in sorted(acc.items()):
        if not any(a):continue
        r=inv(m)
        if any(x.denominator!=1 for x in r):raise ValueError('noninvariant character outside declared lattice')
        b=inv(a);defect=m[0]*a[1]-m[1]*a[0]
        descended.append({'exponent':[int(x) for x in r],'coefficients':list(map(str,b))})
        if defect:defects.append({'exponent':list(m),'wedge_coefficient':str(defect)})
        elif m==(0,0):res=a
        else:
            j=0 if m[0] else 1;c=a[j]/m[j]
            primitives.append({'exponent':[int(x) for x in r],'coefficient':str(c)})
    closed=not defects
    return {'schema':'NativeLaurentPrimitiveDescent-v1','input':deepcopy(p),'cover_degree':abs(d),
      'closed':closed,'closedness_defects':defects,'descended_form':descended,
      'residue_source':list(map(str,res)),'residue_target':list(map(str,inv(res))),
      'global_primitive_exists':closed and not any(res),
      'exact_part_primitive':primitives if closed else None,
      'period_normalization':'2*pi*i times residue; primitive criterion over complex torus',
      'automatic_promotions':0}
def fixture():return {'coefficient':'Q','receiver':'two-torus-finite-isogeny-Laurent-forms',
  'basis':[[1,0],[1,2]],'terms':[{'exponent':[1,1],'coefficients':[1,1]},{'exponent':[0,2],'coefficients':[0,2]}]}
def certificate():
    good=receive_packet(fixture());bad=receive_packet({**fixture(),'terms':[{'exponent':[0,0],'coefficients':[1,0]}]})
    assert good['global_primitive_exists'] and bad['closed'] and not bad['global_primitive_exists']
    assert bad['residue_target']==['1','-1/2']
    nc=receive_packet({**fixture(),'terms':[{'exponent':[1,1],'coefficients':[1,0]}]})
    assert not nc['closed']
    return {'schema':'Theory317Laurent-v1','exact':good,'period_obstruction':bad,'nonclosed':nc,
      'all_dimensional_argument':'monomialwise closedness and nonzero-exponent primitive; n residues survive',
      'automatic_promotions':0}
if __name__=='__main__':
    out=certificate();out['producer']={'path':'apoly/theory317_quotient.py','sha256':file_sha(ROOT/'apoly/theory317_quotient.py')}
    install('theory317-quotient.json',json_data(out));print('PASS invariant Laurent descent and period obstruction')
