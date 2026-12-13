from pathlib import Path
import sys
folder=Path(__file__).resolve().parent
sys.path.insert(0,str(folder.parent))
from common import measurements,submit
y=measurements()
energy=sum(x*x for x in y)
v=[int(j==4)-x*y[4]/energy for j,x in enumerate(y)]
assert v[4]
n=[x/v[4] for x in v]
factor=sum(u*x for u,x in zip(n,y))/sum(u*u for u in n)
z=[x-factor*u for x,u in zip(y,n)]
submit(folder,[-u for u in n[:4][::-1]],z)

