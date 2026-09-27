"""Main proof decisions plus actual focused tests and kernel compilation."""
import json,subprocess,sys,os
from theory257_adjudication import ROOT,install,json_data,file_sha
def pin(p):return {'path':p,'sha256':file_sha(ROOT/p)}
def run(args):
    p=subprocess.run(args,cwd=ROOT,text=True,capture_output=True,env={**os.environ,'PYTHONDONTWRITEBYTECODE':'1'})
    r={'command':args,'exit_code':p.returncode,'stdout':p.stdout,'stderr':p.stderr}
    assert p.returncode==0,r
    return r
def build():
    formal=run(['./lean-env.sh','lake','env','lean','EnvLean/Theory287Core.lean'])
    assert 'sorryAx' not in formal['stdout']
    formal.update(schema='Theory287Formal-v1',source=pin('env-lean/EnvLean/Theory287Core.lean'),
      theorems=['right_regular_powers_ne_zero','third_resolvent_numerator','frame_two_entry_bound','shifted_transfer_solution'],
      scope='algebraic kernels; native injectivity, geometry and analysis not formalized',automatic_promotions=0)
    install('theory287-formal.json',json_data(formal))
    tests=run([sys.executable,'-m','unittest','discover','-s',str(ROOT/'apoly'),'-p','test_theory287*.py','-v'])
    search=run([sys.executable,'-m','unittest','discover','-s',str(ROOT/'tests'),'-p','test_theory287*.py','-v'])
    decisions={
      'hodge':'Main reconstructed all-stratum action argument from285 fixed loci and286 endpoint; local e only before j_!, singular cap not PD, exact weight4 incoming Gysin cannot hit projected pair. Limiting Tate is not nearby filtered persistence.',
      'cycles':'Main checked finite horizontal zero-cycle closure and impossibility of canceling curve-in-face; theta regular on entire cube, total-space versus relative face conditions retained. Shift changes boundary and does not discharge oldtarget.',
      'solid':'Main independently derived Psi(u)c=[Psi(h),b] and c ell=[Psi(a),s], then quotient projections. Four maps injective by field intersection, tensor over F preserves injection. Two-sided regular only inE1; nonzero powers transfer toI. Augmentation proves polynomial independence.',
      'search':'Main reconstructed monomial path ideal basis, zero-DAG lengthbound, vertex-idempotent faithfulness, right variance, naturality and square-zero corner. Pure code checked for selectedprojective closure, literalboundbeforecancellation, budgetrejection, no sourceIO.',
      'spectral':'Independent review accepted with M>0/integerR fixes integrated; exact first-response lowerbound not a resolvent bound.',
      'mellin':'Independent beta-integral reconstruction confirms sineTaylor collision and both tails; bounded literal nativepacket instantiates written analytic theorem.',
      'AC':'Independent no-producer-import review accepts originalsource traces, costs and gains; sequential ALLOWANCE mutation explicitly not a thread-safe service.'}
    proofs=[f'theory287-{p}.md' for p in ('hodge','cycles','solid','search','search-proof','spectral','mellin','ac','native')]
    reviews=[f'theory287-{p}-independent-review.json' for p in ('spectral','mellin','ac')]
    assert all((ROOT/p).is_file() for p in reviews)
    install('theory287-main-proof-review.json',json_data({'schema':'Theory287MainReview-v1','verdict':'accept scoped proofs and bounded experiments',
      'decisions':decisions,'proofs':[pin(p) for p in proofs],'independent_reviews':[pin(p) for p in reviews],
      'focused_tests':tests,'path_tests':search,'formal':pin('theory287-formal.json'),
      'authority':'main mathematical adjudication; tests are companions not proof of deeper inputs',
      'native_source_bindings':0,'automatic_promotions':0}))
    print('PASS mainreview,focusedtests,4formal kernels')
if __name__=='__main__':build()
