import sys
from pathlib import Path
d=Path(__file__).resolve().parent
sys.path.insert(0,str(d.parent))
from common import *
from verify import verify
a,z=candidate()
obj=witness(a,z)
# Round the proposed lower bound down on a fine dyadic lattice.
L=( (F(obj['U'])-T*F(9,10))*2**48 )//1
obj.update(L=str(F(L,2**48)),proof='bernstein')
dump(d/'candidate.json',obj)
verify(d)
