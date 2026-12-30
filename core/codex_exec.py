"""One isolated Codex CLI call, returned as a shared run record.

AI authors: Codex (OpenAI), Claude (Anthropic). The record always keeps the raw
final response, including when it fails JSON parsing or schema validation.
"""
import json
import subprocess
import tempfile
import time
from pathlib import Path

from jsonschema import Draft202012Validator, ValidationError

RECORD_SCHEMA = json.loads((Path(__file__).parent / "run-record.schema.json").read_text())


def run_codex(prompt, *, model, effort, schema=None, images=(), timeout=180):
    """Send only the prompt and images; the session runs in an empty read-only directory.

    With a schema, `response` is the validated JSON value. Without one it stays None
    and `raw_text` is the result. Failures are returned in the record, never raised.
    """
    record = {"model": model, "effort": effort, "prompt": prompt, "latency_seconds": None,
              "usage": None, "status": "failed", "raw_text": None, "response": None, "error": None}
    with tempfile.TemporaryDirectory(prefix="narration-codex-") as directory:
        folder = Path(directory)
        output = folder / "final.txt"
        command = ["codex", "-a", "never", "exec", "--ignore-user-config", "--ephemeral",
                   "--skip-git-repo-check", "--no-read-memories", "--no-subagents",
                   "--web-search", "disabled", "--sandbox", "read-only", "--cd", directory,
                   "--model", model, "--effort", effort,
                   "--output-last-message", str(output), "--json"]
        if schema is not None:
            schema_path = folder / "schema.json"
            schema_path.write_text(json.dumps({k: v for k, v in schema.items() if k != "$schema"}))
            command.extend(["--output-schema", str(schema_path)])
        for image in images:
            command.extend(["--image", str(Path(image).resolve())])
        command.append("-")
        started = time.perf_counter()
        try:
            process = subprocess.run(command, input=prompt, text=True, capture_output=True, timeout=timeout)
            record["latency_seconds"] = round(time.perf_counter() - started, 3)
            for line in process.stdout.splitlines():
                try:
                    event = json.loads(line)
                except ValueError:
                    continue
                if isinstance(event, dict) and event.get("type") == "turn.completed":
                    record["usage"] = event.get("usage")
            if output.exists():
                record["raw_text"] = output.read_text()
            if process.returncode or record["raw_text"] is None:
                raise RuntimeError(f"Codex exit {process.returncode}: {process.stderr[-800:]}")
            if not record["raw_text"].strip():
                raise RuntimeError("Empty final response")
            if schema is not None:
                value = json.loads(record["raw_text"])
                Draft202012Validator(schema).validate(value)
                record["response"] = value
            record["status"] = "completed"
        except (OSError, ValueError, RuntimeError, ValidationError, subprocess.TimeoutExpired) as error:
            if record["latency_seconds"] is None:
                record["latency_seconds"] = round(time.perf_counter() - started, 3)
            record["error"] = str(error)
    Draft202012Validator(RECORD_SCHEMA).validate(record)
    return record
