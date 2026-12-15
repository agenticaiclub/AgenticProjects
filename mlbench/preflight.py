"""Test actual local inference/tool calling before using a benchmark run."""
import json
import subprocess
from pathlib import Path

from hackathon_agent import MODEL, URL, UPSTREAM


def main():
    subprocess.run(["docker", "info", "--format", "{{.ServerVersion}}"], check=True)
    if not (UPSTREAM / "configs/react.yaml").is_file():
        raise SystemExit("Run python setup.py first.")
    from openai import OpenAI
    client = OpenAI(base_url=URL, api_key="ollama", timeout=180, max_retries=0)
    model = MODEL.split("/", 1)[1]
    tools = [{"type": "function", "function": {"name": "record_number",
              "description": "Record a number", "parameters": {"type": "object",
              "properties": {"number": {"type": "integer"}}, "required": ["number"]}}}]
    messages = [{"role": "user", "content": "Call record_number with the integer 7."}]
    response = client.chat.completions.create(model=model, messages=messages,
                                              tools=tools, tool_choice="required")
    message = response.choices[0].message
    if not message.tool_calls:
        raise SystemExit("FAIL: local model did not make a tool call.")
    call = message.tool_calls[0]
    if call.function.name != "record_number" or json.loads(call.function.arguments).get("number") != 7:
        raise SystemExit("FAIL: incorrect tool call.")
    print("PASS: local model produced a valid function call. Run the real baseline and agent next.")


if __name__ == "__main__":
    main()
