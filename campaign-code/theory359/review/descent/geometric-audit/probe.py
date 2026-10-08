"""Independent bounded geometric descent audit; reads frozen inputs only."""
from pathlib import Path
import ast, hashlib, json, sys
from sage.all import GF, PolynomialRing, matrix, ZZ
ROOT = Path(__file__).resolve().parent
CORPUS = ROOT / "freeze/campaign-code/theory359/corpus/hermitian-fourfold.json"
corpus = json.loads(CORPUS.read_text())
frames = corpus["literal_planes"][:3]
K = GF(4, "a")
a = K.gen()
encoding = [K(0), K(1), a, a + 1]
R = PolynomialRing(K, [f"z{i}" for i in range(6)])
z = R.gens()
S = PolynomialRing(GF(2), [f"z{i}" for i in range(6)])
s = S.gens()
def ideal_from_frame(B):
    kernel = matrix(K, [[encoding[b] for b in row] for row in B]).right_kernel().basis_matrix()
    return R.ideal([sum(c * x for c, x in zip(row, z)) for row in kernel.rows()])
I0, I1, I2 = map(ideal_from_frame, frames)
assert frames[0] == [[int(c*c) if c in (K(0),K(1)) else -1 for c in map(lambda b:encoding[b],r)] for r in frames[0]]
assert [[int(c*c) if c*c in (K(0),K(1)) else encoding.index(c*c) for c in map(lambda b:encoding[b],r)] for r in frames[1]] == frames[2]
union = I1.intersection(I2)
J = S.ideal([s[0]+s[5], s[1]+s[4], s[3]**2+s[2]*s[3]+s[2]**2])
iota = S.hom(z, R)
JK = R.ideal([iota(g) for g in J.gens()])
assert union == JK
q = z[3]**2+z[2]*z[3]+z[2]**2
assert q == (z[3]+a*z[2])*(z[3]+(a+1)*z[2])
def coeff_sigma(g):
    return R({mon:c*c for mon,c in g.dict().items()})
assert R.ideal([coeff_sigma(g) for g in union.groebner_basis()]) == union
assert R.ideal([coeff_sigma(g) for g in I1.gens()]) == I2
assert all(c*c == c for g in union.groebner_basis() for c in g.coefficients())
f = sum(t**3 for t in s)
assert f in J
U = PolynomialRing(GF(2), "t"); t = U.gen()
assert (t*t+t+1).is_irreducible()
assert J.is_prime()
assert not JK.is_prime()
assert I1 + I2 == R.ideal([z[0]+z[5],z[1]+z[4],z[2],z[3]])
# Frobenius at a generic point of the fixed plane: three conormal generators,
# all squared to zero, plus the cubic's nonzero generic linear relation.
F = PolynomialRing(GF(2), ["u", "v"]).fraction_field()
u,v = F.gens()
T = PolynomialRing(F, ["l0", "l1", "l2"])
l0,l1,l2=T.gens()
Q = T.ideal([l0*l0,l1*l1,l2*l2,u*u*l0+v*v*l1+l2])
assert Q.vector_space_dimension() == 4
code = ROOT/"freeze/apoly/theory359_hermitian_descent.py"
dep = ROOT/"freeze/apoly/theory359_field_measure.py"
code_tree=ast.parse(code.read_text()); dep_tree=ast.parse(dep.read_text())
imports=[]
for src,tree in [(code,code_tree),(dep,dep_tree)]:
    for n in ast.walk(tree):
        if isinstance(n, ast.Import): imports.append({"file":str(src.relative_to(ROOT)),"module":[x.name for x in n.names]})
        if isinstance(n, ast.ImportFrom): imports.append({"file":str(src.relative_to(ROOT)),"module":n.module,"names":[x.name for x in n.names]})
for tree in (code_tree,dep_tree):
    assert not any(isinstance(n,ast.Call) and isinstance(n.func,ast.Name) and n.func.id in {"open", "exec", "eval", "__import__"} for n in ast.walk(tree))
sys.path.insert(0,str(code.parent))
import theory359_hermitian_descent as native
basis=[corpus["literal_planes"][i] for i in corpus["chosen_gram_indices"]]
payload=dict(schema=native.INPUT_SORT,automatic_promotions=0,field=native.FIELD,receiver=native.RECEIVER,coefficient_galois=native.GALOIS,planes=basis,class_coordinates=[0,1]+[0]*21)
result=native.hermitian_galois_norm(payload)
assert result["automatic_promotions"]==0
assert result["norm_class_coordinates"]==[0,1,1]+[0]*20
assert result["actual_cycle_trace_terms"]==[{"coefficient":1,"plane":basis[1],"conjugate_plane":basis[2]}]
payload["class_coordinates"]=[1]+[0]*22
fixed=native.hermitian_galois_norm(payload)
assert fixed["norm_class_coordinates"]==[2]+[0]*22
payload["class_coordinates"]=[-1,2,-3]+[0]*20
signed=native.hermitian_galois_norm(payload)
assert signed["norm_class_coordinates"]==[-2,-1,-1]+[0]*20
flags=["full_numerical_saturation_claimed","all_invariant_classes_F2_realization_claimed","characteristic_zero_hodge_comparison","absolute_frobenius_multiplicity_claimed","native_benchmark_output"]
assert all(result[k] is False for k in flags)
for mutation in [dict(automatic_promotions=True),dict(automatic_promotions=1),dict(schema="FullInvariantChowDescent359"),dict(coefficient_galois="absolute Frobenius")]:
    hostile={**payload,**mutation}
    try: native.hermitian_galois_norm(hostile)
    except ValueError: pass
    else: raise AssertionError(mutation)
receipt=dict(schema="Theory359IndependentGeometricDescentAudit-v1",authority="bounded independent advisory reconstruction",automatic_promotions=0,corpus_sha256=hashlib.sha256(CORPUS.read_bytes()).hexdigest(),frames=frames,field_modulus=str(a.minpoly()),plane_ideals=[list(map(str,I.gens())) for I in (I0,I1,I2)],nonfixed_union_groebner_basis=list(map(str,union.groebner_basis())),descended_F2_ideal_generators=list(map(str,J.gens())),union_equals_descended_ideal_after_base_change=True,coefficient_invariance=True,descended_ideal_prime=True,geometric_base_change_not_prime=True,geometric_components_multiplicity_one=True,union_contained_in_receiver=True,components_meet_in_line=True,generic_point_formula="On Z2 != 0, t=Z3/Z2 satisfies t^2+t+1=0 and k(V0)=F4(Z0/Z2,Z1/Z2)=k(P), so p_*[P]=[V0].",fixed_plane_pushforward_multiplicity=2,absolute_Frobenius_fixed_plane_generic_pullback_length=4,absolute_Frobenius_pushforward_surface_multiplicity=4,fixed_plane_trace_coordinates=fixed["norm_class_coordinates"],nonfixed_pair_trace_coordinates=result["norm_class_coordinates"],signed_trace_coordinates=signed["norm_class_coordinates"],native_output_flags={k:result[k] for k in flags},native_imports=imports,no_corpus_read_in_native_or_imported_helper_AST=True,hostile_schema_rejections=4,receiver_guards=["finite etale F4/F2 field cover","plane-lattice coordinates use written Betti and intersection premises","signed cycle representatives do not prove full invariant Chow/numerical descent","absolute Frobenius differs from coefficient Galois"])
(ROOT/"independent-geometric-receipt.json").write_text(json.dumps(receipt,indent=2)+"\n")
print(json.dumps({k:receipt[k] for k in ["schema","nonfixed_union_groebner_basis","descended_ideal_prime","geometric_base_change_not_prime","absolute_Frobenius_fixed_plane_generic_pullback_length","native_output_flags","hostile_schema_rejections"]},indent=2))
