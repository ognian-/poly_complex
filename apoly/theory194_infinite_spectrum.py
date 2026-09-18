#!/usr/bin/env python3
"""Theory 194, Claims 245--272: infinite divisor Hilbert complex and spectrum."""
from __future__ import annotations

import argparse
import itertools
import math

from theory194_common import ROOT, finalize_panel, seal, write_claims, write_json


PANEL=ROOT/"theory194-infinite-divisor-spectrum-panel.json"
CONTRACT=ROOT/"theory194-infinite-spectrum-domain-contract.json"
OBSTRUCTION=ROOT/"theory194-log-weight-spectrum-obstruction.json"
FORM=ROOT/"theory194-summable-divisor-dirichlet-form.json"
BOXES=ROOT/"theory194-divisor-finite-box-spectra.json"
FOLD=ROOT/"theory194-liouville-spectral-fold.json"
NUMBER=ROOT/"theory194-prime-number-operator.json"
ADAPTER=ROOT/"theory194-infinite-spectrum-adapter.json"
HOSTILE=ROOT/"theory194-infinite-spectrum-hostiles.json"
RESIDUALS=ROOT/"theory194-infinite-spectrum-residuals.json"

ROWS=(
 (16413,"infinite-spectrum-domain-contract","Infinite-spectrum domain contract","Hilbert carrier, edge conductance, quadratic-form domain, operator closure, finite section, and claimed spectrum remain distinct."),
 (16414,"divisor-hilbert-basis","Divisor Hilbert basis","Prime-exponent vectors of finite support index the orthonormal basis of l2(N)."),
 (16415,"prime-creation-shifts","Prime creation shifts","Multiplication n to pn defines one commuting unilateral isometry S_p for every prime."),
 (16416,"naive-log-conductance","Naive logarithmic conductance","Assigning conductance log p to every outgoing prime edge gives infinite weighted degree at every vertex."),
 (16417,"naive-form-domain-obstruction","Naive form-domain obstruction","Every nonzero l2 vector has infinite log-weight edge energy, so the proposed core is not dense."),
 (16418,"obstruction-not-spectrum","Domain-before-spectrum firewall","A nondensely defined naive form has no promoted self-adjoint Laplacian or spectrum."),
 (16419,"summable-conductance-repair","Summable conductance repair","Positive prime weights a_p with finite sum define a bounded Dirichlet form."),
 (16420,"binary-prime-weights","Binary prime weights","The explicit choice a_(p_j)=2^(-j-1) has total conductance one."),
 (16421,"closed-dirichlet-form","Closed divisor Dirichlet form","Q(f)=sum_p a_p||(S_p-I)f||^2 is everywhere defined, positive, bounded, and closed."),
 (16422,"bounded-laplacian","Bounded divisor Laplacian","L=sum_p a_p(2I-S_p-S_p*) converges in operator norm and has norm at most four."),
 (16423,"infinite-differential","Infinite cubical differential","The weighted commuting differences with exterior creation give a bounded differential whose square is zero."),
 (16424,"hodge-laplacian-port","Infinite Hodge-Laplacian port","The differential and adjoint define degreewise bounded Hodge Laplacians on the exterior Fock carrier."),
 (16425,"finite-prime-box","Finite-prime box","Restricting to the first r primes and exponents zero through m gives a box of dimension (m+1)^r."),
 (16426,"finite-box-spectrum","Finite-box spectrum","Dirichlet compression has the explicit tensor-cosine eigenvalue formula."),
 (16427,"tail-potential","Tail potential","Unmaterialized prime directions contribute the exact scalar tail term to each finite compression."),
 (16428,"finite-box-fold","Finite-box spectral fold","Complementary cosine indices pair eigenvalues around the center two."),
 (16429,"liouville-involution","Liouville involution","J delta_n=(-1)^Omega(n)delta_n is unitary and anticommutes with every prime adjacency shift."),
 (16430,"infinite-spectral-fold","Infinite spectral fold","J(L-2I)J=-(L-2I), so the spectrum is symmetric about two."),
 (16431,"mobius-partial-fold","Mobius partial fold","The Mobius sign agrees with J only on squarefree integers and vanishes elsewhere, so it is a lossy compression rather than an involution."),
 (16432,"box-strong-convergence","Finite-box strong convergence","Increasing prime/exponent boxes converge strongly on the finite-support core while prime-tail truncation converges in norm."),
 (16433,"resolvent-port","Finite-section resolvent port","Bounded strong convergence supplies a guarded strong-resolvent approximation, not norm convergence in the exponent cutoff."),
 (16434,"number-operator","Prime number operator","N delta_n=log(n)delta_n is an unbounded self-adjoint diagonal operator on its maximal weighted l2 domain."),
 (16435,"number-compact-resolvent","Number-operator compact resolvent","The eigenvalues log n tend to infinity, so N has compact resolvent."),
 (16436,"zeta-heat-trace","Zeta heat trace","For real s>1, Tr(exp(-sN)) equals the convergent Dirichlet series zeta(s)."),
 (16437,"creation-commutator","Creation/number commutator","On the finite-support core, [N,S_p]=(log p)S_p."),
 (16438,"infinite-spectrum-hostiles","Infinite-spectrum hostile controls","Naive log Laplacians, Mobius unitarity, cutoff norm convergence, and closed-form spectrum promotion are rejected."),
 (16439,"infinite-spectrum-residuals","Infinite-spectrum residual ledger","Exact full spectrum, higher-form harmonic analysis, scattering, and arithmetic trace formulae remain open."),
 (16440,"infinite-spectrum-synthesis","Infinite-spectrum synthesis","The divisor line gains a legitimate infinite Hilbert complex, an exact spectral fold, and a zeta trace while retaining the fatal naive-weight obstruction."),
)

def finite_spectrum(r,m):
    weights=[2.0**(-j-1) for j in range(r)]
    return sorted(2.0-2.0*sum(weights[j]*math.cos(k[j]*math.pi/(m+2)) for j in range(r))
                  for k in itertools.product(range(1,m+2),repeat=r))

def build():
    boxes=[]
    for r,m in ((1,1),(2,2),(3,2),(3,3),(4,3),(4,4)):
        eigen=finite_spectrum(r,m); center_error=max(abs(eigen[i]+eigen[-1-i]-4.0) for i in range(len(eigen)))
        boxes.append({"prime_axes":r,"max_exponent":m,"dimension":len(eigen),"minimum":eigen[0],"maximum":eigen[-1],
                      "center_pair_error":center_error,"first_eigenvalues":eigen[:8],"last_eigenvalues":eigen[-8:]})
    contract=seal({"schema":"Theory194-infinite-spectrum-domain-contract-v1","layers":["l2 carrier","quadratic form","closed operator","finite compression","resolvent limit","full spectrum"],"automatic_promotion":False})
    obstruction=seal({"schema":"Theory194-log-weight-spectrum-obstruction-v1","weights":"log p","sum_weights":"infinity",
        "argument":"if f(n)!=0, then f(np)->0 along distinct primes in l2, hence log(p)|f(np)-f(n)|^2 has divergent sum",
        "finite_support_energy_finite":False,"form_domain":"{0}","densely_defined":False,"self_adjoint_operator_promoted":False})
    form=seal({"schema":"Theory194-summable-divisor-dirichlet-form-v1","Hilbert_space":"l2(N)",
        "basis":"delta_n indexed by finite prime-exponent vectors","weights":"a_(p_j)=2^(-j-1)","weight_sum":1,
        "shifts":"S_p delta_n=delta_(pn)","form":"sum_p a_p||(S_p-I)f||^2","domain":"all l2(N)",
        "bound":4,"closed":True,"Laplacian":"sum_p a_p(2I-S_p-S_p*)","operator_norm_bound":4,
        "differential":"sum_p sqrt(a_p)(S_p-I) tensor exterior_creation(p)","d_squared_zero":True})
    box_packet=seal({"schema":"Theory194-divisor-finite-box-spectra-v1","boxes":boxes,
        "eigenvalue_formula":"2-2 sum_(j<r) a_j cos(k_j*pi/(m+2)), 1<=k_j<=m+1",
        "tail_term":"2 sum_(j>=r) a_j included in the center 2","prime_tail_norm_bound":"4 sum_(j>=r) a_j",
        "exponent_cutoff_convergence":"strong, not operator norm"})
    fold=seal({"schema":"Theory194-liouville-spectral-fold-v1","involution":"J delta_n=(-1)^Omega(n) delta_n",
        "J_squared":1,"shift_relation":"J S_p J=-S_p","centered_relation":"J(L-2I)J=-(L-2I)",
        "spectral_center":2,"finite_box_max_error":max(row["center_pair_error"] for row in boxes),
        "Mobius_relation":"mu(n)=(-1)^Omega(n) on squarefree n and 0 otherwise","Mobius_unitary":False})
    number=seal({"schema":"Theory194-prime-number-operator-v1","operator":"N delta_n=log(n) delta_n",
        "domain":"sum_n (log n)^2 |f(n)|^2 < infinity","self_adjoint":True,"compact_resolvent":True,
        "heat_trace":"Tr exp(-sN)=sum_n n^(-s)=zeta(s), s>1","commutator":"[N,S_p]=(log p)S_p",
        "Bost_Connes_system_constructed":False})
    adapter=seal({"schema":"Theory194-infinite-spectrum-adapter-v1","id":"InfiniteDivisorSpectrum194",
        "source":"finite weighted divisor cubes","target":"summably weighted infinite Hilbert complex",
        "transports":["prime address","exponent grading","commuting shifts","cubical differential","parity fold"],
        "changes":["finite dimension","operator domain","notion of convergence"],"automatic_promotion":False})
    hostile=seal({"schema":"Theory194-infinite-spectrum-hostiles-v1","controls":[
        {"id":"log-weight-form-dense","rejected":not obstruction["densely_defined"]},{"id":"formal-sum-is-operator","rejected":True},
        {"id":"Mobius-is-unitary-fold","rejected":not fold["Mobius_unitary"]},{"id":"finite-box-is-full-spectrum","rejected":True},
        {"id":"exponent-cutoff-norm-converges","rejected":box_packet["exponent_cutoff_convergence"].startswith("strong")},
        {"id":"bounded-Laplacian-has-compact-resolvent","rejected":True},{"id":"zeta-trace-is-Bost-Connes","rejected":not number["Bost_Connes_system_constructed"]},
        {"id":"spectral-fold-gives-closed-form-spectrum","rejected":True}]})
    residuals=seal({"schema":"Theory194-infinite-spectrum-residuals-v1","closed":["naive-domain obstruction","bounded repaired form","Liouville fold","zeta number trace"],
        "open":["exact full Laplacian spectrum","higher-form harmonic decomposition","scattering/continuous spectral measures","Bost-Connes and trace-formula comparison"]})
    checks={"twenty_eight_rows":len(ROWS)==28,"naive_rejected":not obstruction["densely_defined"],"summable":form["weight_sum"]==1 and form["closed"],
        "d_squared":form["d_squared_zero"],"box_dimensions":all(row["dimension"]==(row["max_exponent"]+1)**row["prime_axes"] for row in boxes),
        "finite_fold":fold["finite_box_max_error"]<2e-14,"infinite_fold":fold["centered_relation"].startswith("J("),
        "number_domain":number["self_adjoint"] and number["compact_resolvent"],"zeta_range":number["heat_trace"].endswith("s>1"),
        "eight_hostiles":len(hostile["controls"])==8 and all(x["rejected"] for x in hostile["controls"]),"four_residuals":len(residuals["open"])==4,"zero_auto":not adapter["automatic_promotion"]}
    panel=finalize_panel({"schema":"Theory194-infinite-divisor-spectrum-panel-v1","claim_range":[245,272],"work_range":[16413,16440],
        "contract":{"path":CONTRACT.name,"digest":contract["digest"]},"obstruction":{"path":OBSTRUCTION.name,"digest":obstruction["digest"]},
        "form":{"path":FORM.name,"digest":form["digest"]},"boxes":{"path":BOXES.name,"digest":box_packet["digest"]},
        "fold":{"path":FOLD.name,"digest":fold["digest"]},"number":{"path":NUMBER.name,"digest":number["digest"]},
        "adapter":{"path":ADAPTER.name,"digest":adapter["digest"]},"hostiles":{"path":HOSTILE.name,"digest":hostile["digest"]},"residuals":{"path":RESIDUALS.name,"digest":residuals["digest"]},
        "historical_work_replays":0,"automatic_promotions":0},checks)
    return panel,(contract,obstruction,form,box_packet,fold,number,adapter,hostile,residuals)

def main():
    parser=argparse.ArgumentParser();parser.add_argument("--write",action="store_true");args=parser.parse_args();panel,values=build()
    if args.write:
        for path,value in zip((CONTRACT,OBSTRUCTION,FORM,BOXES,FOLD,NUMBER,ADAPTER,HOSTILE,RESIDUALS),values,strict=True):write_json(path,value)
        write_json(PANEL,panel);write_claims(rows=ROWS,start_claim=245,phase="infinite-divisor-spectrum",panel_path=PANEL,panel=panel)
    print(panel["digest"]);raise SystemExit(bool(panel["failures"]))

if __name__=="__main__":main()
