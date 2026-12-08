"""Run the lab's existing checkers in handoff order; does not grade annotations."""

from __future__ import annotations

import argparse
from pathlib import Path
import subprocess
import sys


ROOT = Path(__file__).resolve().parents[1]


def run_pipeline(root: Path, phase: str) -> int:
    stages = ["before"] if phase == "before" else ["before", "after"]
    required = ["config/lab.yaml", "work/images.jsonl", "qc/pack_manifest.jsonl"]
    required += [f"exports/{stage}/{kind}.xml" for stage in stages for kind in ("oms", "pose")]
    missing = [name for name in required if not (root / name).is_file() or not (root / name).stat().st_size]
    if missing:
        print("Missing or empty inputs; no commands run:\n" + "\n".join(missing), file=sys.stderr)
        return 3

    commands = []
    for stage in stages:
        commands.append([
            "normalize", "--input", f"exports/{stage}", "--manifest", "work/images.jsonl",
            "--out", f"work/{stage}",
        ])
        check = ["check", "--input", f"work/{stage}", "--out", f"reports/{stage}",
                 "--config", "config/lab.yaml"]
        if stage == "after":
            check.append("--fail-on-confirmed-errors")
        commands.append(check)
    if phase != "before":
        commands.append(["compare", "--before", "reports/before", "--after", "reports/after",
                         "--out", "reports/compare"])
    if phase == "final":
        commands.extend([["strip-metadata"], ["verify-submission"]])

    for args in commands:
        print("oms_lab " + " ".join(args), flush=True)
        result = subprocess.run([sys.executable, "-m", "oms_lab", *args], cwd=root, check=False)
        if result.returncode:
            print(f"Stopped at {args[0]} (exit {result.returncode}).", file=sys.stderr)
            return result.returncode
    print("Checks completed. Review image coverage, REVIEW findings and QC evidence manually.")
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--phase", choices=("before", "after", "final"), required=True,
                        help="final also removes CVAT metadata from all four XMLs and verifies submission")
    return run_pipeline(ROOT, parser.parse_args().phase)


if __name__ == "__main__":
    raise SystemExit(main())
