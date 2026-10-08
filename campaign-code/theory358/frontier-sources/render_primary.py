from html.parser import HTMLParser
from pathlib import Path
import re
class Text(HTMLParser):
 def __init__(self):super().__init__();self.out=[];self.math=False;self.annotation=False;self.tex=[];self.script=False
 def handle_starttag(self,t,a):
  if t in ('script','style'):self.script=True
  if t=='math':self.math=True;self.tex=[]
  if t=='annotation' and self.math:self.annotation=True
  if t in ('p','h1','h2','h3','h4','h5','h6','li') and not self.math:self.out.append('\n')
 def handle_endtag(self,t):
  if t in ('script','style'):self.script=False
  if t=='annotation':self.annotation=False
  if t=='math':self.math=False;self.out.append(' $'+''.join(self.tex)+'$ ')
  if t in ('p','h1','h2','h3','h4','h5','h6','li') and not self.math:self.out.append('\n')
 def handle_data(self,s):
  if self.script:return
  if self.annotation:self.tex.append(s)
  elif not self.math:self.out.append(' '+s.strip()+' ')
D=Path(__file__).resolve().parent
p=Text();p.feed((D/'angular-2601.14116v1.html').read_text())
s=''.join(p.out);s='\n'.join(re.sub(r'\s+',' ',x).strip() for x in s.splitlines() if x.strip())
(D/'angular-2601.14116v1-logical.txt').write_text(s+'\n')
print(len(s.splitlines()))
