"""Exact separately callable CM11 divisor lattice in a retained local polarization marking."""
from sage.all import *
import json,argparse,itertools,pathlib,sys
P=pathlib.Path(__file__).parent

def run(data):
 if set(data)!={'prime','coefficient_prime','marking'}:raise ValueError('exact input keys required')
 p=data['prime'];ell=data['coefficient_prime']
 if type(p)!=int or p not in [23,67]:raise ValueError('receiver prime must be23 or67')
 if type(ell)!=int or ell not in [2,23] or ell==p:raise ValueError('supported local coefficients are2 or23, different from receiver prime')
 if data['marking']!='retained-polarization-trace-generator':raise ValueError('retained compatible polarization marking required')
 K=CyclotomicField(11);z=K.gen();alpha=(z-z**-1)/11
 J=matrix(ZZ,10,10,lambda i,j:(alpha*z**(i-j)).trace());assert J.transpose()==-J and abs(J.det())==1
 B=J.inverse().change_ring(ZZ)
 def mul(a):return matrix(ZZ,10,10,lambda i,j:(a*z**j).list()[i] if i<len((a*z**j).list())else 0)
 old=json.load(open('campaign-code/theory380/geometry/cm11-integral-tate-probe-v1.json'))['rows'];old=next(r for r in old if r['prime']==p)
 F=matrix(ZZ,old['Frobenius_H1_power_basis_matrix']);assert F.transpose()*J*F==p*J and F*B*F.transpose()==p*B
 pairs=list(itertools.combinations(range(10),2))
 mats=[B]+[mul(1+z**k)*B*mul(1+z**k).transpose()-2*B for k in range(1,5)]
 assert all(M.transpose()==-M for M in mats)
 C=matrix(ZZ,45,5,lambda i,j:mats[j][pairs[i][0],pairs[i][1]])
 A=matrix(ZZ,old['integral_H2_fixed_operator']);assert A*C==0
 S=C.smith_form()[0];sf=[int(abs(S[i,i]))for i in range(5)];assert sf==[1]*5 and A.rank()==40
 # Same rank plus saturated ambient divisor lattice proves exact kernel equality.
 ker_mod=45-A.change_ring(GF(ell)).rank();cycle_mod=C.change_ring(GF(ell)).rank()
 return dict(status='PASS',prime=p,coefficient_prime=ell,marking=data['marking'],divisor_recipes=['Theta']+[f'(1+zeta^{k})^*Theta-2Theta'for k in range(1,5)],trace_pairing=[list(map(int,r))for r in J.rows()],theta_bivector=[list(map(int,r))for r in B.rows()],divisor_class_columns=[list(map(int,r))for r in C.rows()],exterior_basis=[list(x)for x in pairs],ambient_smith=sf,integral_frobenius_kernel_rank=5,divisor_lattice_equals_integral_fixed_lattice=True,fixed_mod_ell_rank=int(ker_mod),divisor_reduction_rank=int(cycle_mod),finite_fixed_noncycle_quotient_rank=int(ker_mod-cycle_mod),local_marking_existence_import='Perfect CM polarization; norm on unramified/split local CM units is onto. No original physical marking asserted.',whole_parent_closed=False,automatic_promotions=0)

if __name__=='__main__':
 a=argparse.ArgumentParser();a.add_argument('--input',required=True);args=a.parse_args()
 try:out=run(json.load(open(args.input)));code=0
 except (ValueError,TypeError,KeyError) as e:out=dict(status='GUARD-REJECTED',reason=str(e),automatic_promotions=0);code=2
 print(json.dumps(out,indent=2));sys.exit(code)
