from common_v1 import *
import datetime
spec={
'2610.13803':('integralinterval versus polynomialinterval','I tensoractualcubicalcochains, changedF/G','Right-homotopies-short.tex',[(342,376),(459,510)]),
'2610.20376':('filteredSchurunitcancellation','259basisactualGysin, changedweightshear','main.tex',[(347,425),(468,622)]),
'2610.12748':('signedMilnorWittcellularcontraction receivercomparison','actualCM3abeliansurfacefunctionfield and Gysinweights',None,[(100,150),(450,490)]),
'2610.20329':('finiteequivariantgeneration andcollapseguard','actual373symmetrizer and locallyreversiblerecorder','klein_four_generation_v6.tex',[(55,82)]),
'2610.10586':('universalpartialpresentations andsquare-rootcompletion','actual144generatingdomain and signed25primitivecoboundary','smith.tex',[(57,95)]),
'2610.19205':('cyclotomicpolynomialSmith andmatrixpowers','actualconditional98centralinvolutionlattice',None,[(145,187)]),
'2610.21953':('rationalPostnikovintegration coefficientboundary','actualpolynomialdeckcokernel2powerstorsion','introduction.tex',[(1,30)]),
'2610.06531':('completegraphsquaredstress objectiveguard','actualWork2successor324coordinates',None,[(110,148)]),
'2610.10095':('fixedfour-operationarithmetic schedules withactualcostseparation','actualGammaexp-stepunreducedrationalarithmetic',None,[(110,145)])}
rows=[]
for sid,(mechanism,receiver,name,ranges)in spec.items():
 root=R.parent/'poly-assist/sources/arxiv'/sid/'source';paths=[root/name]if name else sorted(root.glob('*.tex'));assert paths
 # Pin all TeXinputs for source provenance; exact source body is retained read-only externally.
 pins=[]
 for p in paths:
  text=p.read_text(errors='replace');assert text;pins.append(pin(p))
 rows.append(dict(source=sid,source_version='mirroredunversionedsource;sha256pinsidentifyexactbody',mechanism=mechanism,actual_receiver=receiver,source_body_pins=pins,read_ranges=ranges,source_scoped_only=True,automatic_promotions=0))
write('source-body-verification-v1.json',dict(schema='Theory434IntegralSourceBodies-v1',rows=rows,source_mirror_read_only=True,automatic_promotions=0))
