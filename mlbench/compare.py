"""Summarize real final metrics; do not turn missing results into zero regret."""
import csv
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parent
METRICS = ["normalized_regret_stochastic_mab", "normalized_regret_contextual", "normalized_regret_nonstationary"]


def main():
    print("run_id,mode,seed,stochastic,contextual,nonstationary,elapsed_seconds")
    for folder in sorted((ROOT / "results").glob("*")):
        meta_file = folder / "metadata.json"
        csv_file = folder / "leaderboard.csv"
        if not meta_file.is_file() or not csv_file.is_file():
            continue
        meta = json.loads(meta_file.read_text())
        with csv_file.open(newline="", encoding="utf-8") as f:
            rows = [r for r in csv.DictReader(f) if r.get("is_final", "").lower() == "true" and r.get("seed") != "mean"]
        if not rows:
            print(f"# {folder.name}: no final result")
        for row in rows:
            values = [row.get(key) or "MISSING" for key in METRICS]
            print(",".join([folder.name, meta["mode"], row.get("seed", ""), *values, str(meta.get("elapsed_seconds", ""))]))


if __name__ == "__main__":
    main()
