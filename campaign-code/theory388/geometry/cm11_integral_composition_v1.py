"""Declared matrix-algebra checker; this internal function does not authenticate
geometric provenance. The public cm11_guarded_service_v1.py pins the actual CM11
producer. Only the frozen actual input run has the stated geometric meaning.
"""
from sage.all import *
from pathlib import Path
import json
P=Path(__file__).parent

def compose(payload):
 if not isinstance(payload,dict)or payload.get('schema')!='theory388-CM11-order-pairing-v1':raise ValueError('literal marked CM11 producer schema required')
 G=matrix(QQ,payload['rosati_gram']);F=matrix(QQ,payload['divisor_action']);W=matrix(QQ,payload['curve_pairing_lattice_basis'])
 if G.nrows()!=25 or G!=G.transpose()or not G.is_positive_definite():raise ValueError('positive Rosati producer metric required')
 if F**5!=1 or F*G*F.transpose()!=G:raise ValueError('marked Frobenius isometry required')
 if W.rank()!=25 or W.denominator()!=1:raise ValueError('full integral curve pairing required')
 # Adjoint-stability of O makes ffdagger and fdagger f range through same norm set.
 L=W*G.inverse();assert L.inverse().denominator()==1
 H=L*G*L.transpose();T=L*F*L.inverse();assert H.denominator()==1 and T.denominator()==1
 I=(T-1).change_ring(ZZ).left_kernel().basis_matrix();N=sum([T**i for i in range(5)],zero_matrix(QQ,25));A=N.change_ring(ZZ).left_kernel().basis_matrix();B=I.stack(A)
 assert I*H*A.transpose()==0
 CF=matrix(QQ,payload['curve_fixed_basis']);IF=I*L
 oldI=matrix(QQ,payload['divisor_fixed_basis']);old_to_new=matrix(QQ,[IF.solve_left(r)for r in oldI])
 proj=N/5
 # A changed valid input is the enlarged actual pullback-divisor lattice L, not arbitrary SPD data.
 return dict(divisor_norm_lattice_basis=[[str(x)for x in r]for r in L],original_recipe_index=str(1/abs(L.det())),norm_gram=[[str(x)for x in r]for r in H],norm_gram_smith=list(map(int,H.change_ring(ZZ).elementary_divisors())),norm_gram_det=str(H.det()),norm_action=[[str(x)for x in r]for r in T],norm_fixed_basis_in_original_coordinates=[[str(x)for x in r]for r in IF],old_fixed_in_norm_fixed_index=str(abs(old_to_new.det())),norm_fixed_gram=[[str(x)for x in r]for r in I*H*I.transpose()],norm_fixed_augmentation_index=str(abs(B.det())),norm_fixed_augmentation_smith=list(map(int,B.change_ring(ZZ).elementary_divisors())),norm_reynolds_denominator=int(proj.denominator()),fixed_curve_norm_divisor_pairing=[[str(x)for x in r]for r in CF*IF.transpose()],fixed_pairing_smith=list(map(int,(CF*IF.transpose()).change_ring(ZZ).elementary_divisors())),orthogonal_rational_split=True,integral_direct_sum=bool(abs(B.det())==1))

if __name__=='__main__':
 import argparse
 ap=argparse.ArgumentParser();ap.add_argument('--input',default=str(P/'CM11-order-pairing-v1.json'));ap.add_argument('--output',default=str(P/'CM11-integral-composition-v1.json'));args=ap.parse_args();p=json.load(open(args.input));out=compose(p)
 import copy
 hostile=copy.deepcopy(p);old=json.load(open('campaign-code/theory387/geometry/CM11-special-orbits-v1.json'));hostile['rosati_gram']=old['cup_gram']
 try:compose(hostile);raise AssertionError('cup accepted')
 except ValueError as e:out['hostile_cup_rejected']=str(e)
 hostile=copy.deepcopy(p);hostile['divisor_action'][0][0]='2'
 try:compose(hostile);raise AssertionError('false Frobenius accepted')
 except ValueError as e:out['hostile_nonisometry_rejected']=str(e)
 out.update(schema='theory388-CM11-integral-composition-v1',automatic_promotions=0,authority='separately callable exact checker on marked actual producer',whole_NS_saturation=False,Chow_descent=False)
 Path(args.output).write_text(json.dumps(out,indent=2)+'\n');print({k:out[k]for k in ['original_recipe_index','old_fixed_in_norm_fixed_index','norm_gram_det','norm_fixed_augmentation_index','fixed_pairing_smith']})
