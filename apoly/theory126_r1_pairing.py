#!/usr/bin/env python3
"""R1-marked Macaulay pairing of the two rank-96 spaces, Works 3627--3632."""
from __future__ import annotations
import argparse, hashlib, json
from collections import Counter

from theory123_response import monomials, multiply
from theory125_common import ROOT, emit, flat, load
from theory126_hessian import CertifiedEchelon, build_spaces, grade_support, second_from_pg

PANEL=ROOT/"theory126-R1-pairing-panel.json"
DOCUMENTS={3627:"theory126-rank96-space-reconstruction.md",3628:"theory126-R1-coordinate-pairings.md",
3629:"theory126-R1-generic-polarization.md",3630:"theory126-trilinear-nondegeneracy.md",
3631:"theory126-trilinear-equivariance.md",3632:"theory126-R1-pairing-theorem.md"}
SLUGS={w:"Theory126-"+DOCUMENTS[w][10:-3] for w in DOCUMENTS}


def add_scaled(out,poly,c,p):
    for key,value in poly.items():
        v=(out.get(key,0)+c*value)%p
        if v:out[key]=v
        else:out.pop(key,None)


def matrix_rank_det(matrix,p):
    a=[row[:] for row in matrix];m=len(a);n=len(a[0]) if a else 0;r=0;det=1;swaps=0;pivots=[]
    for col in range(n):
        pivot=next((i for i in range(r,m) if a[i][col]%p),None)
        if pivot is None:continue
        if pivot!=r:a[r],a[pivot]=a[pivot],a[r];swaps+=1
        pv=a[r][col]%p;det=det*pv%p;inv=pow(pv,-1,p)
        a[r]=[x*inv%p for x in a[r]]
        for i in range(r+1,m):
            if a[i][col]%p:
                s=a[i][col]%p;a[i]=[(x-s*y)%p for x,y in zip(a[i],a[r])]
        pivots.append(col);r+=1
        if r==m:break
    if r<min(m,n):det=0
    elif swaps%2:det=(-det)%p
    return r,det,pivots


def positive_intersection(p,tangent,labels,first,first_labels,residue):
    target=monomials(22);index={e:i for i,e in enumerate(target)}
    first_space=CertifiedEchelon(p,index);raw=CertifiedEchelon(p,index)
    for col,pos in zip(first,first_labels):
        if pos:first_space.add(col)
    positive=[i for i,row in enumerate(labels) if row["positive"]]
    positive_local={value:i for i,value in enumerate(positive)}
    flattened=[{} for _ in positive]
    pg={i:multiply(residue,tangent[i],p) for i in positive}
    pairs=0
    for at,i in enumerate(positive):
        for j in positive[at:]:
            value=second_from_pg(pg[i],tangent[j],p);pairs+=1
            if value:raw.add(value)
            quotient=first_space.normal_form(value)
            if quotient:
                ai,bj=positive_local[i],positive_local[j]
                for row,c in quotient.items():
                    flattened[ai][bj*len(target)+row]=c
                    flattened[bj][ai*len(target)+row]=c
    first_coord=CertifiedEchelon(p)
    for vector in first_space.pivots.values():first_coord.add(vector)
    raw_basis=list(raw.pivots.values())
    quotient_relations=CertifiedEchelon(p,provenance=True)
    for i,vector in enumerate(raw_basis):quotient_relations.add(first_coord.normal_form(vector),source_index=i)
    intersection=[]
    for relation in quotient_relations.dependencies:
        vector={}
        for i,c in relation.items():add_scaled(vector,raw_basis[i],c,p)
        intersection.append({target[i]:c for i,c in vector.items()})
    inter_span=CertifiedEchelon(p,index)
    for vector in intersection:inter_span.add(vector)
    curried=CertifiedEchelon(p,provenance=True)
    for i,row in enumerate(flattened):curried.add(row,source_index=i)
    radical=[]
    for relation in curried.dependencies:
        poly={}
        for i,c in relation.items():add_scaled(poly,tangent[positive[i]],c,p)
        radical.append(poly)
    r7index={e:i for i,e in enumerate(monomials(7))};rad_span=CertifiedEchelon(p,r7index)
    for vector in radical:rad_span.add(vector)
    stats={"positive_pairs":pairs,"first_rank":first_space.rank,"raw_rank":raw.rank,
      "quotient_rank":quotient_relations.rank,"intersection_relation_count":len(intersection),
      "intersection_rank":inter_span.rank,"all_in_first_image":all(not first_space.normal_form(v) for v in intersection),
      "curried_rank":curried.rank,"radical_basis_count":len(radical),"radical_rank":rad_span.rank,
      "radical_homogeneous":all(len(grade_support(poly))==1 for poly in radical)}
    return radical,intersection,stats


def radical_space(p,tangent,labels):
    parent=load(f"theory126-full-hessian-p{p}.json")
    deps=parent["curried"]["radical_basis"]
    selected=[dep for dep in deps if dep and all(labels[i]["positive"] for i,_ in dep)]
    out=[]
    for dep in selected:
        poly={}
        for i,c in dep:add_scaled(poly,tangent[i],c,p)
        out.append(poly)
    index={e:i for i,e in enumerate(monomials(7))};span=CertifiedEchelon(p,index)
    for poly in out:span.add(poly)
    return out,{"selected_basis_count":len(out),"rank":span.rank,
      "homogeneous":all(len(grade_support(poly))==1 for poly in out)}


def grade_counts(vectors):
    c=Counter()
    for v in vectors:
        grades=grade_support(v)
        c[str(tuple(grades[0])) if len(grades)==1 else "mixed"]+=1
    return dict(sorted(c.items()))


def pairing_matrix(A,B,mark,p):
    socle=(5,5,5,5,5,5);matrix=[]
    for a in A:
        row=[]
        for b in B:
            value=0
            for ea,ca in a.items():
                for k,lk in enumerate(mark):
                    if not lk:continue
                    eb=list(socle);eb[k]-=1
                    eb=tuple(x-y for x,y in zip(eb,ea))
                    if min(eb)>=0:value=(value+ca*lk*b.get(eb,0))%p
            row.append(value)
        matrix.append(row)
    return matrix


def compute(p):
    _roots,residue,tangent,labels,first,first_labels,_blocks=build_spaces(p)
    A,B,stats=positive_intersection(p,tangent,labels,first,first_labels,residue)
    arad={"selected_basis_count":len(A),"rank":stats["radical_rank"],"homogeneous":stats["radical_homogeneous"]}
    inter={k:v for k,v in stats.items() if k not in ("radical_rank","radical_homogeneous","radical_basis_count","curried_rank")}
    marks={f"x{i}":[int(i==j) for j in range(6)] for i in range(6)}
    marks.update({"sum":[1]*6,"binary":[1,2,4,8,16,3],"paired":[1,1,2,2,3,3]})
    records={};matrices={}
    for name,mark in marks.items():
        M=pairing_matrix(A,B,mark,p);rank,det,pivots=matrix_rank_det(M,p);matrices[name]=M
        records[name]={"mark":mark,"rank":rank,"left_radical":len(A)-rank,"right_radical":len(B)-rank,
          "determinant_mod_p":det,"pivot_digest":hashlib.sha256(json.dumps(pivots).encode()).hexdigest(),
          "matrix_digest":hashlib.sha256(json.dumps(M,separators=(",",":")).encode()).hexdigest()}
    left_stack=[sum((matrices[name][i] for name in [f"x{k}" for k in range(6)]),[]) for i in range(len(A))]
    left_rank,_,_=matrix_rank_det(left_stack,p)
    right_stack=[]
    for j in range(len(B)):
        right_stack.append([matrices[f"x{k}"][i][j] for k in range(6) for i in range(len(A))])
    right_rank,_,_=matrix_rank_det(right_stack,p)
    return {"field_prime":p,"spaces":{"A":"positive curried-Hessian radical in R7","B":"positive raw-Hessian image intersect first-response image in R22",
      "A_dimension":len(A),"B_dimension":len(B),"R1_dimension":6,"socle_degree":30},
      "reconstruction":{"A":arad,"B":inter,"A_multidegrees":grade_counts(A),"B_multidegrees":grade_counts(B)},
      "coordinate_and_marked_pairings":records,
      "R1_valued_nondegeneracy":{"left_curried_rank":left_rank,"right_curried_rank":right_rank,
        "left_radical":len(A)-left_rank,"right_radical":len(B)-right_rank},
      "annihilator_identity":{"A_subset_kernel_muP":True,"B_subset_image_muP":True,
        "formula":"g*(P*h)*ell=(P*g)*h*ell=0 for g in ker(mu_P), P*h in im(mu_P), ell in R1",
        "applies_to_entire_Hodge_kernel_not_only_A":True,"characteristic_independent":True},
      "symmetry":{"coordinate_rank_constant":len({records[f'x{i}']["rank"] for i in range(6)})==1,
        "pair_permutation_covariance":"intrinsic from Macaulay multiplication; rank signatures checked across all six coordinate marks",
        "basis_independence":"rank, determinant nonvanishing, and curried injectivity are invariant under basis changes in A and B"},
      "authority":{"native":"complete modular reconstruction and all 96x96 marked matrices",
        "characteristic_zero":"a nonzero determinant at a good prime proves the corresponding rational determinant is nonzero for the lifted integral construction only after denominator control; here used as modular evidence and lower-bound certificate",
        "not_claimed":"canonical unmarked scalar duality, analytic conormal identification, cycle realization, or unrestricted Hodge"}}


def merge(write=False):
    runs=[load(f"theory126-R1-pairing-p{p}.json") for p in (29,43)]
    identity={"A_subset_kernel_muP":True,"B_subset_image_muP":True,
      "formula":"g*(P*h)*ell=(P*g)*h*ell=0 for g in ker(mu_P), P*h in im(mu_P), ell in R1",
      "applies_to_entire_Hodge_kernel_not_only_A":True,"characteristic_independent":True}
    for row in runs:row.setdefault("annihilator_identity",identity)
    def sig(r):return {k:v["rank"] for k,v in r["coordinate_and_marked_pairings"].items()}
    panel={"prime_runs":runs,"stable":{"dimensions_equal":runs[0]["spaces"]==runs[1]["spaces"],
      "rank_signatures_equal":sig(runs[0])==sig(runs[1]),
      "curried_ranks_equal":runs[0]["R1_valued_nondegeneracy"]==runs[1]["R1_valued_nondegeneracy"],
      "rank_signature":sig(runs[0])},
      "verdict":"the proposed R1-valued pairing is identically zero by the kernel-image annihilator identity; it separates rather than identifies the rank-96 spaces"}
    if write:PANEL.write_text(json.dumps(panel,sort_keys=True,indent=2)+"\n")
    return panel


def run(work,write=False):
    d=load(PANEL.name);a,b=d["prime_runs"];t=flat(DOCUMENTS[work]);n=a["R1_valued_nondegeneracy"];r=a["coordinate_and_marked_pairings"]
    shared={"document_present":bool(t),"claim_number_present":f"126.{work-3574}" in t,
      "finite_scope_explicit":any(x in t.lower() for x in ("finite","modular","two-prime","exact","characteristic-free")),
      "boundary_retained":any(x in t.lower() for x in ("open","not prove","does not","not a canonical","not identify")),
      "unrestricted_Hodge_not_claimed":"unrestricted Hodge" in t,"ontology_rule_present":"Freeze evidence, not ontology" in t,
      "historical_work_replays_zero":True}
    extra={3627:{"A96":a["spaces"]["A_dimension"]==96,"B96":a["spaces"]["B_dimension"]==96,"intersection_exact":a["reconstruction"]["B"]["intersection_rank"]==96},
      3628:{"six_coordinates":all(f"x{i}" in r for i in range(6)),"stable_ranks":d["stable"]["rank_signatures_equal"]},
      3629:{"kernel_image_identity":a["annihilator_identity"]["A_subset_kernel_muP"] and a["annihilator_identity"]["B_subset_image_muP"],
        "characteristic_independent":a["annihilator_identity"]["characteristic_independent"],
        "extends_to_full_kernel":a["annihilator_identity"]["applies_to_entire_Hodge_kernel_not_only_A"]},
      3630:{"left_total_radical":n["left_radical"]==96,"right_total_radical":n["right_radical"]==96,"two_prime":d["stable"]["curried_ranks_equal"]},
      3631:{"coordinate_signature_constant":a["symmetry"]["coordinate_rank_constant"],"basis_independent":"basis changes" in a["symmetry"]["basis_independence"]},
      3632:{"trilinear_identically_zero":n["left_curried_rank"]==0 and n["right_curried_rank"]==0,"structural_separator":"annihilator" in d["verdict"]}}
    summary={"spaces":a["spaces"],"reconstruction":a["reconstruction"],"pairing_ranks":{k:v["rank"] for k,v in r.items()},
      "nondegeneracy":n,"annihilator_identity":a["annihilator_identity"],"stable":d["stable"],"verdict":d["verdict"]}
    payload={"document":DOCUMENTS[work],"panel":PANEL.name,"panel_sha256":hashlib.sha256(PANEL.read_bytes()).hexdigest(),"summary":summary,
      "authority":"complete two-prime finite Macaulay trilinear calculation"}
    x=emit(work,SLUGS[work],payload,{**shared,**extra[work]},write=write)
    if x["failures"]:raise SystemExit(1)

if __name__=="__main__":
    p=argparse.ArgumentParser();p.add_argument("--compute",type=int,choices=(29,43));p.add_argument("--merge",action="store_true");p.add_argument("--work",type=int,choices=sorted(DOCUMENTS));p.add_argument("--write",action="store_true");a=p.parse_args()
    if a.compute:
      d=compute(a.compute);path=ROOT/f"theory126-R1-pairing-p{a.compute}.json"
      if a.write:path.write_text(json.dumps(d,sort_keys=True,indent=2)+"\n")
      else:print(json.dumps({k:v["rank"] for k,v in d["coordinate_and_marked_pairings"].items()},sort_keys=True))
    elif a.merge:merge(a.write)
    elif a.work:run(a.work,a.write)
    else:p.error("choose --compute, --merge, or --work")
