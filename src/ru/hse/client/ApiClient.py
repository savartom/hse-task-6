import requests

from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.IAuthorizationSource import IAuthorizationSource
from ru.hse.OperationResponse import OperationResponse as Response


class ApiClient(IAccountDataSource, IAuthorizationSource):
    REQUEST_TIMEOUT = (3.0, 10.0)

    def __init__(self, url: str):
        self.connection_uri = url.rstrip("/")

    def _post(self, path: str, payload: dict[str, str | int | float]) -> Response:
        try:
            response = requests.post(
                f"{self.connection_uri}{path}",
                json=payload,
                timeout=self.REQUEST_TIMEOUT,
            )
            response.raise_for_status()
        except (requests.ConnectionError, requests.Timeout) as error:
            return Response(Response.CONNECTION_ERROR, str(error))
        except (requests.RequestException, ValueError) as error:
            return Response(Response.UNDEFINED_ERROR, str(error))
        return Response.from_string(response.text)

    def withdraw(self, login: str, session: int, balance: float) -> Response:
        return self._post(
            "/account/withdraw", {"login": login, "session": session, "amount": balance}
        )

    def deposit(self, login: str, session: int, balance: float) -> Response:
        return self._post(
            "/account/deposit", {"login": login, "session": session, "amount": balance}
        )

    def get_balance(self, login: str, session: int) -> Response:
        return self._post("/account/balance", {"login": login, "session": session})

    def register(self, login: str, password: str) -> Response:
        return self._post("/register", {"login": login, "password": password})

    def login(self, login: str, password: str) -> Response:
        return self._post("/login", {"login": login, "password": password})

    def logout(self, login: str, active_session: int) -> Response:
        return self._post(
            "/account/logout", {"login": login, "session": active_session}
        )

    def ping(self, host: str, retry_count: int) -> bool:
        """Check the account server's HTTP health endpoint."""
        url = host if "://" in host else f"http://{host}"
        for _ in range(max(1, retry_count)):
            try:
                response = requests.get(url, timeout=self.REQUEST_TIMEOUT)
                response.raise_for_status()
                return True
            except requests.RequestException:
                continue
        return False
