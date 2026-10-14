from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'runtime'))
from strict_adapter_v1 import main
if __name__=='__main__':raise SystemExit(main('campaign-code/theory413/review-runtime/coupling-dependencies-v2.json','cb856cd4dba25d5883f29381a1e90912251be69b3056e0e3fad75ff22f987c23'))
