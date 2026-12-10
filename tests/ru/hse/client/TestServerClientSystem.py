import os
import time
from pathlib import Path
from shutil import which
from subprocess import PIPE, Popen, TimeoutExpired
from uuid import uuid4

import pytest
import requests

from ru.hse.client.Client import Client


LOCAL_SERVER_URL = "http://127.0.0.1:7000"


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
    raise RuntimeError(f"Server did not become ready at {server_url} within {timeout}s")


def _stop_server(process) -> None:
    if process.poll() is not None:
        return
    try:
        process.communicate("stop\n", timeout=5)
    except TimeoutExpired:
        process.terminate()
        try:
            process.communicate(timeout=3)
        except TimeoutExpired:
            process.kill()
            process.communicate()


class TestServerClientSystem:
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
                    pytest.fail(f"{error}\n{log.read()}")
                yield
            finally:
                _stop_server(process)

    def setup_method(self):
        self.client = Client(os.getenv("SERVER_URL", LOCAL_SERVER_URL), None)

    def test_client_register_success(self):
        login = f"register_{uuid4().hex}"

        account = self.client.register(login, "somePassword")

        assert account is not None
        assert account.active_session is not None
        self.client.logout(account)

    def test_client_login_success(self):
        login = f"relogin_{uuid4().hex}"
        account = self.client.register(login, "somePassword")
        self.client.logout(account)

        account = self.client.login(login, "somePassword")

        assert account is not None
        assert account.active_session is not None
        self.client.logout(account)

    def test_balance_deposit_and_withdraw_over_http(self):
        account = self.client.register(f"loginBalance_{uuid4().hex}", "somePassword")
        assert account is not None

        try:
            assert self.client.get_balance(account) == 0.0
            assert self.client.deposit(account, 20.25) == 20.25
            assert self.client.withdraw(account, 7.50) == 12.75
            assert self.client.get_balance(account) == 12.75
        finally:
            self.client.logout(account)
