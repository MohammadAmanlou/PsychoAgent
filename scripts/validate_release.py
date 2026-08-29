"""Run the public artifact's complete offline validation suite."""
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parents[1]
commands = [
    [sys.executable, "code/psychoagent_bica_experiment.py", "--validate-only"],
    [sys.executable, "code/test_experiment.py"],
    [sys.executable, "analysis/run_all_analysis.py"],
    [sys.executable, "analysis/validate_reported_results.py"],
    [sys.executable, "scripts/secret_scan.py"],
]
for command in commands:
    print("+", " ".join(command))
    subprocess.run(command, cwd=ROOT, check=True)
print("Release validation passed.")
