"""Fetch official MLS-Bench and install its native agent dependencies."""
import argparse
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent
UPSTREAM = ROOT / "upstream"
URL = "https://github.com/Imbernoulli/MLS-Bench.git"


def run(*args, cwd=ROOT):
    subprocess.run(args, cwd=cwd, check=True)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--revision", help="Organizer-approved full upstream commit SHA")
    parser.add_argument("--build", action="store_true", help="Fetch and build the benchmark too")
    args = parser.parse_args()
    if not UPSTREAM.exists():
        run("git", "clone", URL, str(UPSTREAM))
    if not (UPSTREAM / ".git").exists():
        parser.error("upstream/ is not a Git checkout.")
    if args.revision:
        run("git", "checkout", "--detach", args.revision, cwd=UPSTREAM)
    run(sys.executable, "-m", "pip", "install", "-e", ".[agent]", cwd=UPSTREAM)
    revision = subprocess.check_output(["git", "rev-parse", "HEAD"], cwd=UPSTREAM, text=True).strip()
    (ROOT / "upstream-commit.txt").write_text(revision + "\n")
    print("MLS-Bench revision:", revision)
    if args.build:
        run(sys.executable, "-m", "mlsbench", "fetch", "--name", "SMPyBandits", cwd=UPSTREAM)
        run(sys.executable, "-m", "mlsbench", "build", "SMPyBandits", "--config", "configs/react.yaml", cwd=UPSTREAM)


if __name__ == "__main__":
    main()
