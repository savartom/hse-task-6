# Static analysis and tests

| Check | Exit code |
| --- | ---: |
| Black | `0` |
| Flake8 | `0` |
| Flake8 cognitive complexity | `0` |
| Pyrefly | `0` |
| Vulture (src) | `0` |
| Bandit (src) | `0` |
| Pytest | `0` |

## Black

Command `python -m black --check --diff src tests scripts vulture_whitelist.py`

~~~~text
All done! ✨ 🍰 ✨
18 files would be left unchanged.
~~~~

## Flake8

Command `python -m flake8 src --extend-ignore=CCR001`

~~~~text

~~~~

## Flake8 cognitive complexity

Command `python -m flake8 src --select=CCR001 --max-cognitive-complexity=7`

~~~~text

~~~~

## Pyrefly

Command `pyrefly check --config pyrefly.toml`

~~~~text
 INFO Checking project configured at `<workspace>\pyrefly.toml`
 INFO 0 errors
~~~~

## Vulture (src)

Command `python -m vulture src vulture_whitelist.py`

~~~~text

~~~~

## Bandit (src)

Command `python -m bandit -r src`

~~~~text
[main]	INFO	profile include tests: None
[main]	INFO	profile exclude tests: None
[main]	INFO	cli include tests: None
[main]	INFO	cli exclude tests: None
[main]	INFO	running on Python 3.12.14
Run started:2026-12-10 18:30:21.745787+00:00

Test results:
	No issues identified.

Code scanned:
	Total lines of code: 520
	Total lines skipped (#nosec): 0
	Total potential issues skipped due to specifically being disabled (e.g., #nosec BXXX): 0

Run metrics:
	Total issues (by severity):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
	Total issues (by confidence):
		Undefined: 0
		Low: 0
		Medium: 0
		High: 0
Files skipped (0):
~~~~

## Pytest

Command `python -m pytest -q`

~~~~text
........................................................................ [100%]
72 passed in 6.70s
~~~~
