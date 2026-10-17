"""Candidate source applications and direct service contracts for root admission."""
from build_packet_v1 import pin,ref,save,D,ROOT,read
sources=[]
def source(id,url,anchors,claim,application,evidence,guard,status='receiver-local-source-application'):
 sources.append(dict(id=id,url=url,anchors=anchors,source_content=claim,receiver_application=application,source_to_execution=[pin((D/x).resolve())for x in evidence],guards=guard,authority='Candidate written/exact receiver application; independent review and root admission required',status=status,automatic_promotions=0))
source('milne-CM-v010-2020','https://www.jmilne.org/math/CourseNotes/CM.pdf',['I2 Propositions2.2,2.4; Riemann forms pp24-26','I4 Definition4.10 and Serre character group'],
 'Complex-linear lattice maps define torus homomorphisms; positive integral Riemann forms supply projectivity; infinity types are integral embedding functions with conjugate-sum constraint.',
 'Exact original CM3 product and C15 marked maps; literal doubled compact minus60 carrier; integral rank5/index2 CM15 infinity-type test.',
 ['source-cache-observation-v3.json','cm-geometric-maps-derivation-v1.md','cm-carrier-probe-output-v1.json','cm3-curve-maps-output-v1.json'],
 ['Our E(x,Jx)>0 convention is explicit.','Abstract infinity-type identity is not a geometric cycle or primitive CM15 H1 map.'])
source('voight-quaternion-v107u-2026','https://jvoight.github.io/quat-book.pdf',['Proposition14.6.7; PDFpage244 printed224'],
 'A quadratic field embeds in a quaternion algebra exactly when no ramified place splits in that field.',
 'Hamilton single-carrier minus15 obstruction at2, also proved independently by primitive sum-of-three-squares modulo8 and4; a doubled receiver is then constructed.',
 ['source-cache-observation-v3.json','cm-geometric-maps-derivation-v1.md','cm-carrier-probe-output-v1.json'],
 ['Single rational Hamilton commutant only; doubled8-dimensional lattice is a different receiver.'])
source('semmel-vanstraten-1211.6200v2-DGR','https://download.uni-mainz.de/mathematik/Algebraische%20Geometrie/DvS-Publikationen/An-abelian-surface-with1-6-polarization.pdf',['Sections6-7 pp2983-2986; AppendixC'],
 'The smooth undeformed DGR compactification is E(j0)^2 embedded by a (1,6) polarization; degree-two sections include three additional functions.',
 'Global Hermitian minimum3 and an Eisenstein reduction uniqueness proof identify our originalCM3 polarization abstractly with this source surface; dimension21 versus24 exposes missing quadratic sections for the compiler.',
 ['source-cache-additions-v1.json','dgr-polarized-comparison-derivation-v1.md','dgr-hermitian-probe-output-v1.json'],
 ['No literal DGR-to-original coordinate/marking map or open-complement identification.','Source geometry is established literature; novelty of receiver-specific connections is not certified.'])
source('howe-zhu-math0002205','https://arxiv.org/pdf/math/0002205',['Proposition3 PDFpage4'],
 'Absolute simplicity is tested from powers of Frobenius for a simple finite-field abelian variety.',
 'Actual normalized D4/D5 finite-field counts yield reducible polynomials at7 and13, so the intended simplicity entry condition fails; preserve the failed route and finer-splitting research question.',
 ['source-cache-additions-v1.json','c49-frobenius-derivation-v1.md','c49-frobenius-probe-output-v1.json'],
 ['Computational candidate pending normalization review.','No characteristic-zero split or all-prime assertion.'],status='entry-hypothesis-tested-and-not-met')
source('villaflor-loyola-1812.03964v5-conic-periods','https://arxiv.org/abs/1812.03964',['Corollary8.3 and the inherited429 exact512plane intersection receiver'],
 'The source intersection mechanism determines the exact cup pairing of these linear cycles.',
 'Consume the reviewed429 cup matrix and prove a full512-pairing-to-equation inverse with denominator bound64 and finite343direction Haar diagonal.',
 ['plane-pairing-inverse-derivation-v1.md','plane-inverse-validation-v1.json'],
 ['The source cup formula and ranks are inherited inputs. The new inverse is restricted to the plane-generated rational class module.','No original24/Pham or integral saturation claim.'])
save('source-execution-v1.json',dict(schema='Theory430RootSourceExecution-v1',sources=sources,automatic_promotions=0,root_adjudicated=False,novelty_boundary='Established mechanisms; receiver-specific constructions and residuals are distinct. Read-only source observation and exact execution are not automatic atlas promotion.'))
contracts=[]
def service(id,impl,schema,receiver,positive,changed,evidence,dependencies,records,guards,cap):
 contracts.append(dict(id=id,implementation=pin(impl),input_schema=schema,positive=pin(positive),changed=pin(changed),evidence=[pin(x)for x in evidence],dependencies=[pin(x)for x in dependencies],receiver=receiver,record_ids=records,guards=guards,environment='python',arguments=['{input}'],max_input_bytes=cap,timeout_seconds=120,native_composable=False,automatic_promotions=0))
service('t430-original-CM3-C15-marked-H1-checked-v1',D/'cm3_h1_service_v1.py','Theory430CM3H1Input-v1','original-CM3-to-C15-elliptic-factor',D/'requests/cm3-positive-v1.json',D/'requests/cm3-changed-v1.json',[D/'cm3-service-validation-v1.json'],[D/'cm3-curve-maps-output-v1.json',D/'cm-geometric-maps-derivation-v1.md'],['t430-root-original-CM3-geometric-marked-H1'],['Chosen originalCM3 Hodge structure and literal mark.','Elliptic C15 factor only; primitiveCM15 component is zero.','H1/cohomology transpose distinct from originalH3; transported(1,6) polarization retained.'],4096)
service('t430-full-plane-pairing-inverse-checked-v1',D/'plane_pairing_inverse_v1.py','Theory430PlanePairingInput-v1','ordered512-plane-generated-rational-class-module',D/'requests/plane-ambient-v1.json',D/'requests/plane-changed-v1.json',[D/'plane-inverse-validation-v1.json'],[D/'plane-pairing-inverse-derivation-v1.md'],['t430-root-full-plane-pairing-inverse-and-Haar'],['Exact rational plane-generated module on unitparameterbidisk; not arbitraryH4.','Signed rational cycle coefficients; no effectivity, integral saturation, optimal denominator or original24/Pham mark.','FiniteHaar cup basis is not an infiniteRDIC operator identification.'],131072)
T=ROOT/'campaign-code/theory430/trajectory'
deps=[ROOT/p['path']for p in read(T/'implementation-pins-v1.json')['dependencies']]+[T/'implementation-pins-v1.json']
service('t430-full-plane-action-pipeline-checked-v1',T/'plane_pipeline_v1.py','Theory430PlanePipelineInput-v1','ordered512-plane-generated-rational-class-module',T/'requests/positive.json',T/'requests/changed-action.json',[T/'evaluation-v1.json'],deps,['t430-root-full-plane-typed-trajectory'],['Two separately callable children, no native grammar composition.','Primitive second-stage receiver and distinctfiber/rootactions.','One family, no learned model or positive whole-lineage generalization.'],131072)
save('candidate-contracts-v1.json',dict(schema='Theory430RootCandidateServiceContracts-v1',contracts=contracts,automatic_promotions=0,root_adjudicated=False))
print('source applications',len(sources),'candidate services',len(contracts))
