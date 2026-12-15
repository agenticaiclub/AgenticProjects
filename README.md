# Agentic AI Club | MLS-Bench Hackathon Starter

**Challenge:** From Hypothesis to Discovery — Adaptive Bandit Exploration  
**Proposed mentoring and judging partner:** EAI Solutions Hub  
**Event:** 8 hours, including 3 hours of implementation

## Research question

How does step-dependent research guidance influence an AI agent's ability to discover lower-regret bandit algorithms when the underlying model, benchmark, tools and experimental limits are held constant?

Students build the **research strategy** in `strategy.py`. The supplied native MLS-Bench agent uses that strategy to decide what to edit, test, undo or submit. Students do not implement the benchmark or manually write the final bandit algorithm.

## Quick start

1. Install the prerequisites using [SETUP.md](SETUP.md), including Docker, Ollama, Python, Git and VS Code.
2. Open this folder in VS Code and activate its Python virtual environment.
3. Run `python setup.py --build` to obtain the official source, dependencies and benchmark environment. During the event use the organizer-approved revision: `python setup.py --revision COMMIT_SHA --build` (replace `COMMIT_SHA`).
4. Run `python preflight.py` to check Docker and local model tool calling.
5. Run the official UCB1 baseline (see SETUP.md) and verify it finishes. Organizers do this before the event.
6. Run a native control agent and a strategy agent:

```bash
python hackathon_agent.py --mode control --team pilot
python hackathon_agent.py --mode strategy --team pilot
python compare.py
```

For the event, organizers may supply the control result so teams only have to run their strategy. Both runs use the same local model and fixed limits.

## What to edit

Open `strategy.py` and change `research_strategy(step, tests, max_steps, max_tests)`.

The function returns instructions based on the current research phase. It is invoked before each LLM decision. The native agent already sees its conversation and visible benchmark feedback; your function supplies decision guidance without making extra LLM calls.

```python
if tests == 0:
    return "Choose a hypothesis and test a single algorithmic change."
if tests == 1:
    return "Compare the observed results with the hypothesis before revising."
return "Use the remaining budget to choose a valid tested solution."
```

See [CHALLENGE.md](CHALLENGE.md) for the task, rules, suggested experiments and submission requirements.

## How the code connects

```text
strategy.py (your adaptive guidance)
    -> agent_hook.py (adds guidance before each model decision)
    -> MLS-Bench InteractiveAgent (existing agent)
    -> Ollama / Qwen3 (local reasoning model)
    -> native edit / test / undo / submit tools
    -> official bandit evaluator (Docker)
    -> results/ (run-specific evidence)
```

| File | Purpose |
|---|---|
| `strategy.py` | Editable student implementation |
| `agent_hook.py` | Protected integration with native agent's `get_action()` |
| `hackathon_agent.py` | Run control or strategy under standardized settings |
| `setup.py` | Fetch official repository and build benchmark |
| `preflight.py` | Check local tool calling and Docker |
| `Modelfile` | Configure local Qwen3 model and context |
| `compare.py` | Display real final metrics from recorded runs |
| `tests/` | Tests of local strategy and wrapper behavior |
| `SETUP.md` | Installation instructions |
| `CHALLENGE.md` | Participant instructions |
| `ORGANIZER.md` | Pilot, fairness, mentors and judging |

The official upstream code is fetched into `upstream/`, not redistributed in this ZIP. It is required to run the real benchmark. Downloads and generated results are excluded from Git. See [upstream repository](https://github.com/Imbernoulli/MLS-Bench), [task description](https://github.com/Imbernoulli/MLS-Bench/blob/main/tasks/optimization-online-bandit/task_description.md), and [paper](https://arxiv.org/abs/2605.08678).

## Publish this starter to GitHub

Extract the ZIP, open this folder, and create an empty repository in GitHub (do not initialize it with a README). From the VS Code terminal:

```bash
git init
git add .
git commit -m "Add MLS-Bench hackathon starter"
git branch -M main
git remote add origin https://github.com/YOUR-USERNAME/YOUR-REPO.git
git push -u origin main
```

Replace the placeholder remote with your actual repository. Once the pilot succeeds, commit `upstream-commit.txt` so everyone can use the same upstream revision. Do not upload models, Docker images, credentials, full workspaces or logs. Follow upstream and dependency license terms; this starter is a separate integration and does not imply an official partnership with the benchmark authors.

## Verification status

The supplied Python modules compile and the local unit tests pass (`python -m unittest discover -s tests -v`). The integration hooks and configuration were checked against public upstream source. Docker/Ollama, upstream package installation, actual model inference and end-to-end MLS-Bench evaluation have **not** been run in the creation environment. This is a pilot-ready starter, not a verified turnkey event environment. The organizer must complete the checks in ORGANIZER.md before distributing to students.
