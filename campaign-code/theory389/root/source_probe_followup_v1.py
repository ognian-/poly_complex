"""Apply the freshly retrieved source mechanisms with literal local guards."""
from pathlib import Path
import json,hashlib,sys
from sage.all import QQ,matrix
ROOT=Path(__file__).resolve().parents[3];OUT=Path(__file__).resolve().parent
sys.path.insert(0,str(ROOT/'campaign-code/theory387/root'))
from metric_profile_service_v1 import encode
from carry_entropy_service_v1 import execute as carry
from nonproduct_scale_service_v1 import execute as nonproduct

def pin(p):
    b=(ROOT/p).read_bytes();return dict(path=p,bytes=len(b),sha256=hashlib.sha256(b).hexdigest())
def put(p,d):
    f=OUT/p;f.write_text(json.dumps(d,sort_keys=True,indent=2)+'\n');return pin(str(f.relative_to(ROOT)))

def main():
    J=matrix(QQ,[[1,0],[0,0],[0,1],[0,0]]);E=J.transpose()
    T=matrix(QQ,[[0,-1,0,0],[1,0,0,0],[0,0,0,-1],[0,0,1,0]])
    P=matrix.diagonal(QQ,[0,1,0,1]);R=P*T*J
    assert T.transpose()==-T and P.transpose()==P and E==J.transpose()
    assert R.transpose()==-E*T*P and R.transpose()*R==matrix.identity(QQ,2)
    wrong=-E*P*T;assert wrong*R==0
    riesz=put('source-riesz-adjoint-order-probe-v1.json',dict(schema='Theory389FiniteSourceAdjointOrderProbe-v1',J=encode(J),E=encode(E),T=encode(T),Pi=encode(P),R=encode(R),correct_adjoint=encode(-E*T*P),reordered_adjoint=encode(wrong),correct_Rstar_R=encode(R.transpose()*R),reordered_product=encode(wrong*R),authority='Independent finite algebra application of adjoint reversal; this J is a linear isometry, not supplied as an algebra embedding/conditional expectation.',source_hypotheses_not_transferred=['Baby-Fock algebra and state-preserving conditional expectation','Modular-compatible Lp extensions','Dimension-free Lp bounds or actual original Psi Riesz transform'],automatic_promotions=0))
    character=put('source-character-acyclicity-guard-v1.json',dict(schema='Theory389CharacterResolutionGuard-v1',actual_receiver='Absolute interval times finite(C2)^N cylinder complex',group_ring_boundary=[['-1'],['1']],each_character_complex_dimensions=[2,1],each_character_boundary_rank=1,each_character_H0_dimension=1,each_character_H1_dimension=0,source_requires_H0_dimension='delta_(chi,1)',nontrivial_character_guard_rejected=True,reason='The actual retained H0 is the regular group module, not the source trivial resolved module. This persists at every positive depth.',reopening='Provide a genuine group resolution with the source exact acyclicity/rank hypotheses; changing to a relative interval is a different receiver.',automatic_promotions=0))
    carrytests=[]
    cases=[('base',dict(schema='RetainedCarryEntropyInput-v1',depth=2,bit_probability='4/9',law='two-independent-iid-bit-words'),False),('changed',dict(schema='RetainedCarryEntropyInput-v1',depth=3,bit_probability='2/5',law='two-independent-iid-bit-words'),False),('hostile-correlated',dict(schema='RetainedCarryEntropyInput-v1',depth=2,bit_probability='4/9',law='physical-correlated-mu-theta'),True)]
    for name,z,bad in cases:
        ip=put('cantor-examples/carry-'+name+'-input-v1.json',z)
        try:r=carry(z)
        except ValueError as e:
            assert bad;r=dict(status='guard-rejected',reason=str(e),automatic_promotions=0)
        else:assert not bad
        carrytests.append(dict(input=ip,output=put('cantor-examples/carry-'+name+'-output-v1.json',r)))
    corrected=[]
    for name in ['torus-metric-0','torus-metric--1_5']:
        ip='campaign-code/theory389/root/new-experiments/'+name+'-input-v1.json';z=json.loads((ROOT/ip).read_text())
        corrected.append(dict(input=pin(ip),output=put('new-experiments/'+name+'-output-v2.json',nonproduct(z))))
    sources=[dict(paper='2609.24458v1',source=pin('../poly-assist/sources/arxiv/2609.24458v1/source/Youn26.tex'),read_lines=[1385,1420],role='finite-adjoint-mechanism-only; original operator-algebra theorem not instantiated',execution=riesz),dict(paper='2609.24573v1',source=pin('../poly-assist/sources/arxiv/2609.24573v1/source/finalmainfile.tex'),read_lines=[550,585],role='literal-source-hypothesis-investigation',execution=character),dict(paper='2609.19299v1',source=pin('../poly-assist/sources/arxiv/2609.19299v1/source/main__45_.tex'),read_lines=[499,540],role='actual-finite-product-law-source-block-mechanism',execution=carrytests)]
    receipt=put('root-source-followups-v1.json',dict(schema='Theory389RootProspectiveSourceFollowups-v1',search_question_freeze=pin('campaign-code/theory389/root/prospective-search/questions-before-search-v1.json'),sources=sources,Lang=dict(source=pin('campaign-code/theory389/integral-history/sources/lang-1998.pdf'),read_pdf_pages=[2,3,4,5],role='compact subgroup Walsh/MRA finite adapter; metric and integral lattice are new receiver data'),Farsi=dict(source=pin('campaign-code/theory389/integral-history/sources/farsi-1701.05321v1.pdf'),read_text_lines=[1920,1966],role='weighted child-complement comparison; actual path factorization supplied by integral lane, no transfer from a bare chain complex'),Schur=dict(source=pin('campaign-code/theory388/root/source-mechanism-read-v1.json'),changed=pin('campaign-code/theory389/root/source-schur-changed-instances-v1.json')),automatic_promotions=0))
    put('root-experiment-validation-v2.json',dict(schema='Theory389RootAdditiveValidation-v2',status='PASS',previous=pin('campaign-code/theory389/root/root-experiment-validation-v1.json'),qualification='Use v2 torus outputs for the original cochain metric and separately labelled chain comparison. Other unchanged experiment outputs remain inputs.',corrected_torus_outputs=corrected,main_torus_output=pin('campaign-code/theory389/root/cantor-examples/torus-output-v2.json'),new_carry_tests=carrytests,source_followups=receipt,formal_kernel=pin('env-lean/EnvLean/Theory389RetainedScale.lean'),lean_output=pin('campaign-code/theory389/root/lean-retained-scale-v2.txt'),automatic_promotions=0))
    print(json.dumps(dict(status='PASS',fresh_sources=3,carry_tests=len(carrytests),corrected_torus_cases=len(corrected))))

if __name__=='__main__':main()
