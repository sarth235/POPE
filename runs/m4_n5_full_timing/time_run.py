"""Measure elapsed wall time from Julia process launch to exit, including compilation."""
from pathlib import Path
import subprocess, time, sys, tempfile, hashlib
root = Path(__file__).resolve().parent
exe = Path(sys.argv[1]) if len(sys.argv)>1 else "julia"
script = root / "m4_full.jl"
data = root.parents[1] / "paperExamples/M4/foncs_N5_snr0.txt"
out = Path(tempfile.mkdtemp(prefix="measured_",dir=root))
print(out,flush=True)
with (out/"run.log").open("wb") as stream:
    start = time.perf_counter()
    code = subprocess.call([str(exe),"--startup-file=no","--threads=1",str(script)],stdout=stream,stderr=subprocess.STDOUT)
    elapsed = time.perf_counter() - start
if code:
    sys.exit(code)
summary = f"wall_seconds={elapsed:.6f}\n"
for p in (script, data, root.parents[1]/"scripts/console_homotopy.jl"):
    summary += f"{p.name} sha256={hashlib.sha256(p.read_bytes()).hexdigest()}\n"
(out/"timing.txt").write_text(summary)
print(summary)
