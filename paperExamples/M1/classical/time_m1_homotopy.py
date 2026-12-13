"""Time one fresh M1 solve. Usage: python time_m1_homotopy.py [julia-executable]"""

from pathlib import Path
import subprocess
import sys
import time

if __name__ == "__main__":
    julia = sys.argv[1] if len(sys.argv) > 1 else "julia"
    command = [julia, str(Path(__file__).resolve().with_suffix(".jl"))]
    start = time.time()
    run = subprocess.run(command, capture_output=True, text=True)
    seconds = time.time() - start
    print(run.stdout, end="")
    print(run.stderr, end="", file=sys.stderr)
    run.check_returncode()
    print(f"Single-run wall time (Julia launch to exit): {seconds:.4f} s")
