"""Run portable copies of the Agent Python harnesses sequentially.

Usage:
    python tests/agent_suites/run_suites.py --mode fast
    python tests/agent_suites/run_suites.py --mode full
"""

import argparse
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]

FAST = [
    "test_scriptsA4/Run-A4-Filter-Tests-Body.py",
    "test_scriptsA4/Run-CodeFence-SpaceProtection-Tests.py",
    "test_scriptsA4/Run-A4-Marginbox-List-Resume.py",
    "test_scriptsA4/Run-FirstPage-Controls-Tests.py",
    "test_scriptsA4/Run-StrFix-Isolation.py",
    "test_scriptsWBpdf/Run-WB-Width-Filter-Tests.py",
    "test_scriptsWBhtml/Run-WBHTML-Node1-Filter-Tests.py",
    "test_scriptsWBhtml/Run-WBHTML-Gaps-Filter-Tests.py",
    "resolvetexfolder/Run-Resolver-Tests.py",
]

RUNNERS_TO_SKIP = {"Run-All-WB-Tests.py", "Run-All-WBHTML-Tests.py"}


def suite_list(mode):
    if mode == "fast":
        return FAST
    return [
        f"{d.name}/{p.name}"
        for d in sorted(HERE.iterdir())
        if d.is_dir()
        for p in sorted(d.glob("Run-*.py"))
        if p.name not in RUNNERS_TO_SKIP
    ]


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["fast", "full"], default="fast")
    args = parser.parse_args()

    suites = suite_list(args.mode)
    failed = []
    for rel in suites:
        script = HERE / rel
        print(f"=== {rel} ===", flush=True)
        result = subprocess.run([sys.executable, str(script)], cwd=ROOT,
                                stdout=subprocess.PIPE, stderr=subprocess.STDOUT,
                                text=True, encoding="utf-8", errors="replace")
        output = result.stdout or ""
        bad_lines = [line for line in output.splitlines()
                     if "FAIL" in line and ("## " in line or line.startswith("FAIL "))]
        if result.returncode != 0 or bad_lines:
            failed.append((rel, result.returncode, bad_lines[:5]))
            print("\n".join(bad_lines[:10]) or output[-800:], flush=True)
            if result.returncode != 0 and not bad_lines:
                print(f"exit={result.returncode}", flush=True)
        else:
            print(f"OK ({len([l for l in output.splitlines() if l.startswith('PASS ')])} PASS)", flush=True)

    print(f"SUITES {len(suites)} / FAILED {len(failed)}", flush=True)
    for rel, code, lines in failed:
        print(f"  FAIL {rel} exit={code} {lines}", flush=True)
    return 1 if failed else 0


if __name__ == "__main__":
    sys.exit(main())
