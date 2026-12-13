from verify import *
import subprocess
J,w=grid_candidate()
L=F(math.floor((J-T*F(3,4))*10**14),10**14)
save('candidate.json',dict(candidate=w,L=str(L)))
subprocess.run([sys.executable,'-X','utf8','verify.py'],check=True)
print('Verified',float(J/2))
