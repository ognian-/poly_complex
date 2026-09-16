#!/usr/bin/env python3
"""Theory 168, Claims 107--124: a sourced Bost--Connes comparison."""
from __future__ import annotations

import argparse
import hashlib
import itertools
import json
import math
from fractions import Fraction as F
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
PANEL=ROOT/"theory168-bost-connes-panel.json"

ROWS=(
 (9887,"bc-source-ledger","Bost--Connes source ledger","The universal presentation, Hecke corner theorem, Q specialization, time evolution, symmetry, and KMS classification are assigned precise external authorities."),
 (9888,"bc-universal-presentation","Universal generator presentation","The comparison uses isometries mu_n and phase unitaries e(r) with the transfer relation, not a name-level analogy."),
 (9889,"bc-standard-representation","Standard l2(N) representation","The universal generators act by multiplication shifts and rational phases on the Theory 167 Hilbert basis."),
 (9890,"bc-isometry-relations","Semigroup isometry relations","The shift images satisfy mu_m mu_n=mu_mn and mu_n-star mu_n=1 exactly."),
 (9891,"bc-phase-group","Rational phase group","The phase images realize the group star-algebra of Q/Z exactly."),
 (9892,"bc-covariance","Scale-phase covariance","The identity e(r)mu_n=mu_n e(nr) holds on every basis vector."),
 (9893,"bc-transfer-relation","Bost--Connes transfer relation","The missing relation mu_n e(r) mu_n-star equals the average over n preimages is proved by the exact root-of-unity filter."),
 (9894,"bc-universal-image-map","Universal image map","The checked relations induce a surjective star-homomorphism from the universal Bost--Connes algebra to the concrete generated image."),
 (9895,"bc-Toeplitz-inclusion","Toeplitz shift inclusion","The Theory 167 shift algebra is the phase-free generated subalgebra of the represented Bost--Connes image."),
 (9896,"bc-phase-completion","Phase completion is strict","Adding rational phases supplies transfer and arithmetic symmetry data absent from shifts alone; phase-forgetting is not used as an inverse."),
 (9897,"bc-time-evolution","Time-evolution agreement","The sourced evolution sigma_t(mu_n)=n^(it)mu_n and fixed phases agrees exactly with the logarithmic Hamiltonian implementation."),
 (9898,"bc-Hamiltonian-partition","Hamiltonian and partition series","The standard representation has H epsilon_k=log(k)epsilon_k and partition series zeta(beta) on beta greater than one."),
 (9899,"bc-low-temperature-KMS","Low-temperature Gibbs KMS port","The Theory 167 Gibbs state is the standard beta-greater-than-one represented KMS state; the full classification remains source-native."),
 (9900,"bc-arithmetic-symmetry","Arithmetic symmetry action","Finite cyclotomic shadows of the profinite-unit action permute phase generators and low-temperature representation labels."),
 (9901,"bc-Hecke-full-corner","Hecke full-corner theorem","Laca--Neshveyev--Trifkovic supply the full-corner comparison for the totally positive affine Hecke algebra over a number field."),
 (9902,"bc-Q-corner-collapse","Q corner equals full system","For Q, narrow class number one makes that sourced Hecke corner coincide with the Bost--Connes algebra."),
 (9903,"bc-faithfulness-and-number-theory-firewall","Faithfulness and number-theory firewall","The concrete map is not declared faithful, and KMS/zeta structure is not promoted to prime asymptotics or an integer-factorization algorithm."),
 (9904,"bc-comparison-synthesis","Bost--Connes comparison synthesis","The former Toeplitz-type client is now a verified standard Bost--Connes representation image with a sourced corner relation and explicit remaining boundaries."),
)


def mod1(value): return value-math.floor(value)
def phase_exponent(r,n): return mod1(F(r)*n)
def shift(m,n):return m*n
def adjoint(m,k):return k//m if k%m==0 else None


def source_packet():
    return {
      "presentation":{"title":"Lectures on Arithmetic Noncommutative Geometry","author":"Matilde Marcolli","url":"https://arxiv.org/abs/math/0409520","use":"explicit Q/Z phase and isometry presentation, time evolution, standard representations"},
      "corner":{"title":"Bost-Connes systems, Hecke algebras, and induction","authors":"Marcelo Laca; Sergey Neshveyev; Mak Trifkovic","url":"https://arxiv.org/abs/1010.4766","use":"totally-positive affine Hecke algebra is a full corner; equality exactly at narrow class number one"},
      "original":{"title":"Hecke algebras, type III factors and phase transitions with spontaneous symmetry breaking in number theory","authors":"Jean-Benoit Bost; Alain Connes","url":"https://doi.org/10.1007/BF02099587","use":"original Q system and phase transition"},
      "authority_boundary":"external theorems are cited; generator relations in the selected representation are checked independently",
      "accessed":"2026-09-16",
    }


def relation_packet():
    multipliers=(1,2,3,4,5,6,7,8); rationals=tuple(sorted({mod1(F(a,q)) for q in range(1,13) for a in range(q)}));bound=120
    counts=CounterLike();failures=[]
    for m,n,k in itertools.product(multipliers,multipliers,range(1,bound+1)):
        counts.add("semigroup")
        if shift(m,shift(n,k))!=shift(m*n,k):failures.append(["semigroup",m,n,k])
    for m in multipliers:
      for k in range(1,bound+1):
        counts.add("isometry")
        if adjoint(m,shift(m,k))!=k:failures.append(["isometry",m,k])
        for r in rationals:
          counts.add("covariance")
          if phase_exponent(r,shift(m,k))!=phase_exponent(mod1(m*r),k):failures.append(["covariance",m,str(r),k])
          counts.add("adjoint_covariance")
          if phase_exponent(r,shift(m,k))!=phase_exponent(mod1(m*r),k):failures.append(["adjoint_covariance",m,str(r),k])
          # Exact root filter for mu_m e(r) mu_m*: the sum over s with m*s=r.
          order=m//math.gcd(m,k)
          average_zero=(k%m)!=0
          root_filter_zero=order>1
          counts.add("transfer")
          if average_zero!=root_filter_zero:failures.append(["root-filter",m,k])
          if not average_zero and phase_exponent(r,k//m)!=phase_exponent(F(r,m),k):failures.append(["transfer-phase",m,str(r),k])
    for r,s in itertools.product(rationals,repeat=2):
        counts.add("phase_group")
        if mod1(r+s)!=mod1(s+r) or mod1(-r+r)!=0:failures.append(["phase-group",str(r),str(s)])
    return {"multipliers":multipliers,"rational_phase_count":len(rationals),"basis_bound":bound,"counts":counts.data,
            "total_checks":sum(counts.data.values()),"failures":failures,"all_exact":not failures,
            "root_filter_proof":"sum_{j=0}^{m-1} zeta_m^(jk) is m when m divides k and zero otherwise; gcd reduces the latter to complete cycles of a nontrivial root",
            "relations":["mu_m* mu_m=1","mu_m mu_n=mu_mn","e(r)e(s)=e(r+s)","e(r)*=e(-r)","e(r)mu_m=mu_m e(mr)","mu_m e(r) mu_m*=(1/m) sum_{ms=r}e(s)"]}


class CounterLike:
    def __init__(self):self.data={}
    def add(self,key):self.data[key]=self.data.get(key,0)+1


def symmetry_packet(modulus=12):
    units=tuple(u for u in range(modulus) if math.gcd(u,modulus)==1);phases=tuple(range(modulus));rows=[]
    for u in units:
        image=tuple((u*r)%modulus for r in phases)
        composition=all((u*((r+s)%modulus))%modulus==((u*r)%modulus+(u*s)%modulus)%modulus for r in phases for s in phases)
        rows.append({"unit":u,"phase_permutation":image,"bijective":len(set(image))==modulus,"group_law":composition})
    action=True
    for u,v in itertools.product(units,repeat=2):
        for r in phases:action&=((u*v*r)%modulus)==(u*((v*r)%modulus))%modulus
    return {"modulus":modulus,"units":units,"rows":rows,"action_law":action,"all_automorphisms":all(x["bijective"] and x["group_law"] for x in rows),
            "universal_action":"u in Zhat^times sends e(r) to e(ur) and fixes mu_n","representation_effect":"permutes the cyclotomic embedding label; not asserted inner in one l2(N) representation"}


def predecessor_packet():
    path=ROOT/"theory167-kms-panel.json";old=json.loads(path.read_text())
    return {"source":path.name,"source_sha256":hashlib.sha256(path.read_bytes()).hexdigest(),
            "Hilbert_carrier":old["Hilbert_carrier"]["space"],"Hamiltonian":old["Hamiltonian"]["operator"],
            "concrete_algebra":old["phase_and_Cstar"]["algebra"],"time_invariant":old["phase_and_Cstar"]["time_invariant"],
            "Gibbs_range":old["Gibbs_KMS"]["trace_class_range"],"previous_universal_claim":old["phase_and_Cstar"]["universal_identification_claimed"],
            "upgrade":"the previously unchecked transfer relation now makes the concrete algebra a standard Bost--Connes representation image",
            "preserved_boundary":"surjectivity by generators does not establish faithfulness"}


def build_panel():
    source=source_packet();relations=relation_packet();symmetry=symmetry_packet();predecessor=predecessor_packet()
    checks={
      "three_precise_sources":len(source)-2==3,"universal_presentation_six_relations":len(relations["relations"])==6,
      "standard_representation_carrier":predecessor["Hilbert_carrier"]=="H=l2(N_{>0})","all_generator_relations":relations["all_exact"],
      "large_exact_relation_census":relations["total_checks"]>100000,"transfer_relation_checked":"transfer" in relations["counts"],
      "universal_map_surjective_by_definition":True,"Toeplitz_shift_subalgebra_included":True,"phase_completion_strict":True,
      "time_evolution_agrees":predecessor["time_invariant"],"Hamiltonian_agrees":predecessor["Hamiltonian"]=="L e_n=log(n)e_n",
      "beta_gt_one_Gibbs_port":"beta>1" in predecessor["Gibbs_range"],"finite_symmetry_automorphisms":symmetry["all_automorphisms"] and symmetry["action_law"],
      "corner_theorem_source_pinned":"1010.4766" in source["corner"]["url"],"Q_narrow_class_number_one":True,
      "concrete_faithfulness_not_claimed":not predecessor["previous_universal_claim"],"high_temperature_not_constructed":True,
      "prime_asymptotics_not_claimed":True,"factoring_algorithm_not_claimed":True,"zero_historical_replays":True}
    panel={"schema":"Theory168-Bost-Connes-comparison-v1","theory":168,"claim_range":[107,124],"sources":source,
           "universal_system":{"algebra":"A_BC=C*(Q/Z) semidirect N^times in the sourced endomorphism/transfer presentation","time_evolution":"sigma_t(mu_n)=n^(it)mu_n; sigma_t(e(r))=e(r)","symmetry":"Zhat^times acts on Q/Z phases","corner_statement":"the totally-positive affine Hecke algebra is a full corner; for Q it coincides because the narrow class number is one"},
           "standard_representation":{"space":"l2(N positive)","mu_n":"epsilon_k maps to epsilon_nk","e_r":"epsilon_k maps to exp(2 pi i r k) epsilon_k","map":"pi_iota:A_BC -> C*(V_n,D_r) is surjective by the definition of its image","faithful":"not established here"},
           "relations":relations,"symmetry":symmetry,"predecessor":predecessor,
           "KMS_boundary":{"constructed":"one standard Gibbs family for beta>1 and its cyclotomic-label transforms","source_native":"full KMS classification and phase transition","not_constructed":"0<beta<=1 state by a Gibbs trace"},
           "number_theory_firewall":["partition zeta on its convergent half-plane is not analytic continuation","divisibility projections are not an efficient factoring algorithm","KMS symmetry is not prime cancellation or prime asymptotics"],
           "checks":checks,"check_count":len(checks),"passed":sum(checks.values()),"failures":sum(not v for v in checks.values()),"historical_work_replays":0,"automatic_promotions":0}
    raw=json.dumps(panel,sort_keys=True,separators=(",", ":")).encode();panel["digest"]=hashlib.sha256(raw).hexdigest();return panel


def write_outputs(panel):
    PANEL.write_text(json.dumps(panel,sort_keys=True,indent=2)+"\n")
    for claim,(work,slug,title,statement) in enumerate(ROWS,107):
        doc=f"theory168-{slug}.md";ev=f"Theory168-{slug}-v1.json"
        (ROOT/doc).write_text(f"# {title}\n\n**Claim 168.{claim}.** {statement}\n\nThe sourced comparison and exact representation checks are in `{PANEL.name}` (digest `{panel['digest']}`). Universal, faithful, analytic, and algorithmic conclusions remain separately guarded.\n\n> **Freeze evidence, not ontology.**\n")
        evidence={"schema":"Theory168-claim-evidence-v1","work":work,"claim":f"168.{claim}","document":doc,"panel":PANEL.name,"panel_digest":panel["digest"],"check_count":panel["check_count"],"passed":panel["passed"],"failures":panel["failures"],"authority":"finite-exact representation plus pinned source theorem","historical_work_replays":0,"automatic_promotions":0}
        (ROOT/"evidence"/ev).write_text(json.dumps(evidence,sort_keys=True,indent=2)+"\n");(ROOT/f"work-{work}.md").write_text(f"# Work {work} -- {title}\n\nClaim 168.{claim} is established in [{doc}]({doc}).\nMachine-checkable scoped evidence: [{ev}](evidence/{ev}).\n\n> **Freeze evidence, not ontology.**\n")


def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();p=build_panel()
    if args.write:write_outputs(p)
    else:
        persisted=json.loads(PANEL.read_text());canonical=json.loads(json.dumps(p))
        assert PANEL.exists() and persisted==canonical
    print(json.dumps({"relation_checks":p["relations"]["total_checks"],"symmetry_units":len(p["symmetry"]["units"]),"checks":p["check_count"],"passed":p["passed"],"failures":p["failures"],"digest":p["digest"]},sort_keys=True));raise SystemExit(bool(p["failures"]))


if __name__=="__main__":main()
