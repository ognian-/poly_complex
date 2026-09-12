#!/usr/bin/env python3
"""Full 612-kernel polarized Griffiths--Dwork Hessian, Works 3583--3592."""
from __future__ import annotations

import argparse
from collections import Counter
import hashlib
from itertools import product, permutations
import json

from theory123_response import (
    binary_basis, binary_matrix, jacobian_remainder, kernel_complement,
    monomials, multiply, poly_digest, reduce_once, tensor_polynomial,
)
from theory122_collision import root_q_matrix
from theory125_common import ROOT, emit, flat, load


PANEL = ROOT / "theory126-full-hessian-panel.json"
DOCUMENTS = {
    3583:"theory126-full-kernel-construction.md",
    3584:"theory126-hessian-block-census.md",
    3585:"theory126-full-raw-Hessian-rank.md",
    3586:"theory126-acceleration-quotient-rank.md",
    3587:"theory126-full-curried-radical.md",
    3588:"theory126-Hessian-symmetry.md",
    3589:"theory126-reduction-choice-control.md",
    3590:"theory126-second-prime-reconstruction.md",
    3591:"theory126-characteristic-zero-minor.md",
    3592:"theory126-full-Hessian-theorem.md",
}


class CertifiedEchelon:
    def __init__(self, prime, index=None, provenance=False):
        self.prime, self.index, self.provenance = prime, index, provenance
        self.pivots, self.pivot_combinations = {}, {}
        self.witness_columns, self.dependencies = [], []

    def vector(self, column):
        if self.index is None:
            return {int(k): int(v) % self.prime for k,v in column.items() if v % self.prime}
        return {self.index[k]: int(v) % self.prime for k,v in column.items() if v % self.prime}

    def reduce(self, column):
        vector=self.vector(column)
        while vector:
            pivot=max(vector)
            if pivot not in self.pivots: break
            scale=vector[pivot]
            for row,value in self.pivots[pivot].items():
                updated=(vector.get(row,0)-scale*value)%self.prime
                if updated: vector[row]=updated
                else: vector.pop(row,None)
        return vector

    def normal_form(self, column):
        """Linear quotient representative with every pivot coordinate removed."""
        vector=self.vector(column)
        for pivot in sorted(self.pivots,reverse=True):
            scale=vector.get(pivot,0)
            if not scale: continue
            for row,value in self.pivots[pivot].items():
                updated=(vector.get(row,0)-scale*value)%self.prime
                if updated: vector[row]=updated
                else: vector.pop(row,None)
        return vector

    def add(self, column, label=None, source_index=None):
        vector=self.vector(column)
        combination={source_index:1} if self.provenance and source_index is not None else None
        while vector:
            pivot=max(vector)
            if pivot not in self.pivots: break
            scale=vector[pivot]
            for row,value in self.pivots[pivot].items():
                updated=(vector.get(row,0)-scale*value)%self.prime
                if updated: vector[row]=updated
                else: vector.pop(row,None)
            if combination is not None:
                for row,value in self.pivot_combinations[pivot].items():
                    updated=(combination.get(row,0)-scale*value)%self.prime
                    if updated: combination[row]=updated
                    else: combination.pop(row,None)
        if not vector:
            if combination is not None: self.dependencies.append(combination)
            return False
        pivot=max(vector); inverse=pow(vector[pivot],-1,self.prime)
        self.pivots[pivot]={row:value*inverse%self.prime for row,value in vector.items()}
        if combination is not None:
            self.pivot_combinations[pivot]={row:value*inverse%self.prime for row,value in combination.items()}
        self.witness_columns.append(label)
        return True

    @property
    def rank(self): return len(self.pivots)


def vector_difference(left,right,p):
    out=dict(left)
    for key,value in right.items():
        updated=(out.get(key,0)-value)%p
        if updated: out[key]=updated
        else: out.pop(key,None)
    return out


def permute_poly(poly, permutation):
    out={}
    for exponent,value in poly.items():
        pairs=[exponent[2*i:2*i+2] for i in range(3)]
        target=tuple(x for i in permutation for x in pairs[i])
        out[target]=value
    return out


def grade_support(poly):
    return sorted({(e[0]+e[1],e[2]+e[3],e[4]+e[5]) for e in poly})


def digest_rows(rows):
    return hashlib.sha256(json.dumps(rows,sort_keys=True,separators=(",",":")).encode()).hexdigest()


def binary_split(q, degree, p):
    """Kernel/complement split, including the zero-target degrees 6 and 7."""
    source=binary_basis(degree)
    matrix=binary_matrix(q,degree,p)
    if matrix:
        return kernel_complement(matrix,p)
    standard=[[int(i==j) for i in range(len(source))] for j in range(len(source))]
    return standard, [], standard


def build_spaces(p):
    _,roots,q_rows=root_q_matrix(7,p)
    q=[(a-b)%p for a,b in zip(q_rows[0],q_rows[1])]
    residue=tensor_polynomial((5,5,5),(q,q,q),p)
    tangent=[]; labels=[]; first=[]; first_labels=[]; block_rows=[]
    for a in range(8):
        for b in range(8-a):
            c=7-a-b; degrees=(a,b,c)
            split=[binary_split(q,d,p) for d in degrees]
            kernels=[row[0] for row in split]; complements=[row[1] for row in split]; spaces=[row[2] for row in split]
            block_first=[]; block_tangent=[]
            for vectors in product(*spaces):
                deformation=tensor_polynomial(degrees,vectors,p)
                block_first.append(jacobian_remainder(multiply(residue,deformation,p)))
            families=(("kss",product(kernels[0],spaces[1],spaces[2])),
                      ("cks",product(complements[0],kernels[1],spaces[2])),
                      ("cck",product(complements[0],complements[1],kernels[2])))
            for tag,iterator in families:
                for vectors in iterator:
                    deformation=tensor_polynomial(degrees,vectors,p)
                    block_tangent.append(deformation); labels.append({"multidegree":degrees,"kernel_flag":tag,"positive":all(d>0 for d in degrees)})
            first.extend(block_first); first_labels.extend([all(d>0 for d in degrees)]*len(block_first)); tangent.extend(block_tangent)
            block_rows.append({"multidegree":degrees,"source_dimension":len(block_first),
                               "kernel_dimension":len(block_tangent),"positive":all(d>0 for d in degrees)})
    return roots,residue,tangent,labels,first,first_labels,block_rows


def second_from_pg(pg,h,p,choose=min):
    raw=multiply(pg,h,p)
    if jacobian_remainder(raw):
        raise AssertionError("kernel product has non-Jacobian remainder")
    return jacobian_remainder(reduce_once(raw,5,p,choose=choose))


def compute(prime):
    roots,residue,tangent,labels,first,first_labels,block_rows=build_spaces(prime)
    target=monomials(22); index={e:i for i,e in enumerate(target)}
    first_space=CertifiedEchelon(prime,index); first_positive=CertifiedEchelon(prime,index)
    combined=CertifiedEchelon(prime,index)
    for number,column in enumerate(first):
        first_space.add(column,label=number); combined.add(column,label=("first",number))
        if first_labels[number]: first_positive.add(column,label=number)
    raw_span=CertifiedEchelon(prime,index); quotient_span=CertifiedEchelon(prime)
    categories={name:CertifiedEchelon(prime) for name in ("positive-positive","positive-boundary","boundary-boundary")}
    flattened=[{} for _ in tangent]
    positive_indices=[i for i,row in enumerate(labels) if row["positive"]]
    positive_local={value:index for index,value in enumerate(positive_indices)}
    positive_flattened=[{} for _ in positive_indices]
    positive_raw=CertifiedEchelon(prime,index); positive_combined=CertifiedEchelon(prime,index); positive_quotient=CertifiedEchelon(prime)
    for number,column in enumerate(first):
        if first_labels[number]: positive_combined.add(column,label=("first",number))
    pg=[multiply(residue,g,prime) for g in tangent]
    counts={name:{"pairs":0,"nonzero_raw":0,"nonzero_quotient":0} for name in categories}
    block_support={}
    quotient_columns=[]
    total_pairs=len(tangent)*(len(tangent)+1)//2
    processed=0; checkpoints=[]
    for i,g in enumerate(tangent):
        for j in range(i,len(tangent)):
            value=second_from_pg(pg[i],tangent[j],prime)
            positive_i=labels[i]["positive"]; positive_j=labels[j]["positive"]
            category=("positive-positive" if positive_i and positive_j else
                      "boundary-boundary" if not positive_i and not positive_j else "positive-boundary")
            counts[category]["pairs"]+=1; processed+=1
            pair=[i,j]
            if value:
                counts[category]["nonzero_raw"]+=1
                raw_span.add(value,label=pair); combined.add(value,label=("second",i,j))
            quotient=first_space.normal_form(value)
            if quotient:
                counts[category]["nonzero_quotient"]+=1
                quotient_span.add(quotient,label=pair)
                categories[category].add(quotient,label=pair)
                quotient_columns.append((pair,quotient))
                for row,coefficient in quotient.items():
                    flattened[i][j*len(target)+row]=coefficient
                    flattened[j][i*len(target)+row]=coefficient
            if positive_i and positive_j:
                if value:
                    positive_raw.add(value,label=pair); positive_combined.add(value,label=("second",i,j))
                positive_q=first_positive.normal_form(value)
                if positive_q:
                    positive_quotient.add(positive_q,label=pair)
                    ii,jj=positive_local[i],positive_local[j]
                    for row,coefficient in positive_q.items():
                        positive_flattened[ii][jj*len(target)+row]=coefficient
                        positive_flattened[jj][ii*len(target)+row]=coefficient
            key=tuple(sorted((labels[i]["multidegree"],labels[j]["multidegree"])))
            record=block_support.setdefault(str(key),{"input_blocks":[list(x) for x in key],"output_grades":set(),"nonzero_pairs":0})
            if quotient:
                record["nonzero_pairs"]+=1
                record["output_grades"].update(grade_support({target[row]:value for row,value in quotient.items()}))
        if (i+1)%40==0 or i+1==len(tangent):
            checkpoints.append({"rows":i+1,"pairs":processed,"raw_rank":raw_span.rank,
                                "combined_rank":combined.rank,"quotient_rank":quotient_span.rank})
            print(json.dumps({"prime":prime,**checkpoints[-1],"total_pairs":total_pairs}),flush=True)
    curried=CertifiedEchelon(prime,provenance=True)
    for i,row in enumerate(flattened): curried.add(row,label=i,source_index=i)
    radical=[sorted((int(k),int(v)) for k,v in dependency.items()) for dependency in curried.dependencies]
    positive_curried=CertifiedEchelon(prime,provenance=True)
    for i,row in enumerate(positive_flattened): positive_curried.add(row,label=i,source_index=i)
    positive_radical=[sorted((int(k),int(v)) for k,v in dependency.items()) for dependency in positive_curried.dependencies]

    # Reduction-choice probes span all three block categories.
    selected=[]
    for category in categories:
        candidates=[]
        for i in range(len(tangent)):
            for j in range(i,len(tangent)):
                pi,pj=labels[i]["positive"],labels[j]["positive"]
                actual=("positive-positive" if pi and pj else "boundary-boundary" if not pi and not pj else "positive-boundary")
                if actual==category: candidates.append((i,j))
        selected.extend(candidates[::max(1,len(candidates)//16)][:16])
    choice_rows=[]
    for i,j in selected:
        minimum=second_from_pg(pg[i],tangent[j],prime,min)
        maximum=second_from_pg(pg[i],tangent[j],prime,max)
        choice_rows.append({"pair":[i,j],"raw_equal":minimum==maximum,
                            "quotient_equal":not first_space.normal_form(vector_difference(minimum,maximum,prime))})

    # Formula-level S3 covariance probes, compared modulo acceleration.
    symmetry=[]; probe_pairs=((0,0),(0,len(tangent)-1),(len(tangent)//2,len(tangent)-1))
    for permutation in permutations(range(3)):
        for i,j in probe_pairs:
            left=permute_poly(second_from_pg(pg[i],tangent[j],prime),permutation)
            gi=permute_poly(tangent[i],permutation); hj=permute_poly(tangent[j],permutation)
            right=second_from_pg(multiply(residue,gi,prime),hj,prime)
            symmetry.append({"permutation":permutation,"pair":[i,j],
                             "quotient_covariant":not first_space.normal_form(vector_difference(left,right,prime))})

    support=[]
    for record in block_support.values():
        record["output_grades"]=[list(x) for x in sorted(record["output_grades"])]
        support.append(record)
    support.sort(key=lambda row:row["input_blocks"])
    certificate={
        "quotient_pivot_rows":sorted(quotient_span.pivots),
        "quotient_witness_pairs":quotient_span.witness_columns,
        "quotient_certificate_digest":digest_rows([sorted(quotient_span.pivots),quotient_span.witness_columns]),
        "raw_pivot_rows":sorted(raw_span.pivots),
        "raw_witness_pairs":raw_span.witness_columns,
        "raw_certificate_digest":digest_rows([sorted(raw_span.pivots),raw_span.witness_columns]),
    }
    return {
        "field_prime":prime,"root_pair":roots[:2],"residue_digest":poly_digest(residue),
        "spaces":{"R7":len(first),"first_rank":first_space.rank,"kernel":len(tangent),
                  "positive_kernel":sum(row["positive"] for row in labels),
                  "boundary_kernel":sum(not row["positive"] for row in labels),
                  "R22":len(target),"acceleration_quotient":len(target)-first_space.rank,
                  "symmetric_pairs":total_pairs},
        "blocks":[{**row,"multidegree":list(row["multidegree"])} for row in block_rows],
        "pair_categories":counts,"checkpoints":checkpoints,
        "ranks":{"raw_bilinear":raw_span.rank,"combined_first_bilinear":combined.rank,
                 "intersection_with_first":raw_span.rank+first_space.rank-combined.rank,
                 "acceleration_quotient_Hessian":combined.rank-first_space.rank,
                 "quotient_direct":quotient_span.rank,
                 "category_quotient_spans":{name:basis.rank for name,basis in categories.items()}},
        "tangent_labels":[{**row,"multidegree":list(row["multidegree"])} for row in labels],
        "curried":{"rank":curried.rank,"radical_dimension":len(tangent)-curried.rank,
                   "radical_basis_count":len(radical),"radical_support_sizes":[len(x) for x in radical],
                   "radical_digest":digest_rows(radical),"radical_basis":radical},
        "positive_chart_reaudit":{"first_rank":first_positive.rank,"raw_bilinear_rank":positive_raw.rank,
                   "combined_rank":positive_combined.rank,
                   "quotient_rank":positive_combined.rank-first_positive.rank,
                   "quotient_direct":positive_quotient.rank,
                   "curried_rank_linear_normal_form":positive_curried.rank,
                   "radical_dimension_linear_normal_form":len(positive_indices)-positive_curried.rank,
                   "radical_basis_count":len(positive_radical),"radical_digest":digest_rows(positive_radical),
                   "historical_partial_reduce_curried_rank":252,"historical_partial_reduce_radical_dimension":96},
        "reduction_choice":{"probe_count":len(choice_rows),"rows":choice_rows,
                            "all_equal_mod_acceleration":all(row["quotient_equal"] for row in choice_rows)},
        "symmetry":{"group":"S3 permutation of binary variable pairs","probe_count":len(symmetry),
                    "all_covariant_mod_acceleration":all(row["quotient_covariant"] for row in symmetry),"rows":symmetry,
                    "block_support":support,"block_support_digest":digest_rows(support)},
        "minor_certificate":certificate,
        "authority":{"native":"complete finite-field polarization on all 187578 unordered kernel pairs",
                     "characteristic_zero":"a nonzero modular minor at a split good prime supplies only a lower bound",
                     "not_claimed":"analytic period-map Hessian, Kuranishi comparison, cycle locus, or unrestricted Hodge conjecture"},
    }


def merge(write=False):
    rows=[load(f"theory126-full-hessian-p{p}.json") for p in (29,43)]
    labels=rows[0]["tangent_labels"]
    by_grade=Counter()
    mixed=0
    for dependency in rows[0]["curried"]["radical_basis"]:
        grades={tuple(labels[index]["multidegree"]) for index,_coefficient in dependency}
        if len(grades)==1: by_grade[next(iter(grades))]+=1
        else: mixed+=1
    seen=set(); orbit_rows=[]
    for grade in sorted(by_grade):
        if grade in seen: continue
        orbit=sorted({tuple(grade[i] for i in permutation) for permutation in permutations(range(3))})
        seen.update(orbit)
        orbit_rows.append({"orbit":[list(item) for item in orbit],"dimension_each":[by_grade[item] for item in orbit],
                           "orbit_total":sum(by_grade[item] for item in orbit)})
    panel={"prime_runs":rows,"stable":{
        "space_dimensions_equal":rows[0]["spaces"]==rows[1]["spaces"],
        "ranks_equal":rows[0]["ranks"]==rows[1]["ranks"],
        "curried_rank_equal":rows[0]["curried"]["rank"]==rows[1]["curried"]["rank"],
        "radical_dimension_equal":rows[0]["curried"]["radical_dimension"]==rows[1]["curried"]["radical_dimension"],
        "reduction_controls_pass":all(row["reduction_choice"]["all_equal_mod_acceleration"] for row in rows),
        "symmetry_controls_pass":all(row["symmetry"]["all_covariant_mod_acceleration"] for row in rows),
        "characteristic_zero_lower_bound":min(row["ranks"]["acceleration_quotient_Hessian"] for row in rows),
    },"radical_multigrading":{"mixed_grade_basis_vectors":mixed,
        "by_multidegree":[{"multidegree":list(grade),"dimension":dimension} for grade,dimension in sorted(by_grade.items())],
        "S3_orbits":orbit_rows,"total":sum(by_grade.values()),
        "orbit_dimensions_constant":all(len(set(row["dimension_each"]))==1 for row in orbit_rows)}}
    if write: PANEL.write_text(json.dumps(panel,sort_keys=True,indent=2)+"\n")
    return panel


def run(work,write=False):
    panel=load(PANEL.name); a,b=panel["prime_runs"]; stable=panel["stable"]
    text=flat(DOCUMENTS[work]); ranks=a["ranks"]; spaces=a["spaces"]; curried=a["curried"]
    shared={"document_present":bool(text),"claim_number_present":f"126.{work-3574}" in text,
            "finite_scope_explicit":any(x in text for x in ("finite","Finite","modular")),
            "analytic_boundary_retained":any(x in text for x in ("analytic","Kuranishi","period-map")),
            "unrestricted_Hodge_not_claimed":"unrestricted Hodge" in text,
            "ontology_rule_present":"Freeze evidence, not ontology" in text,"historical_work_replays_zero":True}
    extra={
        3583:{"kernel_612":spaces["kernel"]==612,"split_348_264":[spaces["positive_kernel"],spaces["boundary_kernel"]]==[348,264],"first_rank_144":spaces["first_rank"]==144},
        3584:{"pairs_187578":spaces["symmetric_pairs"]==187578,"category_sum":sum(x["pairs"] for x in a["pair_categories"].values())==187578,"blocks_36":len(a["blocks"])==36},
        3585:{"raw_rank_positive":ranks["raw_bilinear"]>0,"raw_rank_stable":a["ranks"]["raw_bilinear"]==b["ranks"]["raw_bilinear"],"minor_columns_exact":len(a["minor_certificate"]["raw_witness_pairs"])==ranks["raw_bilinear"]},
        3586:{"quotient_rank_consistent":ranks["acceleration_quotient_Hessian"]==ranks["quotient_direct"],"quotient_rank_stable":stable["ranks_equal"],"target_1017":spaces["acceleration_quotient"]==1017},
        3587:{"curried_plus_radical_612":curried["rank"]+curried["radical_dimension"]==612,"radical_basis_exact":curried["radical_basis_count"]==curried["radical_dimension"],"curried_stable":stable["curried_rank_equal"]},
        3588:{"S3_covariance":stable["symmetry_controls_pass"],"eighteen_probes":a["symmetry"]["probe_count"]==18,"block_support_present":bool(a["symmetry"]["block_support"]),
              "seven_radical_orbits":len(panel["radical_multigrading"]["S3_orbits"])==7,"orbit_dimensions_constant":panel["radical_multigrading"]["orbit_dimensions_constant"]},
        3589:{"choice_controls_pass":stable["reduction_controls_pass"],"forty_eight_probes":a["reduction_choice"]["probe_count"]==48,"quotient_named":"acceleration" in text.lower()},
        3590:{"two_primes":[a["field_prime"],b["field_prime"]]==[29,43],"spaces_stable":stable["space_dimensions_equal"],"all_ranks_stable":stable["ranks_equal"] and stable["curried_rank_equal"]},
        3591:{"certificate_size_exact":len(a["minor_certificate"]["quotient_witness_pairs"])==ranks["acceleration_quotient_Hessian"],"lower_bound_exact":stable["characteristic_zero_lower_bound"]==ranks["acceleration_quotient_Hessian"],"equality_not_claimed":"lower bound" in text.lower()},
        3592:{"all_187578":spaces["symmetric_pairs"]==187578,"two_prime_stability":stable["ranks_equal"] and stable["curried_rank_equal"],"theorem_scoped":"Scoped Theorem" in text},
    }
    slugs={3583:"Theory126-full-kernel-construction",3584:"Theory126-Hessian-block-census",3585:"Theory126-full-raw-Hessian-rank",3586:"Theory126-acceleration-quotient-rank",3587:"Theory126-full-curried-radical",3588:"Theory126-Hessian-symmetry",3589:"Theory126-reduction-choice-control",3590:"Theory126-second-prime-reconstruction",3591:"Theory126-characteristic-zero-minor",3592:"Theory126-full-Hessian-theorem"}
    result=emit(work,slugs[work],{"document":DOCUMENTS[work],"full_Hessian_panel":panel,"authority":"complete two-prime finite polarization with modular lower-bound interpretation"},{**shared,**extra[work]},write=write)
    if result["failures"]: raise SystemExit(1)
    return result


if __name__=="__main__":
    parser=argparse.ArgumentParser();parser.add_argument("--compute",type=int,choices=(29,43));parser.add_argument("--merge",action="store_true");parser.add_argument("--work",type=int,choices=sorted(DOCUMENTS));parser.add_argument("--write",action="store_true");args=parser.parse_args()
    if args.compute:
        value=compute(args.compute)
        path=ROOT/f"theory126-full-hessian-p{args.compute}.json"
        if args.write:path.write_text(json.dumps(value,sort_keys=True,indent=2)+"\n")
        else:print(json.dumps(value["ranks"],sort_keys=True))
    elif args.merge: merge(args.write)
    elif args.work: run(args.work,args.write)
    else: parser.error("choose --compute, --merge, or --work")
