# Static analysis and tests

| Check | Exit code |
| --- | ---: |
| Black | `0` |
| Flake8 | `0` |
| Flake8 cognitive complexity | `0` |
| Pyrefly | `0` |
| Vulture (src) | `0` |
| Bandit (src) | `0` |
| Pytest | `1` |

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
 INFO Checking project configured at `/home/runner/work/hse-task-6/hse-task-6/pyrefly.toml`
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
[main]	INFO	running on Python 3.12.16
Run started:2026-12-10 18:26:16.593841+00:00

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
F....................................................................... [100%]
=================================== FAILURES ===================================
_____________ TestServerClientSystem.test_client_register_success ______________

self = <TestServerClientSystem.TestServerClientSystem object at 0x746ae4c4a570>

    def test_client_register_success(self):
        login = f"register_{uuid4().hex}"

>       account = self.client.register(login, "somePassword")

tests/ru/hse/client/TestServerClientSystem.py:80:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _
src/ru/hse/client/Client.py:36: in register
    self._report_errors(
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

self = <ru.hse.client.Client.Client object at 0x746ae47a3140>, start = 0
codes = {5, 9, 10, 11}

    def _report_errors(self, start: int, codes: set[int]) -> None:
        for error in self.account_manager.get_exceptions()[start:]:
            if error.response.code in codes:
>               raise error
E               ru.hse.OperationException.OperationException: UNDEFINED ERROR[404 Client Error: Not Found for url: http://127.0.0.1:7000/register]

src/ru/hse/client/Client.py:29: OperationException
=========================== short test summary info ============================
FAILED tests/ru/hse/client/TestServerClientSystem.py::TestServerClientSystem::test_client_register_success - ru.hse.OperationException.OperationException: UNDEFINED ERROR[404 Client Error: Not Found for url: http://127.0.0.1:7000/register]
1 failed, 71 passed in 6.81s
~~~~
