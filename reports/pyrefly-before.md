# Pyrefly до исправления кода

В копии исходного проекта исправлены отступ `call_register` и имя правила
`bad-param-name-override`. Параметры командной строки задают интерпретатор
локального окружения и позволяют сканировать скрытую папку с копией.

~~~~text
 INFO Checking project configured at `<workspace>\.analysis-env\syntax\pyrefly.toml`
ERROR Could not find name `random` [unknown-name]
  --> src\ru\hse\Account.py:15:13
   |
15 |         r = random.Random(hash(login))
   |             ^^^^^^
   |
ERROR Cannot set item in `list[None]` [unsupported-operation]
  --> src\ru\hse\Account.py:17:13
   |
17 |             self._private_key[i] = f"{r.getrandbits(64)} {r.random()}"
   |             ^^^^^^^^^^^^^^^^^^^^
   |
  No matching overload found for function `list.__setitem__` called with arguments: (int, str)
  Possible overloads:
  (key: SupportsIndex, value: None, /) -> None [closest match]
  (key: slice[Any, Any, Any], value: Iterable[None], /) -> None
ERROR Expected a callable, got `str` [not-callable]
   --> src\ru\hse\OperationResponse.py:103:20
    |
103 |             return sb()
    |                    ^^
    |
ERROR `OperationResponse` is not assignable to attribute `ACCOUNT_MANAGER_RESPONSE` with type `None` [bad-assignment]
   --> src\ru\hse\OperationResponse.py:130:46
    |
130 | OperationResponse.ACCOUNT_MANAGER_RESPONSE = OperationResponse(OperationResponse.ALREADY_LOGGED, None)
    |                                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |
ERROR `OperationResponse` is not assignable to attribute `NO_USER_INCORRECT_PASSWORD_RESPONSE` with type `None` [bad-assignment]
   --> src\ru\hse\OperationResponse.py:131:57
    |
131 | OperationResponse.NO_USER_INCORRECT_PASSWORD_RESPONSE = OperationResponse(OperationResponse.NO_USER_INCORRECT_PASSWORD, None)
    |                                                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |
ERROR `OperationResponse` is not assignable to attribute `UNDEFINED_ERROR_RESPONSE` with type `None` [bad-assignment]
   --> src\ru\hse\OperationResponse.py:132:46
    |
132 | OperationResponse.UNDEFINED_ERROR_RESPONSE = OperationResponse(OperationResponse.UNDEFINED_ERROR, None)
    |                                              ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |
ERROR `OperationResponse` is not assignable to attribute `NOT_LOGGED_RESPONSE` with type `None` [bad-assignment]
   --> src\ru\hse\OperationResponse.py:133:41
    |
133 | OperationResponse.NOT_LOGGED_RESPONSE = OperationResponse(OperationResponse.NOT_LOGGED, None)
    |                                         ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |
ERROR `OperationResponse` is not assignable to attribute `INCORRECT_SESSION_RESPONSE` with type `None` [bad-assignment]
   --> src\ru\hse\OperationResponse.py:134:48
    |
134 | OperationResponse.INCORRECT_SESSION_RESPONSE = OperationResponse(OperationResponse.INCORRECT_SESSION, None)
    |                                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |
ERROR `OperationResponse` is not assignable to attribute `SUCCEED_RESPONSE` with type `None` [bad-assignment]
   --> src\ru\hse\OperationResponse.py:135:38
    |
135 | OperationResponse.SUCCEED_RESPONSE = OperationResponse(OperationResponse.SUCCEED, None)
    |                                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |
ERROR `OperationResponse` is not assignable to attribute `NO_MONEY_RESPONSE` with type `None` [bad-assignment]
   --> src\ru\hse\OperationResponse.py:136:39
    |
136 | OperationResponse.NO_MONEY_RESPONSE = OperationResponse(OperationResponse.NO_MONEY, None)
    |                                       ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |
ERROR `OperationResponse` is not assignable to attribute `ENCODING_ERROR_RESPONSE` with type `None` [bad-assignment]
   --> src\ru\hse\OperationResponse.py:137:45
    |
137 | OperationResponse.ENCODING_ERROR_RESPONSE = OperationResponse(OperationResponse.ENCODING_ERROR, None)
    |                                             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |
ERROR `OperationResponse` is not assignable to attribute `ALREADY_INITIATED_RESPONSE` with type `None` [bad-assignment]
   --> src\ru\hse\OperationResponse.py:138:48
    |
138 | OperationResponse.ALREADY_INITIATED_RESPONSE = OperationResponse(OperationResponse.ALREADY_INITIATED, None)
    |                                                ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |
ERROR `OperationResponse` is not assignable to attribute `NULL_ARGUMENT_EXCEPTION` with type `None` [bad-assignment]
   --> src\ru\hse\OperationResponse.py:139:45
    |
139 | OperationResponse.NULL_ARGUMENT_EXCEPTION = OperationResponse(OperationResponse.NULL_ARGUMENT, None)
    |                                             ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |
ERROR `OperationResponse` is not assignable to attribute `CONNECTION_ERROR_RESPONSE` with type `None` [bad-assignment]
   --> src\ru\hse\OperationResponse.py:140:47
    |
140 | OperationResponse.CONNECTION_ERROR_RESPONSE = OperationResponse(OperationResponse.CONNECTION_ERROR, None)
    |                                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |
ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_register` [bad-argument-type]
  --> src\ru\hse\client\AccountManager.py:52:50
   |
52 |             response = self.call_register(login, hashed)
   |                                                  ^^^^^^
   |
ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
  --> src\ru\hse\client\AccountManager.py:65:106
   |
65 |                         self.register_exception(OperationException(OperationResponse.INCORRECT_RESPONSE, response))
   |                                                                                                          ^^^^^^^^
   |
ERROR Argument `str | None` is not assignable to parameter `password` with type `str` in function `AccountManager.call_login` [bad-argument-type]
  --> src\ru\hse\client\AccountManager.py:80:47
   |
80 |             response = self.call_login(login, hashed)
   |                                               ^^^^^^
   |
ERROR Expected 1 positional argument, got 2 in function `ru.hse.OperationException.OperationException.__init__` [bad-argument-count]
  --> src\ru\hse\client\AccountManager.py:94:106
   |
94 |                         self.register_exception(OperationException(OperationResponse.INCORRECT_RESPONSE, response))
   |                                                                                                          ^^^^^^^^
   |
ERROR `int` is not assignable to attribute `active_session` with type `None` [bad-assignment]
   --> src\ru\hse\client\AccountManager.py:104:42
    |
104 |                 account.active_session = answer
    |                                          ^^^^^^
    |
ERROR `int` is not assignable to attribute `active_session` with type `None` [bad-assignment]
   --> src\ru\hse\client\AccountManager.py:124:42
    |
124 |                 account.active_session = answer
    |                                          ^^^^^^
    |
ERROR Argument `None` is not assignable to parameter `active_session` with type `int` in function `ru.hse.IAuthorizationSource.IAuthorizationSource.logout` [bad-argument-type]
   --> src\ru\hse\client\AccountManager.py:142:70
    |
142 |         response = self.server_auth_data.logout(account.get_login(), account.get_active_session())
    |                                                                      ^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |
ERROR Missing argument `resp` in function `ru.hse.OperationException.OperationException.__init__` [missing-argument]
   --> src\ru\hse\client\AccountManager.py:174:63
    |
174 |                     self.register_exception(OperationException(code=OperationResponse.INCORRECT_RESPONSE, body=response))
    |                                                               ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
    |
ERROR Unexpected keyword argument `code` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
   --> src\ru\hse\client\AccountManager.py:174:64
    |
174 |                     self.register_exception(OperationException(code=OperationResponse.INCORRECT_RESPONSE, body=response))
    |                                                                ^^^^
    |
ERROR Unexpected keyword argument `body` in function `ru.hse.OperationException.OperationException.__init__` [unexpected-keyword]
   --> src\ru\hse\client\AccountManager.py:174:107
    |
174 |                     self.register_exception(OperationException(code=OperationResponse.INCORRECT_RESPONSE, body=response))
    |                                                                                                           ^^^^
    |
ERROR Could not find name `timeout` [unknown-name]
  --> src\ru\hse\client\ApiClient.py:31:16
   |
31 |             if timeout == -999:
   |                ^^^^^^^
   |
ERROR Argument `Literal['5']` is not assignable to parameter `seconds` with type `float` in function `time.sleep` [bad-argument-type]
  --> src\ru\hse\client\ApiClient.py:33:28
   |
33 |                 time.sleep("5")
   |                            ^^^
   |
ERROR Class member `ApiClient.deposit` overrides parent class `IAccountDataSource` in an inconsistent manner [bad-param-name-override]
  --> src\ru\hse\client\ApiClient.py:41:9
   |
41 |     def deposit(self, login, session, amount):
   |         ^^^^^^^
   |
  Got parameter name `amount`, expected `balance`
ERROR Cannot index into `Collection[OperationException]` [bad-index]
  --> src\ru\hse\client\Client.py:23:19
   |
23 |             exs = self.account_manager.get_exceptions()[size:]
   |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
   |
  Object of class `Collection` has no attribute `__getitem__`
ERROR Cannot index into `Collection[OperationException]` [bad-index]
  --> src\ru\hse\client\Client.py:40:19
   |
40 |             exs = self.account_manager.get_exceptions()[size:]
   |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
   |
  Object of class `Collection` has no attribute `__getitem__`
ERROR Cannot index into `Collection[OperationException]` [bad-index]
  --> src\ru\hse\client\Client.py:58:19
   |
58 |             exs = self.account_manager.get_exceptions()[size:]
   |                   ^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^^
   |
  Object of class `Collection` has no attribute `__getitem__`
 INFO 30 errors
~~~~
