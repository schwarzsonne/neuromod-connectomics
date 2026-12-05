"""Run steps 1-9 in order.  Usage:  python analysis/run_all.py"""
import subprocess
import sys
from pathlib import Path

here = Path(__file__).parent
for script in sorted(here.glob("0*.py")):
    print(f"\n=== {script.name} ===")
    subprocess.run([sys.executable, str(script)], check=True, cwd=here)
