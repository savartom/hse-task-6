from ru.hse.IAccountDataSource import IAccountDataSource
from ru.hse.OperationResponse import OperationResponse as Response


class Account:
    def __init__(self, login: str):
        self.storage: IAccountDataSource | None = None
        self.login = login
        self.active_session: int | None = None

    def get_login(self) -> str:
        return self.login

    def get_active_session(self) -> int | None:
        return self.active_session

    def withdraw(self, amount: float) -> Response:
        if self.storage is None:
            return Response.CONNECTION_ERROR_RESPONSE
        if self.active_session is None:
            return Response.NOT_LOGGED_RESPONSE

        response = self.storage.withdraw(self.login, self.active_session, amount)
        return self._amount_response(
            response, accepts_no_money=True, accepts_incorrect_session=True
        )

    def deposit(self, amount: float) -> Response:
        if self.storage is None:
            return Response.CONNECTION_ERROR_RESPONSE
        if self.active_session is None:
            return Response.NOT_LOGGED_RESPONSE

        response = self.storage.deposit(self.login, self.active_session, amount)
        return self._amount_response(response)

    def get_balance(self) -> Response:
        if self.storage is None:
            return Response.CONNECTION_ERROR_RESPONSE
        if self.active_session is None:
            return Response.NOT_LOGGED_RESPONSE

        response = self.storage.get_balance(self.login, self.active_session)
        return self._amount_response(response, accepts_incorrect_session=True)

    @staticmethod
    def _amount_response(
        response: Response,
        *,
        accepts_no_money: bool = False,
        accepts_incorrect_session: bool = False,
    ) -> Response:
        passthrough = {
            Response.CONNECTION_ERROR: Response.CONNECTION_ERROR_RESPONSE,
            Response.NOT_LOGGED: Response.NOT_LOGGED_RESPONSE,
            Response.UNDEFINED_ERROR: response,
        }
        if accepts_incorrect_session:
            passthrough[Response.INCORRECT_SESSION] = (
                Response.INCORRECT_SESSION_RESPONSE
            )
        if response.code in passthrough:
            return passthrough[response.code]

        amount_codes = {Response.SUCCEED}
        if accepts_no_money:
            amount_codes.add(Response.NO_MONEY)
        if response.code in amount_codes and isinstance(response.body, float):
            return Response(response.code, response.body)
        return Response(Response.INCORRECT_RESPONSE, response)

    def init_data_storage(self, accounts_data: IAccountDataSource) -> None:
        self.storage = accounts_data
