#!/usr/bin/env python3
"""Validate pinned direct Python requirements against the parsed project metadata."""
import json
import re
import sys
import tomllib
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
RUNTIME_NAMES = {"fastmcp", "httpx", "jsonschema", "mcp", "pydantic", "requests", "starlette"}
TEST_NAMES = {"pytest", "httpx", "pip-audit", "pyjwt[crypto]", "ruff"}
PIN = re.compile(r"^([A-Za-z0-9][A-Za-z0-9._-]*(?:\[[A-Za-z0-9._-]+\])?)==([0-9]+(?:\.[0-9]+){1,3})$")


def parse_pins(lines, expected):
    pins = {}
    for line in lines:
        match = PIN.fullmatch(line.strip())
        if not match:
            raise ValueError(f"not an exact stable direct pin: {line!r}")
        name, version = match.groups()
        name = name.lower().replace("_", "-")
        if name in pins:
            raise ValueError(f"duplicate dependency: {name}")
        pins[name] = version
    if set(pins) != expected:
        raise ValueError(f"unexpected dependency names: {sorted(pins)}")
    return pins


def verify(root):
    hosted = root / "hosted-mcp"
    project = tomllib.loads((hosted / "pyproject.toml").read_text(encoding="utf-8"))
    runtime = parse_pins((hosted / "requirements.txt").read_text(encoding="utf-8").splitlines(), RUNTIME_NAMES)
    declared = parse_pins(project["project"]["dependencies"], RUNTIME_NAMES)
    if runtime != declared:
        raise ValueError("runtime requirements and project dependency pins differ")
    tests = (hosted / "requirements-test.txt").read_text(encoding="utf-8").splitlines()
    if tests.count("-r requirements.txt") != 1:
        raise ValueError("test requirements must include the runtime file exactly once")
    test_pins = parse_pins([line for line in tests if line != "-r requirements.txt"], TEST_NAMES)
    if test_pins["httpx"] != runtime["httpx"]:
        raise ValueError("test and runtime httpx pins differ")
    if project["project"]["requires-python"] != ">=3.13,<3.14" or project["tool"]["ruff"]["target-version"] != "py313":
        raise ValueError("Python version or Ruff target differs from the reviewed baseline")
    return {"runtime": runtime, "test": test_pins}


if __name__ == "__main__":
    try:
        print(json.dumps(verify(Path(sys.argv[1]) if len(sys.argv) > 1 else ROOT), sort_keys=True))
    except (OSError, ValueError, KeyError, TypeError, tomllib.TOMLDecodeError) as exc:
        print(f"Python dependency contract failed: {exc}", file=sys.stderr)
        raise SystemExit(1)
