"""Independent algebra and rational controls for the changed analytic receivers.

The ray inverse Jacobian is constructed first; the claimed radial energy tensor
is then recovered from it. Computations are corroboration, not analytic proof.
"""
from pathlib import Path
from itertools import product, combinations
import json
from sage.all import QQ, PolynomialRing, matrix, vector, identity_matrix, RealIntervalField

OUT = Path(__file__).resolve().parent
P = PolynomialRing(QQ, names=['t','z0','z1','z2','k00','k01','k02','k03','k11','k12','k13','k22','k23','k33'])
v = P.gens()
t, z = v[0], vector(P, v[1:4])
kk = v[4:]
K = matrix(P, [[kk[0],kk[1],kk[2],kk[3]], [kk[1],kk[4],kk[5],kk[6]],
               [kk[2],kk[5],kk[7],kk[8]], [kk[3],kk[6],kk[8],kk[9]]])
Q = P.fraction_field()
a = QQ(1)/6
energy_checks = []
for j in range(4):
    axes = [i for i in range(4) if i != j]
    summed = matrix(Q,3,3)
    branch_results = []
    for sign in [-1,1]:
        # Coordinates x=c+t(y-c), not the submitted C matrix.
        differential = matrix(Q,4,4)
        for r,axis in enumerate(axes):
            differential[axis,r] = t
            differential[axis,3] = z[r]
        differential[j,3] = sign*a
        inverse_transpose = differential.inverse().transpose()
        angular_gradient = inverse_transpose.matrix_from_rows_and_columns(list(range(4)),[0,1,2])
        scaled = t*angular_gradient
        reconstructed = scaled.transpose()*K*scaled
        summed += reconstructed
        assert differential.det()**2 == a*a*t**6
        branch_results.append({'sign': sign, 'Jacobian_squared': str(differential.det()**2)})
    target = 2*(K.matrix_from_rows_and_columns(axes,axes) + K[j,j]*(z.column()*z.row())/(a*a))
    assert summed == target
    energy_checks.append({'normal_axis':j, 'tangential_axes':axes, 'from_inverse_ray_Jacobian':True,
                          'branch_checks':branch_results, 'M_verified':True})

# A different finite Markov witness than the author's three-state example.
Pm = identity_matrix(QQ,4)
for i,w in enumerate([QQ(1)/12, QQ(1)/6, QQ(1)/4]):
    Pm[i,i] -= w
    Pm[i+1,i+1] -= w
    Pm[i,i+1] += w
    Pm[i+1,i] += w
J = matrix(QQ, [[1,0],[1,0],[0,1],[0,1]])
E = J.transpose()/2
D = E*Pm*Pm*J - (E*Pm*J)**2
assert E*J == identity_matrix(QQ,2)
assert D*vector(QQ,[1,1]) == 0 and D != 0
assert D.is_symmetric() and D[0,0] > 0 and D.det() == 0
assert any(D[i,j]<0 for i in range(2) for j in range(2))

# Reconstruct the actual face orbit directly, including repetitions among 81 translations.
faces = [(j,*p) for j in range(4) for p in product(range(3),repeat=4)]
selected = {(3,2,2,2,k) for k in range(3)}
translated = []
for shift in product(range(3),repeat=4):
    translated.append(frozenset((f[0],*((f[i+1]+shift[i])%3 for i in range(4))) for f in selected))
distinct = sorted(set(translated),key=lambda x:sorted(x))
assert len(faces)==324 and len(distinct)==27
counts = [translated.count(s) for s in distinct]
assert counts == [3]*27
states = [[QQ(3)/4+(27 if f in s else 0) for f in faces] for s in distinct]
assert all(sum(r)/324==1 for r in states)
assert all(sum(x*x for x in r)/324==QQ(123)/16 for r in states)
mean = [sum(r[i] for r in states)/27 for i in range(324)]
assert set(mean)=={QQ(3)/4, QQ(7)/4}
assert sum(x*x for x in mean)/324==QQ(19)/16
planes = {('grid',j,QQ(k)/3) for j in range(4) for k in range(3)}
for center in product([QQ(1)/6,QQ(1)/2,QQ(5)/6],repeat=4):
    for j,k in combinations(range(4),2):
        for sign in [-1,1]:
            intercept = center[j]+sign*center[k]
            intercept = intercept-intercept.floor()
            planes.add(('diagonal',j,k,sign,intercept))
assert len(planes)==48
assert 48*4*27**2==139968

# The submitted actual 512 parameters, independently evaluated with outward intervals.
RI = RealIntervalField(192)
eps, end = QQ(1)/2**20, QQ(16)
grid = [RI(2)**(RI(-20)+RI(3)*i/64) for i in range(513)]
weights = [((-grid[i]).exp()-(-grid[i+1]).exp())/2 for i in range(512)]
scales = [3/(4*grid[i]*grid[i+1]) for i in range(512)]
assert all(w.lower()>0 and c.lower()>0 for w,c in zip(weights,scales))
delta = 3*RI(2).log()/64
value_bound = 4*(delta/2+RI(eps)/2*(1+3/(4*RI(eps)**2)).log()+RI(eps)
                  +(-RI(end)).exp()/2*(1+3/(4*RI(end)**2)).log())
derivative_bound = 4*(delta/8+(RI(eps)+(-RI(end)).exp())/2)
assert value_bound.upper()<QQ(66)/1000 and derivative_bound.upper()<QQ(16248)/1000000
assert QQ(55)/12*(1-QQ(25)/2/2**23)>QQ(9)/2
assert QQ(9)/2-QQ(3)/8==QQ(33)/8
p0 = QQ(1140)*2**9/(5**9-1139*2**9)
assert 1-p0 == QQ(786277)/1369957

def interval(x):
    return {'lower':str(x.lower().exact_rational()),'upper':str(x.upper().exact_rational())}

receipt = {'schema':'Theory374IndependentAnalyticExactReconstruction-v1','status':'PASS',
           'radial_energy':energy_checks,'face_probability_mass':'1/324','face_Lebesgue_density':'1/12',
           'independent_four_state_defect':[[str(x) for x in row] for row in D.rows()],
           'defect_positive_Hilbert_nonpositive_map':True,
           'actual_orbit':{'distinct':27,'G81_multiplicity':3,'atom_squared_L2':'123/16',
                           'mean_squared_L2':'19/16','partition_planes':48,'translation_upper':139968},
           '512_parameters_positive':True,'u4_X1_value_bound':interval(value_bound),
           'u4_b1_damped_derivative_bound':interval(derivative_bound),
           'boundary_derivative_difference_lower':'33/8','free_beta0':str(1-p0),
           'authority':'exact rational/polynomial and outward numerical controls; written analytic proof reviewed separately',
           'automatic_promotions':0}
(OUT/'exact-reconstruction-v1.json').write_text(json.dumps(receipt,indent=2,sort_keys=True)+'\n')
print(json.dumps({'status':'PASS','radial_axes':4,'independent_defect':str(D),
                  'orbit':27,'planes':48,'value_bound':str(value_bound),'derivative_bound':str(derivative_bound)}))
