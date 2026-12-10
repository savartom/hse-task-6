"""Run the assignment checks and record their output and exit codes."""

import argparse
import os
import subprocess
import sys
from pathlib import Path
from shutil import which


ROOT = Path(__file__).resolve().parents[1]
PYTHON = sys.executable
TOOL_PATH = os.pathsep.join(
    (str(Path(PYTHON).parent), os.environ.get("PATH", os.defpath))
)
PYREFLY = which("pyrefly", path=TOOL_PATH) or "pyrefly"
CHECKS = (
    (
        "Black",
        [
            PYTHON,
            "-m",
            "black",
            "--check",
            "--diff",
            "src",
            "tests",
            "scripts",
            "vulture_whitelist.py",
        ],
    ),
    ("Flake8", [PYTHON, "-m", "flake8", "src", "--extend-ignore=CCR001"]),
    (
        "Flake8 cognitive complexity",
        [
            PYTHON,
            "-m",
            "flake8",
            "src",
            "--select=CCR001",
            "--max-cognitive-complexity=7",
        ],
    ),
    ("Pyrefly", [PYREFLY, "check", "--config", "pyrefly.toml"]),
    ("Vulture (src)", [PYTHON, "-m", "vulture", "src", "vulture_whitelist.py"]),
    ("Bandit (src)", [PYTHON, "-m", "bandit", "-r", "src"]),
    ("Pytest", [PYTHON, "-m", "pytest", "-q"]),
)
TEST_AUDIT = (
    ("Vulture (tests)", [PYTHON, "-m", "vulture", "tests"]),
    ("Bandit (tests)", [PYTHON, "-m", "bandit", "-r", "tests"]),
)


def main() -> int:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("report", type=Path)
    parser.add_argument("--tests-audit", action="store_true")
    args = parser.parse_args()
    checks = TEST_AUDIT if args.tests_audit else CHECKS
    blocks = []
    status_rows = []
    exit_codes = []
    environment = {**os.environ, "PATH": TOOL_PATH, "PYTHONUTF8": "1", "NO_COLOR": "1"}
    for name, command in checks:
        display_command = subprocess.list2cmdline(
            ["python" if command[0] == PYTHON else "pyrefly", *command[1:]]
        )
        print(f"\n$ {display_command}", flush=True)
        try:
            result = subprocess.run(
                command,
                cwd=ROOT,
                env=environment,
                stdout=subprocess.PIPE,
                stderr=subprocess.STDOUT,
                encoding="utf-8",
                errors="replace",
                check=False,
            )
            output, code = result.stdout.rstrip(), result.returncode
        except OSError as error:
            output, code = str(error), 127
        print(output, flush=True)
        print(f"Exit code: {code}", flush=True)
        status_rows.append(f"| {name} | `{code}` |")
        exit_codes.append(code)
        blocks.append(
            f"## {name}\n\nCommand `{display_command}`\n\n~~~~text\n{output}\n~~~~"
        )

    title = "Test source audit" if args.tests_audit else "Static analysis and tests"
    summary = "\n".join(["| Check | Exit code |", "| --- | ---: |", *status_rows])
    args.report.parent.mkdir(parents=True, exist_ok=True)
    with args.report.open("w", encoding="utf-8", newline="\n") as report:
        report.write("\n\n".join([f"# {title}", summary, *blocks]) + "\n")
    return next((code for code in exit_codes if code != 0), 0)


if __name__ == "__main__":
    raise SystemExit(main())
