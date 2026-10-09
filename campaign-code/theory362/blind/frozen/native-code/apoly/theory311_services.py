"""Named literal receivers; no implicit source-record binding or Chow solver."""
import json
from hashlib import sha256
from theory257_adjudication import ROOT,file_sha

# Filled only after independent mathematical review freezes the packet set.
DEPENDENCY_SHA='272099d1d645a62535b624ed170df0a058642a6b05d9e895fe32ddce320bf6db'
def verify():
    raw=(ROOT/'theory311-runtime-dependencies.json').read_bytes()
    if sha256(raw).hexdigest()!=DEPENDENCY_SHA:raise ValueError('changed runtime dependency closure')
    for p in json.loads(raw)['pins']:
        if file_sha(ROOT/p['path'])!=p['sha256']:raise ValueError('changed dependency: '+p['path'])
def packet(name):
    verify();return json.loads((ROOT/('theory311-'+name+'.json')).read_text())
def exact(value,fields,coefficient,receiver):
    if type(value) is not dict or set(value)!=set(fields):raise ValueError('exact literal fields required')
    if value['coefficient']!=coefficient or value['receiver']!=receiver:raise ValueError('wrong coefficient or native receiver')
def cycle(value):
    from theory311_hodge import RECEIVER,compile_cycle_recipe
    exact(value,['coefficient','receiver','beta','left','right'],'Q',RECEIVER);verify()
    if type(value['left']) is not str or type(value['right']) is not str:raise ValueError('literal channels required')
    return {'status':'constructed','output_kind':'guarded-correspondence-recipe',
      **compile_cycle_recipe(value['beta'],value['left'],value['right'],receiver=RECEIVER,coefficient='Q')}
def minimum(value):
    exact(value,['coefficient','receiver','parity_hex'],'Z','actual-octic-five-new-minimum-orbits')
    p=packet('residual')
    if type(value['parity_hex']) is not str:raise ValueError('literal full parity address required')
    for orbit in p['orbits']:
        for row in orbit['orbit']:
            if row['full_parity_hex']==value['parity_hex']:
                e=orbit['exact_lower_exclusion']
                if not(e['complete'] and e['negative_answer_certified'] and not e['vectors_twice']):raise ValueError('complete exclusion required')
                return {'status':'constructed',**row,'proof':'theory311-residual.md',
                  'scope':'only this registered full native orbit class; no cycle effectivity','automatic_promotions':0}
    raise ValueError('unregistered class, no minimum claim')
def ports(value):
    exact(value,['coefficient','receiver','case','ports'],'Z','changed-native-K7-integral-metric')
    verify()
    from theory311_metric_service import changed_receiver_port_certificate
    return {'status':'constructed',**changed_receiver_port_certificate({'coefficient':'Z','receiver':value['case'],'ports':value['ports']})}
def boundary(value):
    exact(value,['coefficient','receiver','root_index'],'Q','named-five-nodal-Prym-boundaries')
    if type(value['root_index']) is not int or value['root_index'] not in range(5):raise ValueError('literal fifth-root index0..4 required')
    p=packet('prym')
    return {'status':'constructed','output_kind':'guarded-boundary-correspondence-recipe',
      'root_index':value['root_index'],'zeta_definition':'exp(2*pi*i*root_index/5)',
      'normalized_quartic_coefficients':p['quartic_coefficients_descending'],
      'native_quartic_coefficient_zeta_pairs':[[1,0],[5,1],[10,2],[10,3],[5,4]],
      'scaling_from_normalized_to_native':{'u':'zeta*t','w':'zeta^2*v'},
      'j':p['j'],'pivot':p['even_component_pivot'],'normalization_multiplier':p['normalization_multiplier'],
      'normalization_recipe':{'u':'Q*j_a','v':'2*p_b*Q','U':'A_prime*u','V':'v*B_prime',
        'identities':['v*u=1','u*v=Q','U*V=D_i'],
        'premises':['inherited rational Chow retract A_prime,B_prime with transfer16',
          'chosen component inclusions and projections in common isogeny coordinates',
          'two-sided group invariance and faithful Tate or h1 block',
          'finite-dimensional absolute curve nilpotence']},
      'proof':'theory311-prym.md',
      'odd_target':p['odd_target'],'good_reductions':p['good_reductions'],
      'scope':'actual inherited family, rational cycles and chosen torsor origins; not expanded Fourier cycles or an octic bridge',
      'automatic_promotions':0}
