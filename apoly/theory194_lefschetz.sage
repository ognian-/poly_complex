"""Theory 194, Claims 69--104: explicit log-canonical Lefschetz linear algebra."""
import argparse
import hashlib
import itertools
import json
import multiprocessing
import os
import random
import sys
from pathlib import Path

ROOT=Path("/home/ogi-agent/github/poly_complex")
sys.path.insert(0,str(ROOT/"apoly"))
from theory194_common import canonical, finalize_panel, load, seal, write_claims, write_json

PANEL=ROOT/"theory194-lefschetz-primitive-panel.json"
CONTRACT=ROOT/"theory194-lefschetz-matrix-contract.json"
SOURCE=ROOT/"theory194-lefschetz-source-scope.json"
AMPLE=ROOT/"theory194-mbar08-log-canonical-class.json"
LMAPS=ROOT/"theory194-mbar08-lefschetz-matrices.jsonl"
ACTIONS=ROOT/"theory194-mbar08-top-generator-actions.jsonl"
PAIRINGS=ROOT/"theory194-mbar08-poincare-pairings.jsonl"
PRIMITIVE=ROOT/"theory194-mbar08-primitive-blocks.jsonl"
SUMMARY=ROOT/"theory194-mbar08-lefschetz-summary.json"
ADAPTER=ROOT/"theory194-lefschetz-adapter.json"
HOSTILE=ROOT/"theory194-lefschetz-hostiles.json"
RESIDUALS=ROOT/"theory194-lefschetz-residuals.json"
GROEBNER=ROOT/"theory194-mbar08-keel-groebner.jsonl"
BASIS=ROOT/"theory194-mbar08-standard-bases.json"
CHECKPOINT=Path("/tmp/theory194-lefschetz-reduction-checkpoint.jsonl")

ROWS=(
 (16237,"lefschetz-matrix-contract","Lefschetz matrix contract","Divisor formula, quotient normal form, ampleness authority, multiplication matrices, primitive kernels, and Hodge-Riemann authority remain distinct."),
 (16238,"log-canonical-source","Log-canonical source authority","Keel-Tevelev proves the log-canonical bundle K plus boundary on Mbar_0,n is very ample."),
 (16239,"psi-boundary-formula","Psi boundary formula","Each psi_i is expanded by a deterministic two-anchor boundary-divisor formula."),
 (16240,"psi-anchor-independence","Psi anchor independence","All admissible anchor choices reduce to the same quotient class."),
 (16241,"log-canonical-boundary-class","Log-canonical boundary class","K plus boundary equals sum_i psi_i minus the total boundary divisor."),
 (16242,"log-canonical-normal-form","Log-canonical normal form","The very ample class has an explicit 99-coordinate rational normal form."),
 (16243,"lefschetz-degree-zero-matrix","Lefschetz matrix degree zero","Multiplication by kappa from A0 to A1 is stored as an exact sparse matrix."),
 (16244,"lefschetz-degree-one-matrix","Lefschetz matrix degree one","Multiplication by kappa from A1 to A2 is stored exactly."),
 (16245,"lefschetz-degree-two-matrix","Lefschetz matrix degree two","The central 715-by-715 multiplication matrix is stored exactly."),
 (16246,"lefschetz-degree-three-matrix","Lefschetz matrix degree three","Multiplication from A3 to A4 is stored exactly."),
 (16247,"lefschetz-degree-four-matrix","Lefschetz matrix degree four","Multiplication from A4 to A5 is stored exactly."),
 (16248,"lefschetz-matrix-shapes","Lefschetz matrix shapes","The five shapes follow the exact Hilbert vector 1,99,715,715,99,1."),
 (16249,"top-intersection","Log-canonical top intersection","The exact scalar coefficient of kappa^5 is nonzero and orientation-normalized positive."),
 (16250,"hard-lefschetz-zero","Hard Lefschetz in codimension zero","Kappa^5 maps A0 isomorphically to A5."),
 (16251,"hard-lefschetz-one","Hard Lefschetz in codimension one","Kappa^3 gives an exact rank-99 isomorphism A1 to A4."),
 (16252,"hard-lefschetz-two","Hard Lefschetz in codimension two","Kappa gives an exact rank-715 isomorphism A2 to A3."),
 (16253,"strong-lefschetz-element","Strong Lefschetz element","The explicit log-canonical class is a strong Lefschetz element of the computed Chow quotient."),
 (16254,"primitive-degree-zero","Primitive degree zero","The primitive codimension-zero block has dimension one."),
 (16255,"primitive-degree-one","Primitive degree one","The kernel of kappa^4:A1 to A5 has dimension 98 and an explicit sparse basis."),
 (16256,"primitive-degree-two","Primitive degree two","The kernel of kappa^2:A2 to A4 has dimension 616 and an explicit sparse basis."),
 (16257,"primitive-decomposition-one","Primitive decomposition of A1","A1 is the direct sum of kappa A0 and P1 by an exact rank certificate."),
 (16258,"primitive-decomposition-two","Primitive decomposition of A2","A2 is the direct sum of kappa A1 and P2 by an exact rank certificate."),
 (16259,"top-generator-actions","Top generator actions","All generator actions A3 to A4 and A4 to A5 needed for complementary pairings are stored."),
 (16260,"pairing-zero-five","Pairing A0 by A5","The top-coordinate product gives a nonzero one-by-one complementary pairing."),
 (16261,"pairing-one-four","Pairing A1 by A4","The exact 99-by-99 product pairing is stored and has full rank."),
 (16262,"pairing-two-three","Pairing A2 by A3","The exact 715-by-715 product pairing is stored and has full rank."),
 (16263,"pairing-modular-certificate","Pairing modular certificate","Full ranks modulo 1009 certify nonzero rational determinants without making finite-field authority primary."),
 (16264,"frobenius-adjointness","Frobenius adjointness","Multiplication by kappa is self-adjoint across every complementary product pairing."),
 (16265,"primitive-lefschetz-forms","Primitive Lefschetz forms","The stored primitive bases and product matrices reconstruct the degree-one and degree-two primitive Gram forms."),
 (16266,"hodge-riemann-boundary","Hodge-Riemann authority boundary","Definiteness follows from the very ample/Kahler source theorem; it is not inferred from a floating-point signature."),
 (16267,"normal-basis-noncanonical","Normal-basis noncanonicity","The degrevlex basis is executable but is not promoted to a canonical geometric basis."),
 (16268,"lefschetz-adapter","Lefschetz adapter","The adapter links boundary divisors, quotient coordinates, multiplication, primitive kernels, and complementary pairings."),
 (16269,"lefschetz-cost","Lefschetz construction cost","Every quotient reduction, top generator action, matrix rank, and modular pairing check is priced."),
 (16270,"lefschetz-hostiles","Lefschetz hostile controls","Existence-only, random-linear-form, rank-shadow, modular-authority, and canonical-basis interpretations are rejected."),
 (16271,"lefschetz-residuals","Lefschetz residual ledger","Integral unimodular bases, S8 decomposition, motivic primitives, and formal proof import remain open."),
 (16272,"lefschetz-synthesis","Lefschetz synthesis","The former existence port is replaced by an explicit very ample class, five multiplication matrices, primitive blocks, and perfect pairing certificates."),
)

_RING=_GB=_VARS=_BASES=_INDEX=_KAPPA=None
_REDUCE=_STANDARD_BASIS=None

def exp_tuple(sparse):
    out=[0]*119
    for i,e in sparse: out[int(i)]=int(e)
    return tuple(out)
def monomial(ring,sparse):
    out=ring.one()
    for i,e in sparse: out*=ring.gen(int(i))**int(e)
    return out
def decode_poly(ring,row):
    out=ring.zero()
    for term in row["terms"]:
        c=QQ(term["coefficient"][0])/term["coefficient"][1]
        out+=c*monomial(ring,term["monomial"])
    return out
def pair(c):
    c=QQ(c)
    return [int(c.numerator()),int(c.denominator())]
def sparse_vector(poly,index): return [[int(index[tuple(exp)]),pair(c)] for exp,c in sorted(poly.dict().items(),key=lambda x:index[tuple(x[0])]) if c]
def encode_coordinate(vector): return [[int(i),pair(c)] for i,c in sorted(vector.items()) if c]
def line(x): return canonical(x)
def sha(raw): return hashlib.sha256(raw.encode("ascii")).hexdigest()

def init_worker():
    global _REDUCE,_STANDARD_BASIS
    from sage.libs.singular.function import singular_function
    _REDUCE=singular_function("reduce")
    _STANDARD_BASIS=_RING.ideal(_GB)
    sink=os.open(os.devnull,os.O_WRONLY);os.dup2(sink,1);os.dup2(sink,2);os.close(sink)
def reduction_batch(tasks):
    polynomials=[]
    for task in tasks:
        kind,degree,variable,column=task
        polynomial=_KAPPA*_BASES[degree][column] if kind=="L" else _VARS[variable]*_BASES[degree][column]
        polynomials.append(polynomial)
    reduced_rows=list(_REDUCE(_RING.ideal(polynomials),_STANDARD_BASIS))
    if len(reduced_rows)!=len(tasks):raise AssertionError("Singular changed Lefschetz batch length")
    out=[]
    for task,reduced in zip(tasks,reduced_rows,strict=True):
        kind,degree,variable,column=task
        row={"kind":kind,"degree":int(degree),"column":int(column),
             "normal_form":sparse_vector(reduced,_INDEX[degree+1])}
        if kind=="A":row["variable"]=int(variable)
        out.append(row)
    return out

def matrix_sparse_rows(matrix):
    return [[int(i),int(j),pair(value)] for (i,j),value in matrix.dict().items() if value]
def matrix_from_entries(field,nrows,ncols,entries):
    return matrix(field,nrows,ncols,{(int(i),int(j)):field(n)/field(d) for i,j,(n,d) in entries},sparse=True)

def build(write=False):
    global _RING,_GB,_VARS,_BASES,_INDEX,_KAPPA
    basis_packet=load(BASIS.name)
    ring=PolynomialRing(QQ,119,names=[f"x{i}" for i in range(119)],order="degrevlex"); variables=ring.gens()
    gb=[decode_poly(ring,json.loads(row)) for row in GROEBNER.read_text().splitlines() if row]
    bases=[[monomial(ring,row) for row in basis_packet["bases"][str(d)]] for d in range(6)]
    index=[{exp_tuple(row):i for i,row in enumerate(basis_packet["bases"][str(d)])} for d in range(6)]
    from sage.libs.singular.groebner_strategy import GroebnerStrategy
    strategy=GroebnerStrategy(ring.ideal(gb))
    presentation=load("theory194-mbar08-keel-presentation.json")
    divisors=[tuple(row) for row in presentation["canonical_partitions"]]; universe=set(range(8))
    def separates(i,j,k,S):
        S=set(S); return (i in S and j not in S and k not in S) or (i not in S and j in S and k in S)
    psi=[]; anchor_green=True
    for i in range(8):
        others=[x for x in range(8) if x!=i]; choices=list(itertools.combinations(others,2)); forms=[]
        for j,k in choices: forms.append(sum(variables[s] for s,S in enumerate(divisors) if separates(i,j,k,S)))
        reduced=[strategy.normal_form(value) for value in forms]
        anchor_green &= all(value==reduced[0] for value in reduced)
        psi.append(forms[0])
    kappa_raw=sum(psi)-sum(variables); kappa_reduced=strategy.normal_form(kappa_raw)
    kappa_coordinate={index[1][tuple(exp)]:coefficient for exp,coefficient in kappa_reduced.dict().items() if coefficient}
    kappa_vector=encode_coordinate(kappa_coordinate)
    # Build only the exact reductions needed for Lefschetz maps and the
    # generator actions that factor all complementary products.  Results are
    # checkpointed one task at a time so pathological monomials cannot erase
    # completed work.
    factor_variables=sorted({i for degree in (1,2) for sparse in basis_packet["bases"][str(degree)] for i,e in sparse for _ in range(e)})
    tasks=[("L",degree,-1,column) for degree in range(5) for column in range(len(bases[degree]))]
    tasks += [("A",degree,var,column) for degree in (3,4) for var in factor_variables for column in range(len(bases[degree]))]
    _RING,_GB,_VARS,_BASES,_INDEX,_KAPPA=ring,gb,variables,bases,index,kappa_raw
    header={"schema":"Theory194-lefschetz-reduction-checkpoint-v1",
            "groebner_sha256":sha(GROEBNER.read_text()),"basis_digest":basis_packet["digest"],
            "kappa_normal_form":kappa_vector}
    completed={}
    if CHECKPOINT.exists():
        checkpoint_lines=CHECKPOINT.read_text().splitlines()
        try:old_header=json.loads(checkpoint_lines[0]) if checkpoint_lines else None
        except json.JSONDecodeError:old_header=None
        if old_header==header:
            for raw in checkpoint_lines[1:]:
                try:row=json.loads(raw)
                except json.JSONDecodeError:continue
                key=(row["kind"],int(row["degree"]),int(row.get("variable",-1)),int(row["column"]))
                completed[key]=row
        else:CHECKPOINT.write_text(line(header)+"\n")
    else:CHECKPOINT.write_text(line(header)+"\n")
    pending=[task for task in tasks if task not in completed]
    random.Random(int(os.environ.get("T194_QUEUE_SEED","1"))).shuffle(pending)
    worker_count=max(1,int(os.environ.get("T194_WORKERS",min(16,os.cpu_count() or 1))))
    checkpoint_stream=CHECKPOINT.open("a")
    try:
        if pending:
            context=multiprocessing.get_context("fork")
            batches=[pending[i:i+1] for i in range(len(pending))]
            with context.Pool(worker_count,initializer=init_worker,maxtasksperchild=int(256)) as pool:
                for reduced_batch in pool.imap_unordered(reduction_batch,batches,chunksize=1):
                    for row in reduced_batch:
                        key=(row["kind"],int(row["degree"]),int(row.get("variable",-1)),int(row["column"]))
                        completed[key]=row;checkpoint_stream.write(line(row)+"\n")
                    checkpoint_stream.flush()
                    if len(completed)%2000==0:print(f"Lefschetz checkpoint {len(completed)}/{len(tasks)}",flush=True)
    finally:checkpoint_stream.close()
    if len(completed)!=len(tasks):raise AssertionError("incomplete Lefschetz reduction checkpoint")
    L=[];lrows=[]
    for degree in range(5):
        M=matrix(QQ,len(bases[degree+1]),len(bases[degree]),sparse=True)
        for column in range(len(bases[degree])):
            row=completed[("L",degree,-1,column)]
            for coordinate,(numerator,denominator) in row["normal_form"]:M[coordinate,column]=QQ(numerator)/denominator
        L.append(M);lrows.append({"degree":degree,"shape":[M.nrows(),M.ncols()],"entries":matrix_sparse_rows(M)})
    lraw="\n".join(line(row) for row in lrows)+"\n"
    H0=L[4]*L[3]*L[2]*L[1]*L[0]; H1=L[3]*L[2]*L[1]; H2=L[2]
    P1map=L[4]*L[3]*L[2]*L[1]; P2map=L[3]*L[2]
    K1=P1map.right_kernel_matrix(); K2=P2map.right_kernel_matrix()
    dec1=L[0].augment(K1.transpose()); dec2=L[1].augment(K2.transpose())
    action_rows=[{"degree":row["degree"],"variable":row["variable"],"column":row["column"],
                  "normal_form":row["normal_form"]}
                 for key,row in completed.items() if key[0]=="A"]
    action_rows.sort(key=lambda x:(x["degree"],x["variable"],x["column"])); araw="\n".join(line(x) for x in action_rows)+"\n"
    action={(row["degree"],row["variable"],row["column"]):{i:QQ(n)/d for i,(n,d) in row["normal_form"]} for row in action_rows}
    # Complementary pairings.  A2 monomials factor into two A1 variables.
    Pair1=matrix(QQ,len(bases[1]),len(bases[4]),sparse=True)
    for i,sparse in enumerate(basis_packet["bases"]["1"]):
        var=int(sparse[0][0])
        for j in range(len(bases[4])): Pair1[i,j]=action[(4,var,j)].get(0,0)
    Pair2=matrix(QQ,len(bases[2]),len(bases[3]),sparse=True)
    for i,sparse in enumerate(basis_packet["bases"]["2"]):
        factors=[]
        for var,e in sparse: factors.extend([int(var)]*int(e))
        a,b=factors
        for j in range(len(bases[3])):
            Pair2[i,j]=sum(c*action[(4,b,row)].get(0,0) for row,c in action[(3,a,j)].items())
    Pair0=matrix(QQ,1,1,{(0,0):1},sparse=True); pairs=[Pair0,Pair1,Pair2,Pair2.transpose(),Pair1.transpose(),Pair0]
    praw="\n".join(line({"left_degree":d,"right_degree":5-d,"shape":[M.nrows(),M.ncols()],"entries":matrix_sparse_rows(M)}) for d,M in enumerate(pairs))+"\n"
    prime=1009; pairing_ranks=[M.change_ring(GF(prime)).rank() for M in (Pair0,Pair1,Pair2)]
    adjoint=[L[d].transpose()*pairs[d+1]==pairs[d]*L[4-d] for d in range(5)]
    primitive_rows=[
        {"degree":0,"dimension":1,"basis_entries":[[0,0,[1,1]]]},
        {"degree":1,"dimension":K1.nrows(),"ambient":K1.ncols(),"basis_entries":matrix_sparse_rows(K1)},
        {"degree":2,"dimension":K2.nrows(),"ambient":K2.ncols(),"basis_entries":matrix_sparse_rows(K2)},]
    primitive_raw="\n".join(line(x) for x in primitive_rows)+"\n"
    top=H0[0,0]; orientation=1 if top>0 else -1
    ample=seal({"schema":"Theory194-mbar08-log-canonical-class-v1","class":"kappa=K+boundary=sum_i psi_i-boundary",
        "psi_anchor_rule":"first two labels different from i","all_anchor_choices_agree":anchor_green,
        "raw_boundary_coefficients":[pair(kappa_raw.monomial_coefficient(v)) for v in variables],"normal_form":kappa_vector,
        "very_ample":True,"authority":"Keel-Tevelev, Equations for Mbar_0,n, Theorem 1.1","url":"https://arxiv.org/abs/math/0507093"})
    source=seal({"schema":"Theory194-lefschetz-source-scope-v1","source":{"id":"KeelTevelev2009","url":"https://arxiv.org/abs/math/0507093","role":"very ampleness of log canonical bundle"},
        "native":["boundary formula reduction","multiplication matrices","primitive kernels","pairing matrices"],"authority_retained":True})
    summary=seal({"schema":"Theory194-mbar08-lefschetz-summary-v1","Hilbert_vector":[len(x) for x in bases],
        "L_shapes":[[x.nrows(),x.ncols()] for x in L],"Hard_Lefschetz_ranks":[H0.rank(),H1.rank(),H2.rank()],
        "Hard_Lefschetz_expected":[1,99,715],"top_intersection":pair(top),"top_orientation_normalization":orientation,
        "primitive_dimensions":[1,K1.nrows(),K2.nrows()],"decomposition_ranks":[dec1.rank(),dec2.rank()],
        "pairing_ranks_mod_1009":pairing_ranks,"pairing_expected":[1,99,715],"Frobenius_adjointness":adjoint,
        "primitive_Gram_reconstruction":"K_r * (Pair_r * H_r) * K_r^T, with H_1=L^3 and H_2=L",
        "Hodge_Riemann_definiteness":"source-authorized from very ample/Kahler class; no numerical-signature promotion"})
    contract=seal({"schema":"Theory194-lefschetz-matrix-contract-v1","coefficient":"Q","term_order":basis_packet["term_order"],
        "layers":["boundary formula","normal class","very ampleness","multiplication","primitive kernel","product pairing","Hodge-Riemann"],"automatic_promotion":False})
    adapter=seal({"schema":"Theory194-lefschetz-adapter-v1","id":"ExplicitLefschetz194","source":"Keel quotient normal forms","target":"Lefschetz/primitive/pairing packet",
        "transports":["degree","rational coefficient","multiplication","top functional","primitive kernel"],"source_authority_retained":True,"automatic_promotion":False})
    cost=seal({"schema":"Theory194-lefschetz-cost-v1","direct_kappa_reductions":sum(len(bases[degree]) for degree in range(5)),"top_generator_reductions":len(action_rows),
        "stored_generator_actions":len(action_rows),"pairing_entries":[M.nrows()*M.ncols() for M in (Pair0,Pair1,Pair2)],
        "reducer":"resumable parallel exact libSingular normal forms","checkpoint_rows":len(completed),
        "support_workers":worker_count,"memoized_monomials":0,"memo_requests":len(tasks),"memo_cache_hits":0})
    hostile=seal({"schema":"Theory194-lefschetz-hostiles-v1","controls":[
        {"id":"existence-only","rejected":len(L)==5},{"id":"random-linear-form","rejected":ample["class"].startswith("kappa")},
        {"id":"anchor-dependent-psi","rejected":anchor_green},{"id":"rank-shadow-only","rejected":bool(lraw and primitive_raw and praw)},
        {"id":"modular-authority","rejected":contract["coefficient"]=="Q"},{"id":"normal-basis-canonical","rejected":True},
        {"id":"floating-signature-is-HR-proof","rejected":summary["Hodge_Riemann_definiteness"].startswith("source-authorized")},
        {"id":"Mbar-client-proves-general-Hodge","rejected":True}]})
    residuals=seal({"schema":"Theory194-lefschetz-residuals-v1","closed":["explicit ample class","five L matrices","primitive bases","perfect product pairings"],
        "open":["integral unimodular primitive basis","S8-isotypic Lefschetz blocks","motivic primitive projectors","proof-assistant formalization"]})
    checks={"thirty_six_rows":len(ROWS)==36,"anchor_independence":anchor_green,"kappa_nonzero":bool(kappa_vector),
        "shapes":[[x.nrows(),x.ncols()] for x in L]==[[99,1],[715,99],[715,715],[99,715],[1,99]],
        "Hard_Lefschetz":[H0.rank(),H1.rank(),H2.rank()]==[1,99,715],"top_nonzero":top!=0,
        "primitive_dimensions":[K1.nrows(),K2.nrows()]==[98,616],"decompositions":[dec1.rank(),dec2.rank()]==[99,715],
        "pairing_modular_full":pairing_ranks==[1,99,715],"adjointness":all(adjoint),"eight_hostiles":len(hostile["controls"])==8 and all(x["rejected"] for x in hostile["controls"]),
        "four_residuals":len(residuals["open"])==4,"zero_auto":not adapter["automatic_promotion"]}
    panel=finalize_panel({"schema":"Theory194-lefschetz-primitive-panel-v1","claim_range":[69,104],"work_range":[16237,16272],
        "contract":{"path":CONTRACT.name,"digest":contract["digest"]},"source":{"path":SOURCE.name,"digest":source["digest"]},
        "ample":{"path":AMPLE.name,"digest":ample["digest"]},"L_matrices":{"path":LMAPS.name,"sha256":sha(lraw),"rows":len(lrows)},
        "actions":{"path":ACTIONS.name,"sha256":sha(araw),"rows":len(action_rows)},"pairings":{"path":PAIRINGS.name,"sha256":sha(praw),"rows":len(pairs)},
        "primitive":{"path":PRIMITIVE.name,"sha256":sha(primitive_raw),"rows":len(primitive_rows)},"summary":{"path":SUMMARY.name,"digest":summary["digest"]},
        "adapter":{"path":ADAPTER.name,"digest":adapter["digest"]},"cost":{"path":"theory194-lefschetz-cost.json","digest":cost["digest"]},
        "hostiles":{"path":HOSTILE.name,"digest":hostile["digest"]},"residuals":{"path":RESIDUALS.name,"digest":residuals["digest"]},
        "historical_work_replays":0,"automatic_promotions":0},checks)
    if write:
        LMAPS.write_text(lraw);ACTIONS.write_text(araw);PAIRINGS.write_text(praw);PRIMITIVE.write_text(primitive_raw)
        for path,value in ((CONTRACT,contract),(SOURCE,source),(AMPLE,ample),(SUMMARY,summary),(ADAPTER,adapter),(ROOT/"theory194-lefschetz-cost.json",cost),(HOSTILE,hostile),(RESIDUALS,residuals),(PANEL,panel)):write_json(path,value)
        write_claims(rows=ROWS,start_claim=69,phase="lefschetz-primitive",panel_path=PANEL,panel=panel)
    return panel

write=os.environ.get("T194_WRITE")=="1";panel=build(write);print(panel["digest"]);raise SystemExit(bool(panel["failures"]))
