#!/usr/bin/env python3
import subprocess, sys, os
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def run(cmd):
    print(f"▶ {cmd}")
    res = subprocess.run(cmd, shell=True)
    if res.returncode != 0:
        sys.exit(res.returncode)

if __name__ == "__main__":
    run(f"{sys.executable} {ROOT/'src'/'generate_data.py'}")
    run(f"{sys.executable} {ROOT/'src'/'data_prep.py'}")
    run(f"{sys.executable} {ROOT/'src'/'forecast.py'}")
    run(f"{sys.executable} {ROOT/'src'/'optimize_allocation.py'}")
    print('✅ Pipeline complete. See "outputs" folder.')
