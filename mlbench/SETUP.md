# Setup: VS Code, Python, Docker and Ollama

Use an organizer-prepared environment for the event. First-time setup requires internet access, administrator permissions on some machines, and disk space for a model, dependencies and Docker images. The benchmark is CPU-based; local model inference benefits from a GPU or Apple Silicon. As a planning estimate, 16 GB RAM is a minimum to try the 8B quantized model, while 32 GB or more is preferable with a 32K context and Docker running. Actual memory and speed depend on hardware. Use identical lab machines where possible.

## 1. Install the tools

| Tool | Official download | Notes |
|---|---|---|
| VS Code | https://code.visualstudio.com/download | Install Microsoft Python extension if desired. No AI extension required. |
| Python | https://www.python.org/downloads/ | Use Python 3.11 for this pilot (upstream requires 3.10+). |
| Git | https://git-scm.com/downloads | Needed to retrieve the benchmark and publish the starter. |
| Docker | https://docs.docker.com/get-docker/ | Desktop for Mac/Windows; Docker Engine or Desktop on Linux. |
| Ollama | https://ollama.com/download | Choose the local installer for your operating system. |

### Docker

- **macOS:** Download Docker Desktop for your chip (Apple Silicon or Intel). Open the installer and move Docker to Applications. Launch Docker Desktop and wait until the engine is running. See https://docs.docker.com/desktop/setup/install/mac-install/.
- **Windows:** Install Docker Desktop with the WSL 2 backend; enable WSL and virtualization if prompted. For this benchmark, use a WSL 2 Linux terminal and Docker Desktop WSL integration because upstream execution scripts use Unix-style tooling. See https://docs.docker.com/desktop/setup/install/windows-install/.
- **Linux:** Follow the official Docker Engine instructions for your distribution; start the service and configure access according to Docker's guidance. See https://docs.docker.com/engine/install/. Docker access is powerful; use a dedicated test machine/account.

Verify in the terminal that will run the hackathon:

```bash
docker --version
docker info
docker run --rm hello-world
```

Docker Desktop has free-use categories, including education; confirm institutional licensing if this is being used by an industry partner. Linux Docker Engine is an alternative. On Apple Silicon, an upstream amd64 image might require emulation or a local rebuild. Do not assume the upstream image is available for ARM; pilot it first.

### Ollama

- **macOS:** Install the app from https://ollama.com/download/mac and launch it.
- **Windows:** Install the app from https://ollama.com/download/windows and launch it. If running the benchmark in WSL, ensure the local Ollama endpoint is reachable from WSL (mirrored networking or an organizer-managed Ollama service inside WSL); do not expose it publicly. The starter assumes `127.0.0.1:11434` in the runner's environment.
- **Linux:** Follow https://ollama.com/download/linux; inspect the installer and follow its directions to install/start the service. If not already running, start it in a separate terminal with `ollama serve`.

Verify:

```bash
ollama --version
ollama list
```

Download the local model, then create the standardized alias using the provided Modelfile (run from the starter folder):

```bash
ollama pull qwen3:8b
ollama create club-qwen3:8b -f Modelfile
ollama run club-qwen3:8b
```

Type a short question to verify generation, then enter `/bye`. The model download is about 5.2 GB, with additional memory needed for context and inference. No paid model API key is needed. The alias uses a 32,768-token context, temperature 0.2 and a generation seed. If this is too slow or large, organizers may choose a smaller context/model before the event, but must change it consistently for all teams and re-run controls. Generation is not guaranteed deterministic.

Ollama supports local OpenAI-compatible tool calls: https://docs.ollama.com/api/openai-compatibility. Qwen3 supports tools: https://ollama.com/library/qwen3:8b. This does not guarantee a successful full MLS-Bench task.

## 2. Create a Python environment in VS Code

Extract this starter and open its folder (`File > Open Folder`). Open `Terminal > New Terminal`.

macOS/Linux/WSL:

```bash
python3 -m venv .venv
source .venv/bin/activate
python -m pip install --upgrade pip
```

Windows users should preferably use the WSL VS Code workspace and the commands above. For host Python-only unit tests, PowerShell activation is `.venv\Scripts\Activate.ps1` after `py -3.11 -m venv .venv`.

## 3. Download MLS-Bench and build the task

```bash
python setup.py --build
```

This clones the official repository into `upstream/`, installs its Python agent dependencies, fetches SMPyBandits and prepares its Docker runtime. It writes the actual commit to `upstream-commit.txt`. During the event use the organizer's exact SHA with `--revision` rather than an unpinned clone. A build might take time depending on downloads; do this in advance.

Equivalent upstream CLI commands from `upstream/`:

```bash
python -m pip install -e ".[agent]"
mlsbench fetch --name SMPyBandits
mlsbench build SMPyBandits --config configs/react.yaml
```

Upstream may pull a prebuilt image automatically. On a compatible machine, use `mlsbench build SMPyBandits --config configs/react.yaml --local-build` if the prebuilt image fails. Refer to the upstream README for version-specific options. Do not edit the benchmark scripts to get a better score.

## 4. Check the setup

From the starter root:

```bash
python -m unittest discover -s tests -v
python preflight.py
```

The preflight makes a real local tool-call request and checks the result. It does not prove that a long research prompt fits the model or that evaluation works.

Run the official baseline before any agent trial:

```bash
cd upstream
mlsbench baseline optimization-online-bandit --name ucb1 --config configs/react.yaml
mlsbench score task optimization-online-bandit
cd ..
```

If the baseline fails, do not proceed to the agent. Check Docker, the package fetch, the upstream build output, and architecture compatibility.

## 5. Run an agent

```bash
python hackathon_agent.py --mode control --team pilot
python hackathon_agent.py --mode strategy --team pilot
python compare.py
```

The agent uses Ollama at `http://127.0.0.1:11434/v1`; the runner sends a dummy local key `ollama` and does not configure a paid provider. It uses the native Docker evaluator. A fresh workspace and run label are generated each time. The agent's original task prompt and tool schemas are retained.

## Troubleshooting

| Symptom | What to check |
|---|---|
| Docker daemon unavailable | Start Docker Desktop/Engine and run `docker info`. |
| `connection refused` on port 11434 | Start Ollama; verify the runner and service use the same loopback/network environment. |
| Model not found | Run `ollama list` and recreate `club-qwen3:8b` from the provided Modelfile. |
| Model cannot call tools or returns bad JSON | Update Ollama, run preflight again, and test a stronger tool-capable local model before the event. |
| Context overflow / very slow inference | Check `ollama ps`, host RAM, context and prompt length; adjust the event-wide settings only after pilot testing. |
| Wrong Python package imported | Activate `.venv` and run `python setup.py` again. |
| Docker image architecture mismatch | Pilot on x86-64 Linux or rebuild for compatible architecture; check upstream documentation. |
| Empty final metrics | Inspect agent logs and errors. A failed run is not a successful zero-regret result. |

## Security and cost

Run untrusted agent-generated Python only in the intended benchmark isolation on a dedicated machine, with no secrets or valuable host files in the workspace. Docker is not a perfect security boundary; review mounts, network permissions and generated code. Keep Ollama local. Disable web search; downloads during preparation and local electricity/hardware costs still apply.
