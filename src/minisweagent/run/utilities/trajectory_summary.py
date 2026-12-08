"""Print metrics from a saved mini-SWE-agent trajectory."""

import json
from collections import Counter
from pathlib import Path

import typer


def summarize(trajectory: dict) -> dict:
    messages = trajectory["messages"]
    roles = Counter(message.get("role", "unknown") for message in messages)
    actions = sum(len(message.get("extra", {}).get("actions") or []) for message in messages)
    info = trajectory.get("info", {})
    stats = info.get("model_stats", {})
    return {
        "messages": sum(roles.values()),
        "roles": dict(roles),
        "actions": actions,
        "api_calls": stats.get("api_calls"),
        "cost": stats.get("instance_cost"),
        "exit_status": info.get("exit_status") or None,
    }


def main(trajectory: Path) -> None:
    data = json.loads(trajectory.read_text(encoding="utf-8-sig"))
    typer.echo(json.dumps(summarize(data), indent=2, sort_keys=True))


def app() -> None:
    typer.run(main)
