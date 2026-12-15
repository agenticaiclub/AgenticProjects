"""Run the original MLS-Bench agent or the team's strategy on one fixed task."""
import argparse
import csv
import json
import os
import re
import shutil
import subprocess
import time
from datetime import datetime, timezone
from pathlib import Path

from agent_hook import make_agent_class

ROOT = Path(__file__).resolve().parent
UPSTREAM = ROOT / "upstream"
TASK = "optimization-online-bandit"
MODEL = "openai/club-qwen3:8b"
URL = "http://127.0.0.1:11434/v1"
MAX_STEPS = 20
MAX_TESTS = 3


def config_for_run():
    import yaml
    with (UPSTREAM / "configs/react.yaml").open(encoding="utf-8") as f:
        config = yaml.safe_load(f)
    config.pop("slurm", None)
    config.update({
        "model": MODEL,
        "max_steps": MAX_STEPS,
        "max_tests": MAX_TESTS,
        "container_runtime": "docker",
        "use_cuda": False,
        "thinking": {"enabled": False},
        "hide_hidden": True,
        "allow_web_search": False,
        "providers": {"openai": {"api_key": "ollama", "base_url": URL}},
    })
    return config


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--mode", choices=["control", "strategy"], required=True)
    parser.add_argument("--team", default="pilot")
    args = parser.parse_args()
    if not re.fullmatch(r"[a-zA-Z0-9_-]{1,32}", args.team):
        parser.error("Team must contain 1–32 letters, digits, underscores or hyphens.")
    if not (UPSTREAM / "configs/react.yaml").is_file():
        parser.error("Run python setup.py first (see README.md).")

    import mlsbench
    from mlsbench.agent.interactive import InteractiveAgent
    if Path(mlsbench.PROJECT_ROOT).resolve() != UPSTREAM.resolve():
        parser.error("Wrong MLS-Bench installation; activate this repository's virtual environment.")

    run_id = f"{args.team}-{args.mode}-" + datetime.now(timezone.utc).strftime("%Y%m%dT%H%M%S%fZ")
    output = ROOT / "results" / run_id
    output.mkdir(parents=True)
    config = config_for_run()
    config["save_path"] = str(output / "artifacts")
    os.environ["MLSBENCH_LOG_LABEL"] = run_id
    # Upstream resolves some paths relative to its repository.
    os.chdir(UPSTREAM)
    commit = subprocess.check_output(["git", "rev-parse", "HEAD"], text=True).strip()
    run_model = f"{run_id}:{MODEL}"
    metadata = {"run_id": run_id, "mode": args.mode, "task": TASK,
                "model": MODEL, "leaderboard_model": run_model,
                "upstream_commit": commit, "max_steps": MAX_STEPS,
                "max_tests": MAX_TESTS, "hide_hidden": True}
    (output / "metadata.json").write_text(json.dumps(metadata, indent=2))
    shutil.copy2(ROOT / "strategy.py", output / "strategy_snapshot.py")
    Agent = make_agent_class(InteractiveAgent, args.mode == "strategy", run_id)
    start = time.monotonic()
    try:
        agent = Agent(task_name=TASK, global_config=config,
                      workspace_root=output / "workspace")
        result = agent.run()
        metadata["result"] = result
    except Exception as exc:
        metadata["error"] = repr(exc)
        raise
    finally:
        metadata["elapsed_seconds"] = round(time.monotonic() - start, 2)
        (output / "metadata.json").write_text(json.dumps(metadata, indent=2, default=str))
        board = UPSTREAM / "tasks" / TASK / "leaderboard.csv"
        if board.is_file():
            with board.open(newline="", encoding="utf-8") as f:
                reader = csv.DictReader(f)
                fields = reader.fieldnames
                rows = [row for row in reader if row.get("model") == run_model]
            if fields:
                with (output / "leaderboard.csv").open("w", newline="", encoding="utf-8") as f:
                    writer = csv.DictWriter(f, fieldnames=fields)
                    writer.writeheader()
                    writer.writerows(rows)
        print(f"Run evidence: {output}")


if __name__ == "__main__":
    main()
