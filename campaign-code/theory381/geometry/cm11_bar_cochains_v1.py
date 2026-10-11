"""Exact normalized continuous CM11 group cochains through degree two.
Polynomials are functions on Z_l^10, not functions on (Z/l)^10.
"""
import argparse,json,pathlib,sys
P=pathlib.Path(__file__).parent

def run(d):
 if set(d)!={'prime','modulus','group_domain','i','j','g','h'}:raise ValueError('exact input keys required')
 p,m,i,j=d['prime'],d['modulus'],d['i'],d['j']
 if type(p)!=int or p not in (23,67):raise ValueError('actual CM11 primes23/67 only')
 if type(m)!=int or m<2 or m>256 or m&(m-1):raise ValueError('modulus is2^n with1<=n<=8')
 if d['group_domain']!='Z_2^10':raise ValueError('continuous group must be Z_2^10; binomial functions need higher residues')
 if type(i)!=int or type(j)!=int or not 0<=i<j<10:raise ValueError('ordered exterior indices required')
 g,h=d['g'],d['h']
 if any(type(v)!=list or len(v)!=10 or any(type(x)!=int or abs(x)>2**20 for x in v)for v in[g,h]):raise ValueError('g,h are ten bounded integer representatives')
 r=next(x for x in json.load(open('campaign-code/theory380/geometry/cm11-integral-tate-probe-v1.json'))['rows']if x['prime']==p);F=r['Frobenius_H1_power_basis_matrix']
 pairs=[(a,b)for a in range(10)for b in range(a+1,10)]
 diag=[-F[k][i]*F[k][j]for k in range(10)]
 cross=[-F[b][i]*F[a][j]for a,b in pairs]
 wedge=[F[a][i]*F[b][j]-F[b][i]*F[a][j]for a,b in pairs]
 def H(v):return sum(c*x*(x-1)//2 for c,x in zip(diag,v))+sum(c*v[a]*v[b]for c,(a,b)in zip(cross,pairs))
 pull=sum(F[k][i]*g[k]for k in range(10))*sum(F[k][j]*h[k]for k in range(10))
 ext=sum(c*g[a]*h[b]for c,(a,b)in zip(wedge,pairs))
 differential=H(h)-H([x+y for x,y in zip(g,h)])+H(g)
 assert pull-ext==differential
 return dict(status='PASS',prime=p,modulus=m,group_domain=d['group_domain'],cochain_basis_pair=[i,j],homotopy_binomial_coefficients=diag,homotopy_cross_coefficients=cross,exterior_pair_order=pairs,exterior_frobenius_column=wedge,evaluated_pullback=pull,evaluated_sorted_exterior=ext,evaluated_homotopy_differential=differential,integral_identity=True,residue_identity=(pull-ext-differential)%m==0,source_geometric_scope='Continuous bar model of actual CM11 multiplication-by2 etale tower; imported integral exterior cohomology and Cartan-Leray descent.',prismatic_or_native_claimed=False,automatic_promotions=0)

if __name__=='__main__':
 ap=argparse.ArgumentParser();ap.add_argument('--input',required=True);a=ap.parse_args()
 try:r=run(json.load(open(a.input)));code=0
 except(ValueError,KeyError,TypeError)as e:r=dict(status='GUARD-REJECTED',reason=str(e),automatic_promotions=0);code=2
 print(json.dumps(r,indent=2));sys.exit(code)
