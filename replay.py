"""Run one archived POPE verifier or solver in an independent directory."""
from pathlib import Path
import argparse
import shutil
import subprocess
import sys
import tempfile

ROOT = Path(__file__).resolve().parent / "paperExamples"
FOLDERS = {"M1": "M1/POPE", "M3": "M3/POPE",
           "M4-N10": "M4/POPE_N10", "M4-N5": "M4/POPE_N5"}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("case", choices=["M1", "M2", "M3", "M4-N10", "M4-N5"])
    parser.add_argument("iteration", type=int)
    parser.add_argument("--solve", action="store_true", help="run the solver and its own checks")
    parser.add_argument("--output", type=Path, help="keep a working copy in this new directory")
    args = parser.parse_args()
    i = args.iteration
    if not 1 <= i <= (6 if args.case == "M2" else 3):
        parser.error("Choose an iteration listed for this model in EXPERIMENTS.md.")
    if sys.flags.optimize:
        parser.error("Keep Python assertions enabled for verification.")
    if args.case == "M2":
        path = "M2/POPE_01_03" if i <= 3 else "M2/POPE_04_06"
    else:
        path = FOLDERS[args.case]
    source = ROOT / path
    name = f"iteration_{i:02d}"
    if args.output and (args.output.exists() or args.output.resolve().is_relative_to(ROOT)):
        parser.error("Choose a new directory outside paperExamples.")
    with tempfile.TemporaryDirectory(prefix="pope-") as tmp:
        target = args.output.resolve() if args.output else Path(tmp) / "case"
        # Keep parent-level shared code and inputs, plus the selected iteration.
        def exclude(directory, entries):
            return [x for x in entries if x == "__pycache__" or
                    (x.startswith("iteration_") and x != name)]
        shutil.copytree(source, target, ignore=exclude)
        work = target / name

        def run(*cmd):
            print("Running", *cmd, flush=True)
            subprocess.run([sys.executable, "-B", "-X", "utf8", *cmd], cwd=work, check=True)

        if args.solve:
            run("solve_final.py")
        elif (work / "verify.py").is_file():
            run("verify.py")
        else:
            run("../verify.py", str(work))
            if args.case == "M2" and i in (5, 6):
                run("../verify_boxes.py", str(work))
        print("Finished", args.case, name)
        if args.case == "M2" and i < 6:
            print("The saved bounds for this iteration do not certify global optimality.")
        if args.output:
            print("Working copy:", target)


if __name__ == "__main__":
    main()
