# Organizer and mentor guide

## Required pilot before the event

This checklist is intentionally not marked complete. The starter wrapper has been unit-tested with a fake agent; the real environment has not been exercised here.

- [ ] Install the tools, record OS/hardware and versions, pin the upstream commit and use that SHA for every team.
- [ ] Build the CPU SMPyBandits benchmark and run UCB1 successfully. Verify both visible and final evaluation outputs and how hidden metrics are exposed in this revision.
- [ ] Verify Docker isolation and review mounts/network access. Do not put private data or credentials on competition machines.
- [ ] Pull the local model, build the alias, record its digest/context and run `preflight.py`.
- [ ] Run `python hackathon_agent.py --mode control --team pilot` and the strategy mode. Confirm tool actions, valid edits, tests, submission, final metrics, saved source and log evidence.
- [ ] Check that `compare.py` finds the unique run's final leaderboard rows; investigate any missing values or failed results. Validate the protected evaluator independently.
- [ ] Measure total time, not just evaluator time, including local inference, retries, final evaluation and concurrent team workloads. Target a completed agent run in the one-hour experimentation window; do not promise this until timed.
- [ ] If needed, change model/context/step or test budget uniformly before the event and re-run the controls. If local inference is unreliable, prepare an identical organizer-hosted local model with suitable capacity or postpone the live competition portion. Do not silently substitute a toy evaluator and call it MLS-Bench.
- [ ] Prepare one isolated environment per team, or an organizer-controlled submission queue. The wrapper uses unique run IDs but upstream still uses shared resources; do not treat it as a multi-tenant security boundary.
- [ ] Freeze starter code, model version, settings, evaluator and seeds. Students only edit `strategy.py`; validate this at submission. A Python file restriction is a contest rule, not enforced sandboxing of the student code. Use reviewed submissions and an organizer-controlled rerun.
- [ ] Generate matched control results (prefer multiple runs if practical). Retain actual raw scores and timing; avoid claims of statistical significance from one run.

## Eight-hour schedule

| Time | Activity |
|---|---|
| 9:00–9:30 | Introduction and challenge |
| 9:30–10:00 | Setup walkthrough, teams and mentor introductions |
| 10:00–12:00 | Strategy implementation with mentors |
| 12:00–12:30 | Lunch |
| 12:30–1:30 | Strategy implementation (3 hours total) |
| 1:30–2:30 | Agent execution and evaluation |
| 2:30–3:30 | Results analysis and mentor feedback |
| 3:30–4:30 | Demonstrations |
| 4:30–4:45 | Judging |
| 4:45–5:00 | Awards and close |

Proposed EAI Solutions Hub mentors support hypothesis formation, algorithm understanding, implementation debugging, experimental interpretation and presentations; judges evaluate outcomes without privately providing hidden-task details or writing team submissions. Mentors and partnership are proposed, not confirmed by this starter.

## Judging (proposed)

- 40%: improvement in the predeclared normalized regret metric(s) relative to the matched control; lower is better. Use the final official evaluation results only, and require valid metrics. Predeclare whether using all three settings or a primary one; for the official task scope, all three is preferable. Use official scoring where verified or a clearly labeled local aggregate, not an invented official metric.
- 25%: quality of research strategy and evidence that the agent used it.
- 20%: methodology, reproducibility and analysis of limitations.
- 15%: efficiency and demonstration.

Do not directly rank the event runs against the public MLS-Bench model leaderboard, which uses other budgets/harnesses. Create an event-specific leaderboard using matched controls. Do not reveal hidden scores during strategy development.

## What this project is / is not

The starter extends the official agent's per-decision guidance hook. It does not change the native action loop or implement a new memory system. It is a narrow, accessible experiment in agentic strategy design. The model may ignore instructions, produce broken code or fail to outperform controls; those are legitimate outcomes and should be measured. A more advanced agent harness could be a later research project after the pilot.
