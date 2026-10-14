"""Capture a command's entire JSON stream as one reviewable JSON value.

Does not repair, discard or reinterpret output. A nonzero exit or non-JSON tail
is retained and reported. The invoked command may mutate only when its caller
explicitly supplies such a command; this wrapper has no implicit apply step.
"""
import argparse,json,subprocess,sys

def parse_stream(text):
 decoder=json.JSONDecoder();index=0;values=[]
 while index<len(text):
  while index<len(text) and text[index].isspace():index+=1
  if index==len(text):break
  value,index=decoder.raw_decode(text,index);values.append(value)
 return values

def main():
 parser=argparse.ArgumentParser(description=__doc__)
 parser.add_argument('command',nargs=argparse.REMAINDER);a=parser.parse_args()
 command=a.command[1:] if a.command[:1]==['--'] else a.command
 if not command:parser.error('Supply an explicit command after --')
 p=subprocess.run(command,text=True,capture_output=True)
 out=dict(schema='CompleteJSONCommandOutput-v1',command=command,returncode=p.returncode,stdout=p.stdout,stderr=p.stderr,automatic_promotions=0)
 try:
  out['outputs']=parse_stream(p.stdout);out['json_stream_valid']=True
 except json.JSONDecodeError as e:
  out.update(json_stream_valid=False,parse_error=str(e))
 print(json.dumps(out,indent=2,sort_keys=True))
 return p.returncode if p.returncode else (0 if out['json_stream_valid'] else 1)
if __name__=='__main__':sys.exit(main())
