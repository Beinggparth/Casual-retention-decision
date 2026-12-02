"""Run the full pipeline end to end with fixed seeds.   Usage: python run_all.py"""
import subprocess
import sys

STEPS = ["generate_data", "dag", "eda_overlap", "ate", "hte", "evaluate", "make_report"]
for s in STEPS:
    print(f"\n########  python -m src.{s}")
    r = subprocess.run([sys.executable, "-m", f"src.{s}"])
    if r.returncode:
        sys.exit(r.returncode)
print("\nPipeline finished. See reports/final_report.md and outputs/.")
