from pathlib import Path
import sys
folder=Path(__file__).resolve().parent
sys.path.insert(0,str(folder.parent))
from common import measurements,submit,Q
y=measurements()
h=y[:4][::-1]
p=max(range(4),key=lambda j:abs(h[j]))
assert h[p]
a=[Q(0)]*4
a[p]=y[4]/h[p]
submit(folder,a,y)

