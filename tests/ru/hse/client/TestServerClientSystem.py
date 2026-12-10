import os
import socket
import time
from pathlib import Path
from shutil import which
from subprocess import PIPE, Popen, TimeoutExpired
from uuid import uuid4

import pytest

from ru.hse.client.Client import Client


def _wait_for_server(process, host: str, port: int, timeout: float = 12.0) -> None:
    deadline = time.monotonic() + timeout
    while time.monotonic() < deadline:
        if process.poll() is not None:
            raise RuntimeError(f"Java server exited with code {process.returncode}")
        try:
            with socket.create_connection((host, port), timeout=0.3):
                return
        except OSError:
            time.sleep(0.1)
    raise RuntimeError(f"Server did not start on {host}:{port} within {timeout}s")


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
                    _wait_for_server(process, "127.0.0.1", 7000)
                except RuntimeError as error:
                    log.seek(0)
                    pytest.fail(f"{error}\n{log.read()}")
                yield
            finally:
                _stop_server(process)

    def setup_method(self):
        self.client = Client(os.getenv("SERVER_URL", "http://127.0.0.1:7000"), None)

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
