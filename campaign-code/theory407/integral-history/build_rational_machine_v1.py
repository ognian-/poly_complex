from pathlib import Path
D=Path(__file__).parent
s=Path('campaign-code/theory405/review-integral/binary_filter_machine_v2.py').read_text().split('def main():')[0]
s=s.replace("Theory405BinaryFilterMachineRequest-v1","Theory407RationalPairMachineRequest-v1")
s=s.replace("mass=324+k;N=mass+1","mass=324+k; postmass=mass+1; nextmass=mass+2; histden=mass+3;N=mass+4")
s=s.replace("stages.append((bank0,[mass],[[1]*81],'initial-total'))", "stages.append((bank0,[mass],[[1]*81],'initial-total'))\n stages.append((finalbank,[postmass],[[1]*81],'posterior-denominator'))\n stages.append((coarse,[nextmass],[[1]*k],'next-law-denominator'))\n stages.append(([mass],[histden],[[q**(len(history)-1)]],'history-denominator'))")
s=s.replace("assert [str(F(x,q*m))for x in co]==reference['next_coarse_law']", "assert [str(F(x,q*m))for x in co]==reference['next_coarse_law']\n pm,nm,hd=readbank([postmass,nextmass,histden]);assert pm==m and nm==q*m and hd==m0*q**(len(history)-1)\n rational_pairs={'posterior':[[str(vv),str(pm)]for vv in v], 'next_coarse_law':[[str(vv),str(nm)]for vv in co], 'history_probability':[str(pm),str(hd)]}\n assert sum(F(*map(int,z))for z in rational_pairs['posterior'])==1 and sum(F(*map(int,z))for z in rational_pairs['next_coarse_law'])==1\n output_tape={'tracks':{'posterior_numerators':finalbank,'posterior_denominator':postmass,'next_coarse_numerators':coarse,'next_coarse_denominator':nextmass,'history_numerator':postmass,'history_denominator':histden},'nonblank_columns':[[int(pos),''.join(sym)]for pos,sym in sorted(tape.items())if pos>=0 and sym!=blank]}" )
s=s.replace("schema='Theory405BinaryFilterMachineResponse-v2',status='PASS'", "schema='Theory407RationalPairMachineResponse-v1',status='PASS',rational_pairs=rational_pairs,output_tape=output_tape")
s=s.replace("'rational_normalization':True,'rational_gcd_on_tape':False", "'rational_normalization':False,'rational_gcd_on_tape':False,'canonical_reduction_for_display_only':True")
s=s.replace("authority='separately callable bounded source-FiniteMachine integer-DAG constructor with literal initial configuration; original seven-rule recorder admission absent'", "authority='separately callable finite machine producing exact positive-denominator rational pairs on retained tape; pairs need not be reduced'" )
# This variable is read by the seven-rule adapter, never used as a machine oracle.
s=s.replace(" while True:\n  sym=tape.get(head,blank);", " globals()['_machine']={'step':step,'blank':blank,'initial':dict(tape),'state':state,'trace':[],'encode_state':encode_state,'encode_symbol':encode_symbol}\n while True:\n  sym=tape.get(head,blank);")
s=s.replace("  tape[head]=write;head+=move;steps+=1", "  globals()['_machine']['trace'].append((state,head,sym,ns,write,move))\n  tape[head]=write;head+=move;steps+=1")
s='"""Generated changed source FiniteMachine: exact rational pair output tracks. See build_rational_machine_v1.py for changes against reviewed405. No gcd reduction is claimed."""\n'+s
(D/'rational_pair_machine_v1.py').write_text(s)
# Adapt the literal seven-rule interpreter; no row or inverse changes.
r=Path('campaign-code/theory406/integral-history/recorder_lowering_v1.py').read_text();start=r.index('def compile_source(');end=r.index('\ndef execute(',start)
r=r[:start]+'''def compile_source(z):
 ns={'__file__':str(SRC)};exec(compile(SRC.read_text(),str(SRC),'exec'),ns);result=ns['execute'](z);return ns['_machine'],result
'''+r[end:]
r=r.replace("campaign-code/theory405/review-integral/binary_filter_machine_v2.py","campaign-code/theory407/integral-history/rational_pair_machine_v1.py").replace('Theory406OriginalSevenRuleLoweringResponse-v1','Theory407RationalSevenRuleResponse-v1').replace('Theory405BinaryFilterMachineRequest-v1','Theory407RationalPairMachineRequest-v1').replace('Theory406OriginalRecorderCompilation-v1','Theory407RationalPairRecorderValidation-v1')
r=r.replace("'Rational normalization is still host reporting.'", "'Exact normalized rational pairs are written on tape; canonical gcd reduction is not claimed.'")
r=r.replace("rows=[]\n for hist,kind", "rows=[]\n for hist,kind").replace("[([0,1,2],'positive'),([1,2,0,1],'changed')]", "[([0,1],'positive'),([1,2,0],'changed')]")
r=r.replace("print(json.dumps(out));return 0", "print(json.dumps(out));return 0")
r=r.replace("json.loads(raw,object_pairs_hook=pairs)", "json.loads(raw,object_pairs_hook=pairs,parse_constant=lambda x: (_ for _ in ()).throw(ValueError('nonfinite JSON number')))")
r=r.replace('from pathlib import Path','from pathlib import Path\nfrom radix_geometry_v1 import builder')
r=r.replace("m,result=compile_source(z);step=", "m,result=compile_source(z);radix_probe,radix_meta=builder(m,result);radix_rows={};step=")
r=r.replace("oldcontrol=control;read=symbol(head);dest=newcontrol;wc,wl,wm=write", "oldcontrol=control;read=symbol(head);dest=newcontrol;wc,wl,wm=write\n  if rule not in radix_rows:radix_rows[rule]=radix_probe(oldcontrol,read,dest,write,move,symbol(head-1))")
r=r.replace("'original_result':result,'recorder':", "'original_result':result,'radix_geometry':dict(radix_meta,first_occurrence_each_rule=radix_rows),'recorder':")
r=r.replace("'Numeric radix branch geometry, prescribed force(0,x), original12physical endpoints and physical clock are not supplied.'", "'Actual finite alphabet radix branch geometry is supplied; prescribed force(0,x), original12physical endpoints and physical clock remain.'")
r=r.replace('The physical source force, numeric radix realization and rational reporting remain separate.','Exact rational pairs and numerical radix branches are supplied. Physical source force and canonical gcd reduction remain separate.')
(D/'rational_recorder_v1.py').write_text(r)
print('generated rational tape machine and unchanged literal seven-rule adapter')
