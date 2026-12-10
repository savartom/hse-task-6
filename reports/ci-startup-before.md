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
Run started:2026-12-10 18:29:00.360421+00:00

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
EEE..................................................................... [100%]
==================================== ERRORS ====================================
____ ERROR at setup of TestServerClientSystem.test_client_register_success _____

self = <TestServerClientSystem.TestServerClientSystem object at 0x7731c0fd3f80>
tmp_path_factory = TempPathFactory(_given_basetemp=None, _trace=<pluggy._tracing.TagTracerSub object at 0x7731c1a35820>, _basetemp=PosixPath('/tmp/pytest-of-runner/pytest-0'), _retention_count=3, _retention_policy='all')

    @pytest.fixture(scope="module", autouse=True)
    def server_for_tests(self, tmp_path_factory):
        if os.getenv("SERVER_URL"):
            yield
            return

        java = which("java")
        if java is None:
            pytest.fail("The system tests require Java 17 on PATH")

        project_root = Path(__file__).resolve().parents[4]
        jar = project_root / "server" / "HomeTask04Java.jar"
        server_dir = tmp_path_factory.mktemp("java-server")
        log_path = server_dir / "server.log"
        with log_path.open("w+", encoding="utf-8", errors="replace") as log, Popen(
            [java, "-jar", str(jar)],
            cwd=server_dir,
            stdin=PIPE,
            stdout=log,
            stderr=log,
            text=True,
        ) as process:
            try:
                try:
>                   _wait_for_server(process, LOCAL_SERVER_URL)

tests/ru/hse/client/TestServerClientSystem.py:76:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

process = <Popen: returncode: 143 args: ['/opt/hostedtoolcache/Java_Temurin-Hotspot_jd...>
server_url = 'http://127.0.0.1:7000', timeout = 12.0

    def _wait_for_server(process, server_url: str, timeout: float = 12.0) -> None:
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            if process.poll() is not None:
                raise RuntimeError(f"Java server exited with code {process.returncode}")
            try:
                # Balance is the last route the Java application registers.
                response = requests.post(
                    f"{server_url}/account/balance",
                    json={"login": "ci_readiness_probe", "session": 0},
                    timeout=0.3,
                )
            except requests.RequestException:
                response = None
            if response is not None and response.status_code == 200:
                return
            time.sleep(0.1)
>       raise RuntimeError(f"Server did not become ready at {server_url} within {timeout}s")
E       RuntimeError: Server did not become ready at http://127.0.0.1:7000 within 12.0s

tests/ru/hse/client/TestServerClientSystem.py:34: RuntimeError

During handling of the above exception, another exception occurred:

self = <TestServerClientSystem.TestServerClientSystem object at 0x7731c0fd3f80>
tmp_path_factory = TempPathFactory(_given_basetemp=None, _trace=<pluggy._tracing.TagTracerSub object at 0x7731c1a35820>, _basetemp=PosixPath('/tmp/pytest-of-runner/pytest-0'), _retention_count=3, _retention_policy='all')

    @pytest.fixture(scope="module", autouse=True)
    def server_for_tests(self, tmp_path_factory):
        if os.getenv("SERVER_URL"):
            yield
            return

        java = which("java")
        if java is None:
            pytest.fail("The system tests require Java 17 on PATH")

        project_root = Path(__file__).resolve().parents[4]
        jar = project_root / "server" / "HomeTask04Java.jar"
        server_dir = tmp_path_factory.mktemp("java-server")
        log_path = server_dir / "server.log"
        with log_path.open("w+", encoding="utf-8", errors="replace") as log, Popen(
            [java, "-jar", str(jar)],
            cwd=server_dir,
            stdin=PIPE,
            stdout=log,
            stderr=log,
            text=True,
        ) as process:
            try:
                try:
                    _wait_for_server(process, LOCAL_SERVER_URL)
                except RuntimeError as error:
                    log.seek(0)
>                   pytest.fail(f"{error}\n{log.read()}")
E                   Failed: Server did not become ready at http://127.0.0.1:7000 within 12.0s
E                   SLF4J(W): Class path contains multiple SLF4J providers.
E                   SLF4J(W): Found provider [ch.qos.logback.classic.spi.LogbackServiceProvider@3d71d552]
E                   SLF4J(W): Found provider [org.slf4j.simple.SimpleServiceProvider@1cf4f579]
E                   SLF4J(W): See https://www.slf4j.org/codes.html#multiple_bindings for an explanation.
E                   SLF4J(I): Actual provider is of type [ch.qos.logback.classic.spi.LogbackServiceProvider@3d71d552]
E                   18:29:11.825 [main] INFO  com.zaxxer.hikari.HikariDataSource - HikariPool-1 - Starting...

tests/ru/hse/client/TestServerClientSystem.py:79: Failed
______ ERROR at setup of TestServerClientSystem.test_client_login_success ______

self = <TestServerClientSystem.TestServerClientSystem object at 0x7731c0fd3f80>
tmp_path_factory = TempPathFactory(_given_basetemp=None, _trace=<pluggy._tracing.TagTracerSub object at 0x7731c1a35820>, _basetemp=PosixPath('/tmp/pytest-of-runner/pytest-0'), _retention_count=3, _retention_policy='all')

    @pytest.fixture(scope="module", autouse=True)
    def server_for_tests(self, tmp_path_factory):
        if os.getenv("SERVER_URL"):
            yield
            return

        java = which("java")
        if java is None:
            pytest.fail("The system tests require Java 17 on PATH")

        project_root = Path(__file__).resolve().parents[4]
        jar = project_root / "server" / "HomeTask04Java.jar"
        server_dir = tmp_path_factory.mktemp("java-server")
        log_path = server_dir / "server.log"
        with log_path.open("w+", encoding="utf-8", errors="replace") as log, Popen(
            [java, "-jar", str(jar)],
            cwd=server_dir,
            stdin=PIPE,
            stdout=log,
            stderr=log,
            text=True,
        ) as process:
            try:
                try:
>                   _wait_for_server(process, LOCAL_SERVER_URL)

tests/ru/hse/client/TestServerClientSystem.py:76:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

process = <Popen: returncode: 143 args: ['/opt/hostedtoolcache/Java_Temurin-Hotspot_jd...>
server_url = 'http://127.0.0.1:7000', timeout = 12.0

    def _wait_for_server(process, server_url: str, timeout: float = 12.0) -> None:
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            if process.poll() is not None:
                raise RuntimeError(f"Java server exited with code {process.returncode}")
            try:
                # Balance is the last route the Java application registers.
                response = requests.post(
                    f"{server_url}/account/balance",
                    json={"login": "ci_readiness_probe", "session": 0},
                    timeout=0.3,
                )
            except requests.RequestException:
                response = None
            if response is not None and response.status_code == 200:
                return
            time.sleep(0.1)
>       raise RuntimeError(f"Server did not become ready at {server_url} within {timeout}s")
E       RuntimeError: Server did not become ready at http://127.0.0.1:7000 within 12.0s

tests/ru/hse/client/TestServerClientSystem.py:34: RuntimeError

During handling of the above exception, another exception occurred:

self = <TestServerClientSystem.TestServerClientSystem object at 0x7731c0fd3f80>
tmp_path_factory = TempPathFactory(_given_basetemp=None, _trace=<pluggy._tracing.TagTracerSub object at 0x7731c1a35820>, _basetemp=PosixPath('/tmp/pytest-of-runner/pytest-0'), _retention_count=3, _retention_policy='all')

    @pytest.fixture(scope="module", autouse=True)
    def server_for_tests(self, tmp_path_factory):
        if os.getenv("SERVER_URL"):
            yield
            return

        java = which("java")
        if java is None:
            pytest.fail("The system tests require Java 17 on PATH")

        project_root = Path(__file__).resolve().parents[4]
        jar = project_root / "server" / "HomeTask04Java.jar"
        server_dir = tmp_path_factory.mktemp("java-server")
        log_path = server_dir / "server.log"
        with log_path.open("w+", encoding="utf-8", errors="replace") as log, Popen(
            [java, "-jar", str(jar)],
            cwd=server_dir,
            stdin=PIPE,
            stdout=log,
            stderr=log,
            text=True,
        ) as process:
            try:
                try:
                    _wait_for_server(process, LOCAL_SERVER_URL)
                except RuntimeError as error:
                    log.seek(0)
>                   pytest.fail(f"{error}\n{log.read()}")
E                   Failed: Server did not become ready at http://127.0.0.1:7000 within 12.0s
E                   SLF4J(W): Class path contains multiple SLF4J providers.
E                   SLF4J(W): Found provider [ch.qos.logback.classic.spi.LogbackServiceProvider@3d71d552]
E                   SLF4J(W): Found provider [org.slf4j.simple.SimpleServiceProvider@1cf4f579]
E                   SLF4J(W): See https://www.slf4j.org/codes.html#multiple_bindings for an explanation.
E                   SLF4J(I): Actual provider is of type [ch.qos.logback.classic.spi.LogbackServiceProvider@3d71d552]
E                   18:29:11.825 [main] INFO  com.zaxxer.hikari.HikariDataSource - HikariPool-1 - Starting...

tests/ru/hse/client/TestServerClientSystem.py:79: Failed
_ ERROR at setup of TestServerClientSystem.test_balance_deposit_and_withdraw_over_http _

self = <TestServerClientSystem.TestServerClientSystem object at 0x7731c0fd3f80>
tmp_path_factory = TempPathFactory(_given_basetemp=None, _trace=<pluggy._tracing.TagTracerSub object at 0x7731c1a35820>, _basetemp=PosixPath('/tmp/pytest-of-runner/pytest-0'), _retention_count=3, _retention_policy='all')

    @pytest.fixture(scope="module", autouse=True)
    def server_for_tests(self, tmp_path_factory):
        if os.getenv("SERVER_URL"):
            yield
            return

        java = which("java")
        if java is None:
            pytest.fail("The system tests require Java 17 on PATH")

        project_root = Path(__file__).resolve().parents[4]
        jar = project_root / "server" / "HomeTask04Java.jar"
        server_dir = tmp_path_factory.mktemp("java-server")
        log_path = server_dir / "server.log"
        with log_path.open("w+", encoding="utf-8", errors="replace") as log, Popen(
            [java, "-jar", str(jar)],
            cwd=server_dir,
            stdin=PIPE,
            stdout=log,
            stderr=log,
            text=True,
        ) as process:
            try:
                try:
>                   _wait_for_server(process, LOCAL_SERVER_URL)

tests/ru/hse/client/TestServerClientSystem.py:76:
_ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _ _

process = <Popen: returncode: 143 args: ['/opt/hostedtoolcache/Java_Temurin-Hotspot_jd...>
server_url = 'http://127.0.0.1:7000', timeout = 12.0

    def _wait_for_server(process, server_url: str, timeout: float = 12.0) -> None:
        deadline = time.monotonic() + timeout
        while time.monotonic() < deadline:
            if process.poll() is not None:
                raise RuntimeError(f"Java server exited with code {process.returncode}")
            try:
                # Balance is the last route the Java application registers.
                response = requests.post(
                    f"{server_url}/account/balance",
                    json={"login": "ci_readiness_probe", "session": 0},
                    timeout=0.3,
                )
            except requests.RequestException:
                response = None
            if response is not None and response.status_code == 200:
                return
            time.sleep(0.1)
>       raise RuntimeError(f"Server did not become ready at {server_url} within {timeout}s")
E       RuntimeError: Server did not become ready at http://127.0.0.1:7000 within 12.0s

tests/ru/hse/client/TestServerClientSystem.py:34: RuntimeError

During handling of the above exception, another exception occurred:

self = <TestServerClientSystem.TestServerClientSystem object at 0x7731c0fd3f80>
tmp_path_factory = TempPathFactory(_given_basetemp=None, _trace=<pluggy._tracing.TagTracerSub object at 0x7731c1a35820>, _basetemp=PosixPath('/tmp/pytest-of-runner/pytest-0'), _retention_count=3, _retention_policy='all')

    @pytest.fixture(scope="module", autouse=True)
    def server_for_tests(self, tmp_path_factory):
        if os.getenv("SERVER_URL"):
            yield
            return

        java = which("java")
        if java is None:
            pytest.fail("The system tests require Java 17 on PATH")

        project_root = Path(__file__).resolve().parents[4]
        jar = project_root / "server" / "HomeTask04Java.jar"
        server_dir = tmp_path_factory.mktemp("java-server")
        log_path = server_dir / "server.log"
        with log_path.open("w+", encoding="utf-8", errors="replace") as log, Popen(
            [java, "-jar", str(jar)],
            cwd=server_dir,
            stdin=PIPE,
            stdout=log,
            stderr=log,
            text=True,
        ) as process:
            try:
                try:
                    _wait_for_server(process, LOCAL_SERVER_URL)
                except RuntimeError as error:
                    log.seek(0)
>                   pytest.fail(f"{error}\n{log.read()}")
E                   Failed: Server did not become ready at http://127.0.0.1:7000 within 12.0s
E                   SLF4J(W): Class path contains multiple SLF4J providers.
E                   SLF4J(W): Found provider [ch.qos.logback.classic.spi.LogbackServiceProvider@3d71d552]
E                   SLF4J(W): Found provider [org.slf4j.simple.SimpleServiceProvider@1cf4f579]
E                   SLF4J(W): See https://www.slf4j.org/codes.html#multiple_bindings for an explanation.
E                   SLF4J(I): Actual provider is of type [ch.qos.logback.classic.spi.LogbackServiceProvider@3d71d552]
E                   18:29:11.825 [main] INFO  com.zaxxer.hikari.HikariDataSource - HikariPool-1 - Starting...

tests/ru/hse/client/TestServerClientSystem.py:79: Failed
=========================== short test summary info ============================
ERROR tests/ru/hse/client/TestServerClientSystem.py::TestServerClientSystem::test_client_register_success - Failed: Server did not become ready at http://127.0.0.1:7000 within 12.0s
SLF4J(W): Class path contains multiple SLF4J providers.
SLF4J(W): Found provider [ch.qos.logback.classic.spi.LogbackServiceProvider@3d71d552]
SLF4J(W): Found provider [org.slf4j.simple.SimpleServiceProvider@1cf4f579]
SLF4J(W): See https://www.slf4j.org/codes.html#multiple_bindings for an explanation.
SLF4J(I): Actual provider is of type [ch.qos.logback.classic.spi.LogbackServiceProvider@3d71d552]
18:29:11.825 [main] INFO  com.zaxxer.hikari.HikariDataSource - HikariPool-1 - Starting...
ERROR tests/ru/hse/client/TestServerClientSystem.py::TestServerClientSystem::test_client_login_success - Failed: Server did not become ready at http://127.0.0.1:7000 within 12.0s
SLF4J(W): Class path contains multiple SLF4J providers.
SLF4J(W): Found provider [ch.qos.logback.classic.spi.LogbackServiceProvider@3d71d552]
SLF4J(W): Found provider [org.slf4j.simple.SimpleServiceProvider@1cf4f579]
SLF4J(W): See https://www.slf4j.org/codes.html#multiple_bindings for an explanation.
SLF4J(I): Actual provider is of type [ch.qos.logback.classic.spi.LogbackServiceProvider@3d71d552]
18:29:11.825 [main] INFO  com.zaxxer.hikari.HikariDataSource - HikariPool-1 - Starting...
ERROR tests/ru/hse/client/TestServerClientSystem.py::TestServerClientSystem::test_balance_deposit_and_withdraw_over_http - Failed: Server did not become ready at http://127.0.0.1:7000 within 12.0s
SLF4J(W): Class path contains multiple SLF4J providers.
SLF4J(W): Found provider [ch.qos.logback.classic.spi.LogbackServiceProvider@3d71d552]
SLF4J(W): Found provider [org.slf4j.simple.SimpleServiceProvider@1cf4f579]
SLF4J(W): See https://www.slf4j.org/codes.html#multiple_bindings for an explanation.
SLF4J(I): Actual provider is of type [ch.qos.logback.classic.spi.LogbackServiceProvider@3d71d552]
18:29:11.825 [main] INFO  com.zaxxer.hikari.HikariDataSource - HikariPool-1 - Starting...
69 passed, 3 errors in 17.85s
~~~~
