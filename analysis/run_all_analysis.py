"""Run all paper-level analyses from archived data."""
from __future__ import annotations
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SCRIPTS = [
    ROOT / "analysis" / "retrieval_analysis_scenario_level.py",
    ROOT / "analysis" / "human_eval_analysis.py",
    ROOT / "analysis" / "human_eval_zscore_analysis.py",
    ROOT / "analysis" / "validate_reported_results.py",
]

def main() -> None:
    for script in SCRIPTS:
        print(f"\n=== {script.name} ===")
        subprocess.run([sys.executable, str(script)], cwd=ROOT, check=True)

if __name__ == "__main__":
    main()
