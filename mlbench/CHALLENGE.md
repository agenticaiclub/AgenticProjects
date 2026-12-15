# Student challenge: adaptive agentic research

**Your problem:** MLS-Bench's existing online bandit task asks an agent to improve a decision-making policy in several environments. Regret measures how much reward is lost relative to the best available action; lower is better.

**Your research question:** Does a step-aware research strategy help the same LLM discover a lower-regret bandit algorithm under the same action and experiment limits?

## Existing code and task

- Official task: https://mls-bench.com/tasks/optimization-online-bandit
- Task description: `upstream/tasks/optimization-online-bandit/task_description.md`
- Task configuration: `upstream/tasks/optimization-online-bandit/config.json`
- Baseline edit operations: `upstream/tasks/optimization-online-bandit/edits/`
- Algorithm file in the native workspace: `SMPyBandits/custom_bandit.py`, class `BanditPolicy` (only the upstream designated editable region).
- Agent code: `upstream/src/mlsbench/agent/interactive.py` and `base.py`.

The bandit task tests stochastic, contextual and non-stationary environments. Its published reference algorithms are UCB1, Thompson Sampling and KL-UCB. The non-stationary setting is marked hidden in the upstream task configuration; do not inspect hidden scenarios or use them as development feedback.

## Your three-hour implementation

Only modify `strategy.py`. You can use Python conditionals, helper functions and decision rules to vary guidance according to step counts and tests already used. You cannot add model calls, modify tool results, alter scoring, change model settings or manually edit the final bandit implementation. The actual agent modifies the allowed algorithm file through its native tools. This is an experiment in guidance, not a competition to train an LLM or write a bandit policy by hand.

Example strategies:
- Hypothesis prioritization: require a rationale before selecting one promising change.
- Feedback-based iteration: change the research instructions after the first test to focus on what the observed evidence supports.
- Budget-aware planning: reserve enough actions for a final valid experiment and submission.

Pick **one** coherent strategy and explain how it differs from the default agent. The provided sample is deliberately not a validated optimal method. It is enough to run a controlled experiment, not enough to guarantee better scores.

Run the tests:

```bash
python -m unittest discover -s tests -v
```

Run your strategy (replace `team01` with your team name):

```bash
python hackathon_agent.py --mode strategy --team team01
python compare.py
```

The native agent has at most 20 actions and three test attempts, with the official task seed(s) retained. Actual final evaluation may be affected by upstream submission behavior. The latest test can be selected automatically depending on the upstream version, so budget use matters. Do not change these limits.

## Submission

Provide `strategy.py`, its hypothesis, the run's `metadata.json`, `leaderboard.csv`, the agent-generated final code or submission artifact identified by the organizers, and a three-minute presentation. Include a brief description of which tool calls and feedback drove a change, plus limitations. Share only approved logs, never credentials or personal data.

A valid negative result is acceptable. Report missing scores as missing and failed trials as failed. A single run supports a demonstration, not a general scientific conclusion. The official leaderboard uses different research conditions; compare against the event's matched control, not frontier models with larger budgets.
