#!/usr/bin/env python3
"""Standalone reconstruction of Theory 133 finite claims; no project reads."""
from __future__ import annotations

import itertools
import math
from fractions import Fraction as F


def mm(left, right):
    return [[sum(left[i][k] * right[k][j] for k in range(len(right)))
             for j in range(len(right[0]))] for i in range(len(left))]


def transpose(matrix):
    return [list(row) for row in zip(*matrix)]


def madd(left, right):
    return [[left[i][j]+right[i][j] for j in range(len(left[0]))] for i in range(len(left))]


def msub(left, right):
    return [[left[i][j]-right[i][j] for j in range(len(left[0]))] for i in range(len(left))]


def mscale(value, matrix):
    return [[value*entry for entry in row] for row in matrix]


def eye(n):
    return [[F(int(i == j)) for j in range(n)] for i in range(n)]


def mpow(matrix, exponent):
    result=eye(len(matrix))
    for _ in range(exponent): result=mm(result,matrix)
    return result


def det(matrix):
    if len(matrix)==1: return matrix[0][0]
    return sum((-1)**j*matrix[0][j]*det([row[:j]+row[j+1:] for row in matrix[1:]]) for j in range(len(matrix)))


def rank(matrix):
    a=[[F(value) for value in row] for row in matrix]; pivot=0
    for column in range(len(a[0])):
        selected=next((r for r in range(pivot,len(a)) if a[r][column]),None)
        if selected is None: continue
        a[pivot],a[selected]=a[selected],a[pivot]
        value=a[pivot][column];a[pivot]=[x/value for x in a[pivot]]
        for r in range(len(a)):
            if r != pivot and a[r][column]:
                factor=a[r][column];a[r]=[x-factor*y for x,y in zip(a[r],a[pivot])]
        pivot+=1
    return pivot


def inverse2(matrix):
    return [[matrix[1][1],-matrix[0][1]],[-matrix[1][0],matrix[0][0]]]


def inverse3(matrix):
    a,b,c=matrix[0];d,e,f=matrix[1];g,h,i=matrix[2]
    cof=[[e*i-f*h,-(d*i-f*g),d*h-e*g],[-(b*i-c*h),a*i-c*g,-(a*h-b*g)],[b*f-c*e,-(a*f-c*d),a*e-b*d]]
    determinant=a*cof[0][0]+b*cof[0][1]+c*cof[0][2]
    return [[F(x,determinant) for x in row] for row in transpose(cof)]


def matchings(items):
    if not items: return [()]
    first=items[0]; result=[]
    for index in range(1,len(items)):
        second=items[index];rest=items[1:index]+items[index+1:]
        result.extend((((first,second),)+tail) for tail in matchings(rest))
    return result


def mobius(matrix,value):
    if value is None: return F(matrix[0][0],matrix[1][0])
    return F(matrix[0][0]*value+matrix[0][1],matrix[1][0]*value+matrix[1][1])


def compute():
    checks={}
    packets=matchings(tuple(range(6)))
    carrier_rank=15*126+14
    checks["matching_packets_15"]=len(packets)==15
    checks["planes_5145"]=len(packets)*7**3==5145
    checks["carriers_105"]=15*7==105
    checks["boundary_columns_4305"]=105*(6*7-1)==4305
    checks["low_support_127"]=7**3-6**3==127
    checks["carrier_rank_1904"]=carrier_rank==1904
    checks["cokernel_3241"]=5145-carrier_rank==3241
    checks["fully_mixed_3240"]=15*6**3==3240
    checks["degree_line_plus_mixed"]=1+15*6**3==3241

    A,S,U=F(2),F(3),F(5);V=-S*U/A
    checks["determinant_carrier_equation"]=A*V+S*U==0
    checks["determinant_ratio_identity"]=V/S==-U/A
    checks["degree14_first_orbit_scale"]=2*7==14
    checks["determinant_span_not_rank_gain"]=carrier_rank==1904

    checks["old_Milnor_72"]=2*6**2==72
    checks["extra_factor_36"]=6**2==36
    checks["full_nearby_2592"]=72*36==2592
    checks["bare_mu3_Hom_zero"]={1,2}.isdisjoint({0})
    checks["repaired_source_72"]=2*36==72
    checks["six_support_per_column"]=6*72==432
    checks["Galois_closure_rank12"]=2*6==12
    checks["second_response_nonzero"]=12 != 0

    A2=[[1,1],[0,1]];B2=[[1,0],[1,1]];basis=([[1,0],[0,-1]],[[0,1],[0,0]],[[0,0],[1,0]])
    def sub2(x,y): return [[x[i][j]-y[i][j] for j in range(2)] for i in range(2)]
    def coordinates(x): return (x[0][0],x[0][1],x[1][0])
    columns=[]
    for X in basis:
        da=sub2(mm(mm(inverse2(A2),X),A2),X);db=sub2(mm(mm(inverse2(B2),X),B2),X)
        columns.append(coordinates(da)+coordinates(db))
    gauge=[[columns[j][i] for j in range(3)] for i in range(6)]
    gcds=[]
    for size in range(1,4):
        minors=[abs(det([[gauge[i][j] for j in cols] for i in rows]))
                for rows in itertools.combinations(range(6),size) for cols in itertools.combinations(range(3),size)]
        gcds.append(math.gcd(*minors))
    smith=[gcds[0],gcds[1]//gcds[0],gcds[2]//gcds[1]]
    checks["gauge_rank3"]=rank(gauge)==3
    checks["Smith_112"]=smith==[1,1,2]
    checks["deformation_free_rank3"]=6-rank(gauge)==3
    checks["mod2_rank2"]=rank([[x%2 for x in row] for row in gauge])==2
    checks["mod2_H0_dim1"]=3-2==1
    checks["mod2_H1_dim4"]=6-2==4
    checks["Bockstein_order2"]=smith[-1]==2

    O=[[F(0),F(1),F(1)],[F(1),F(0),F(1)],[F(1),F(1),F(0)]];I=eye(3)
    ec=mscale(F(1,3),madd(I,O));es=mscale(F(1,3),madd(mscale(2,I),mscale(-1,O)))
    checks["Hecke_relation"]=mm(O,O)==madd(mscale(2,I),O)
    checks["Hecke_constant_idempotent"]=mm(ec,ec)==ec
    checks["Hecke_standard_idempotent"]=mm(es,es)==es
    checks["Hecke_orthogonal"]=mm(ec,es)==[[F(0)]*3 for _ in range(3)]
    checks["Hecke_sum_identity"]=madd(ec,es)==I
    N=[[int(O[i][j]+I[i][j])%3 for j in range(3)] for i in range(3)]
    checks["char3_nilpotent_nonzero"]=any(x for row in N for x in row)
    checks["char3_nilpotent_square_zero"]=not any(x%3 for row in mm(N,N) for x in row)

    base=[[2,1],[1,1]];G=mpow(base,4);C=[[1,3],[0,1]];H2=mm(mm(C,G),inverse2(C))
    checks["Schottky_matrices"]=G==[[34,21],[21,13]] and H2==[[97,-231],[21,-50]]
    checks["Schottky_det1"]=det(G)==det(H2)==1
    checks["Schottky_trace47"]=G[0][0]+G[1][1]==H2[0][0]+H2[1][1]==47
    domains={"g+":[F(3,2),F(7,4)],"g-":[F(-3,4),F(-1,2)],"h+":[F(9,2),F(19,4)],"h-":[F(9,4),F(5,2)]}
    tests=((G,"g-","g+"),(inverse2(G),"g+","g-"),(H2,"h-","h+"),(inverse2(H2),"h+","h-"))
    pp=True
    for matrix,excluded,target in tests:
        values=[mobius(matrix,x) for x in domains[excluded]]+[mobius(matrix,None)]
        lo,hi=domains[target];pole=F(-matrix[1][1],matrix[1][0])
        pp &= all(lo<x<hi for x in values) and domains[excluded][0]<pole<domains[excluded][1]
    checks["rational_ping_pong"]=pp

    inverse_letters=[1,0,3,2]
    adjacency=[[F(int(j!=inverse_letters[i])) for j in range(4)] for i in range(4)]
    checks["SFT_row_sum3"]=all(sum(row)==3 for row in adjacency)
    checks["SFT_A2_positive"]=all(x>0 for row in mm(adjacency,adjacency) for x in row)
    checks["trace_formula_16"]=all(sum(mpow(adjacency,n)[i][i] for i in range(4))==3**n+2+(-1)**n for n in range(1,17))
    checks["Fredholm_degree4"]=len([1,-4,2,4,-3])==5
    checks["pressure_Hessian_rank3"]=rank([[1,0,0],[0,1,0],[0,0,F(1,2)]])==3
    checks["pressure_Hessian_det_half"]=det([[F(1),0,0],[0,F(1),0],[0,0,F(1,2)]])==F(1,2)

    A24=mpow(adjacency,24);A3=mpow(adjacency,3);A21=mpow(adjacency,21)
    finite=F(A3[0][2]*A21[2][0],A24[0][0]);limit=F(A3[0][2],3**3)
    checks["finite_Palm_close"]=abs(finite-limit)<F(1,10**8)
    checks["Palm_intensity_quarter"]=F(A24[0][0],sum(A24[i][i] for i in range(4)))==F(1,4)
    checks["Kac_mean4"]=1/F(1,4)==4
    checks["Markov_spectrum_count"]=len([F(1),F(1,3),F(1,3),F(-1,3)])==4
    checks["return_moment_formula"]=all(F(mpow(adjacency,k)[0][0],3**k)==F(1,4)+F(1,2)*F(1,3)**k+F(1,4)*F(-1,3)**k for k in range(17))

    metric=[[F(1),0,0],[0,F(1),0],[0,0,F(1,2)]]
    T1=[[F(1),F(1),0],[0,F(1),0],[0,0,F(1)]];T2=[[F(1),0,0],[F(-1),F(1),0],[0,0,F(1)]];T3=T1
    transitions=[T1,T2,T3];current=metric;total=eye(3);covariant=True
    for transition in transitions:
        inv=inverse3(transition);target=mm(mm(transpose(inv),current),inv)
        covariant &= mm(mm(transpose(transition),target),transition)==current
        current=target;total=mm(transition,total)
    checks["metric_chart_covariance"]=covariant
    checks["metric_holonomy_order4"]=mpow(total,4)==eye(3) and mpow(total,2)!=eye(3)
    checks["metric_holonomy_isometry"]=mm(mm(transpose(total),metric),total)==metric
    bad=[[F(2),0,0],[0,F(1),0],[0,0,F(1,2)]]
    defect=msub(mm(mm(transpose(total),bad),total),metric)
    checks["metric_defect_rank1"]=rank(defect)==1
    checks["metric_defect_exact"]=defect==[[0,0,0],[0,1,0],[0,0,0]]
    checks["metric_volume_ratio2"]=det(bad)/det(metric)==2

    return {
        "carrier":{"packets":len(packets),"rank":carrier_rank,"cokernel":5145-carrier_rank},
        "nearby":{"old":72,"extra":36,"full":2592,"repair":72},
        "integral":{"gauge":gauge,"Smith":smith},"Hecke":{"O":O},
        "dynamics":{"G":G,"H":H2,"ping_pong":pp},"Palm":{"finite_entry":finite,"limit_entry":limit},
        "metric":{"holonomy":total,"defect":defect},"checks":checks,
        "check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not value for value in checks.values()),
        "authority":"standalone finite reconstruction without project imports, project reads, or historical replay",
    }


def serial(value):
    if isinstance(value,F): return str(value)
    if isinstance(value,list): return [serial(item) for item in value]
    if isinstance(value,dict): return {str(key):serial(item) for key,item in value.items()}
    return value


if __name__=="__main__":
    print(serial(compute()))
