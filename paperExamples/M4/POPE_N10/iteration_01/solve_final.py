import sys
from pathlib import Path
d=Path(__file__).resolve().parent
sys.path.insert(0,str(d.parent))
from common import *
from verify import verify
obj=witness(*candidate())
obj.update(L=str(F(obj['U'])-T*F(99,100)),proof='box')
dump(d/'candidate.json',obj)
verify(d)
