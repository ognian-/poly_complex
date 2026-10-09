"""Finite-depth general integral exterior resolutions and actual native Tor.

Every integer kernel is saturated. This is a finite-rank Smith/Hermite
construction, not a cast of field Schreyer division to integral coefficients.
"""
import sys,json
from pathlib import Path
from itertools import combinations
from collections import defaultdict
from sage.all import matrix,ZZ
ROOT=Path.cwd();OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'apoly'))
sys.path.insert(0,str(ROOT/'campaign-code/theory365/higher-history'))
import theory348_integral as N
import original_cubical_exterior_v1 as C
def bases(n):return [I for d in range(n+1)for I in combinations(range(n),d)]
def mul(a,b):
    out=defaultdict(int)
    for I,c in a.items():
        for J,d in b.items():
            if not set(I)&set(J):out[tuple(sorted(I+J))]+=(-1)**sum(i>j for i in I for j in J)*c*d
    return {I:c for I,c in out.items()if c}
def underlying(n,columns,rows):
    bs=bases(n);cols=[]
    for col in columns:
        for I in bs:
            result=[mul(a,{I:1})for a in col]
            cols.append([a.get(J,0)for a in result for J in bs])
    return matrix(ZZ,rows*len(bs),len(cols),lambda i,j:cols[j][i])
def kernel_generators(n,columns,row_shifts,col_shifts):
    bs=bases(n);A=underlying(n,columns,len(row_shifts));result=[];degrees=[];details=[]
    for col,shift in zip(columns,col_shifts):
        for a,rshift in zip(col,row_shifts):
            if any(len(I)+rshift!=shift for I in a):raise ValueError('homogeneous presentation with exact generator shifts')
    dc=[shift+len(I)for shift in col_shifts for I in bs];dr=[shift+len(I)for shift in row_shifts for I in bs]
    for d in sorted(set(dc)):
        ci=[i for i,x in enumerate(dc)if x==d];ri=[i for i,x in enumerate(dr)if x==d]
        block=A.matrix_from_rows_and_columns(ri,ci);K=block.right_kernel().basis_matrix()
        assert block*K.transpose()==matrix(ZZ,len(ri),K.nrows())
        for v in K:
            full=[0]*A.ncols()
            for i,c in zip(ci,v):full[i]=int(c)
            column=[{I:full[j*len(bs)+k]for k,I in enumerate(bs)if full[j*len(bs)+k]}for j in range(len(columns))]
            result.append(column);degrees.append(d)
        details.append(dict(degree=d,block_rows=len(ri),block_columns=len(ci),saturated_integer_kernel_rank=K.nrows()))
    B=underlying(n,result,len(columns));assert A*B==matrix(ZZ,A.nrows(),B.ncols())
    # The chosen Z-kernel basis columns already occur as the unit exterior
    #columns of B. Their integral span is the ENTIRE kernel, not just its Q-span.
    assert len(result)==A.ncols()-A.rank()
    return result,degrees,dict(domain_Z_rank=A.ncols(),target_Z_rank=A.nrows(),map_rank=A.rank(),kernel_Z_rank=len(result),free_E_next_rank=len(result),graded_blocks=details)
def encode_col(col):return [[[list(I),int(c)]for I,c in sorted(a.items())]for a in col]
def resolve(n,columns,row_shifts,col_shifts,depth):
    layers=[]
    for k in range(depth):
        nextcols,nextshifts,detail=kernel_generators(n,columns,row_shifts,col_shifts)
        layers.append(dict(stage=k+1,presentation=[encode_col(c)for c in columns],row_shifts=row_shifts,col_shifts=col_shifts,next_generators=[encode_col(c)for c in nextcols],next_shifts=nextshifts,checks=detail))
        row_shifts,col_shifts=col_shifts,nextshifts;columns=nextcols
    return layers
def native_tor():
    coords=[I for d in range(4)for I in combinations(range(4),d)];extra=list(range(1,81));labels=[('coordinate',I)for I in coords]+[('attachment',v)for v in extra]
    degrees=[len(I)for I in coords]+[3]*80
    native=[C.xi(I)for I in coords]+[N.top_dual(0)[('boundary',v)]for v in extra]
    Z=matrix(ZZ,len(labels),len(labels))
    for j,(kind,operand)in enumerate(labels):
        expected={}
        if kind=='coordinate'and 0 not in operand and len(operand)<3:
            target=('coordinate',tuple(sorted((0,)+operand)));Z[labels.index(target),j]=1;expected=C.xi(target[1])
        actual=C.cup(1,C.xi((0,)),degrees[j],native[j])
        assert actual==expected
    assert Z*Z==matrix(ZZ,95)
    K=Z.right_kernel().basis_matrix();Im=Z.column_module().basis_matrix();Kcols=K.transpose()
    inclusion=matrix(ZZ,[Kcols.solve_right(v).list()for v in Im]).transpose()
    Smith=inclusion.smith_form()[0];nonzero=[abs(int(Smith[i,i]))for i in range(min(Smith.nrows(),Smith.ncols()))if Smith[i,i]]
    assert nonzero==[1]*7 and K.nrows()-Im.nrows()==81
    tor_generators=[('coordinate',(1,2,3))]+[('attachment',v)for v in extra]
    assert all(degrees[labels.index(v)]==3 for v in tor_generators)
    # Coefficient2 image is genuinely smaller; the source field cancellation
    #would erase seven independent Z/2 factors in the tensor cokernel.
    S=(2*Z).smith_form()[0];s2=[abs(int(S[i,i]))for i in range(95)if S[i,i]];assert s2==[2]*7
    return dict(native_basis_count=95,native_degrees=degrees,coordinate_basis=[list(I)for I in coords],attachment_basis=extra,multiplication_matrix=[list(map(int,row))for row in Z],native_addressed_cup_checks=95,integral_kernel_rank=K.nrows(),primitive_image_rank=Im.nrows(),image_in_kernel_smith=nonzero,all_positive_Tor_degrees='For each homological n>=1, Tor_n^E3(E3/(e0),H*(original;Z)) = Z^81; algebraic generator shift changes internal degree by n.',cohomological_generator_degree=3,tor_generators=[[k,list(v)if isinstance(v,tuple)else v]for k,v in tor_generators],graded_native_H_module='E3 ⊕ (E3/(e012))*xi3 ⊕ Z^80[3]',ordinary_native_flat=False,coefficient2_tensor_cokernel='Z^88 ⊕ (Z/2)^7',coefficient2_smith=s2,no_original_C4_added=True)
def main():
    # Arbitrary graded matrix, not the predecessor's fixed quadratic segment.
    columns=[[{(0,):2},{(2,):1}],[{(1,):1},{(0,):1,(1,):1}]]
    generic=resolve(3,columns,[0,0],[1,1],2)
    repeated=resolve(3,[[{(0,):2}]],[0],[1],3)
    # Native syzygy transport for every new generic first kernel generator.
    count=0
    for col in generic[0]['next_generators']:
        terms=[{tuple(I):c for I,c in a}for a in col]
        images=[mul(columns[j][row],terms[j])for j in range(2)for row in range(2)]
        for row in range(2):
            total=defaultdict(int)
            for j in range(2):
                for I,c in images[2*j+row].items():total[I]+=c
            assert not {I:c for I,c in total.items()if c}
        count+=1
    tor=native_tor()
    out=dict(schema='Theory366GeneralIntegralExteriorAndNativeTor-v1',automatic_promotions=0,coefficient_ring='Z',side='right modules; columns act by LEFT multiplication; degree shifts and exterior signs retained',algorithm='Compute saturated Z kernels separately in every total degree; use each integer kernel basis as an E generator and iterate. Exact at every constructed finite depth.',universal_scope='Every finite homogeneous presentation over E_Z(n) for finite n; any requested finite resolution depth. No efficiency/termination at finite total resolution length claim.',generic_matrix_resolution=generic,coefficient2_resolution=repeated,generic_native_coordinate_syzygy_checks=count,native_tor=tor,central_polynomial_extension='Flat Z[t1,...,tm] extension preserves every finite exact stage; no noncentral extension cast.',source_field_Schreyer_imported=False,native_whole_cochain_resolution_exact=False,general_five_seven_filler_produced=False)
    (OUT/'integral-exterior-native-tor-receipt-v1.json').write_text(json.dumps(out,indent=2,default=lambda x:int(x))+'\n')
    print('general integral exterior stages',[x['checks']['kernel_Z_rank']for x in generic],'; native Tor rank81 and coefficient2 seven torsion factors PASS')
if __name__=='__main__':main()
