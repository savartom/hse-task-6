from base64 import b64decode, b64encode
from struct import Struct


# ObjectOutputStream class descriptors for the primitive wrappers used on the wire.
# Numeric wrappers extend java.lang.Number. The primitive value follows the header.
_STREAM = bytes.fromhex("aced00057372")
_NUMBER = (
    bytes.fromhex("78720010")
    + b"java.lang.Number"
    + bytes.fromhex("86ac951d0b94e08b0200007870")
)
_BOOLEAN = Struct(">?")
_INTEGER = Struct(">i")
_LONG = Struct(">q")
_FLOAT = Struct(">f")
_DOUBLE = Struct(">d")
_HEADERS = {
    _BOOLEAN: _STREAM
    + bytes.fromhex("0011")
    + b"java.lang.Boolean"
    + bytes.fromhex("cd207280d59cfaee0200015a0005")
    + b"value"
    + bytes.fromhex("7870"),
    _INTEGER: _STREAM
    + bytes.fromhex("0011")
    + b"java.lang.Integer"
    + bytes.fromhex("12e2a0a4f7818738020001490005")
    + b"value"
    + _NUMBER,
    _LONG: _STREAM
    + bytes.fromhex("000e")
    + b"java.lang.Long"
    + bytes.fromhex("3b8be490cc8f23df0200014a0005")
    + b"value"
    + _NUMBER,
    _FLOAT: _STREAM
    + bytes.fromhex("000f")
    + b"java.lang.Float"
    + bytes.fromhex("daedc9a2db3cf0ec020001460005")
    + b"value"
    + _NUMBER,
    _DOUBLE: _STREAM
    + bytes.fromhex("0010")
    + b"java.lang.Double"
    + bytes.fromhex("80b3c24a296bfb04020001440005")
    + b"value"
    + _NUMBER,
}
_ENCODINGS: dict[type, Struct] = {bool: _BOOLEAN, int: _LONG, float: _DOUBLE}


class OperationResponse:
    SUCCEED = 0
    ALREADY_LOGGED = 1
    NOT_LOGGED = 2
    NO_USER_INCORRECT_PASSWORD = 3
    INCORRECT_RESPONSE = 4
    UNDEFINED_ERROR = 5
    INCORRECT_SESSION = 6
    NO_MONEY = 7
    ENCODING_ERROR = 8
    ALREADY_INITIATED = 9
    NULL_ARGUMENT = 10
    CONNECTION_ERROR = 11

    NOT_LOGGED_RESPONSE: "OperationResponse"
    INCORRECT_SESSION_RESPONSE: "OperationResponse"
    ALREADY_INITIATED_RESPONSE: "OperationResponse"
    NULL_ARGUMENT_EXCEPTION: "OperationResponse"
    CONNECTION_ERROR_RESPONSE: "OperationResponse"

    def __init__(self, code: int, body: object = None):
        self.code = code
        self.body = body

    def to_result_string(self) -> str:
        if self.body is None:
            return str(self.code)
        if isinstance(self.body, str):
            return f"{self.code}|1|{self.body}"
        if isinstance(self.body, OperationResponse):
            return f"{self.code}|3|{self.body.to_result_string()}"
        return f"{self.code}|2|{self._response_to_string(self.body)}"

    @classmethod
    def from_string(cls, string: str) -> "OperationResponse":
        code, separator, rest = string.partition("|")
        try:
            numeric_code = int(code)
            if numeric_code < 0:
                raise ValueError("Negative response code")
            body = cls._read_body(rest) if separator else None
        except (ValueError, RecursionError):
            return cls(cls.UNDEFINED_ERROR, string)
        return cls(numeric_code, body)

    @classmethod
    def _read_body(cls, encoded: str) -> object:
        mode, sep, body = encoded.partition("|")
        if not sep:
            raise ValueError("Missing response delimiter")
        if mode == "1":
            return body
        if mode == "2":
            return cls._response_from_string(body)
        if mode == "3":
            return cls.from_string(body)
        raise ValueError("Unsupported response mode")

    @classmethod
    def code_to_error_message(cls, code: int) -> str:
        messages = {
            cls.SUCCEED: "SUCCEED",
            cls.ALREADY_LOGGED: "ALREADY LOGGED OR REGISTERED",
            cls.NOT_LOGGED: "NOT LOGGED",
            cls.NO_USER_INCORRECT_PASSWORD: "INCORRECT PASSWORD OR NO SUCH USER",
            cls.INCORRECT_RESPONSE: "INCORRECT RESPONCE",
            cls.UNDEFINED_ERROR: "UNDEFINED ERROR",
            cls.INCORRECT_SESSION: "INCORRECT SESSION NUMBER",
            cls.NO_MONEY: "NOT ENOUGH MONEYS ON BALANCE",
            cls.ENCODING_ERROR: "ENCODING CANNOT BE MADE",
            cls.ALREADY_INITIATED: "ACCOUNT WAS ALREADY INITIATED",
            cls.NULL_ARGUMENT: "Null argument is prohibited",
            cls.CONNECTION_ERROR: "No connection to server",
        }
        return messages.get(code, f"CODE_{code}")

    def __str__(self) -> str:
        message = self.code_to_error_message(self.code)
        if self.body is not None:
            return f"{message}[{self.body}]"
        return message

    @staticmethod
    def _response_to_string(body: object) -> str:
        encoding = _ENCODINGS.get(type(body))
        if encoding is None:
            raise TypeError("Only Java Boolean, Long and Double values can be encoded")
        return b64encode(_HEADERS[encoding] + encoding.pack(body)).decode("ascii")

    @staticmethod
    def _response_from_string(string: str) -> object:
        data = b64decode(string, validate=True)
        for encoding, header in _HEADERS.items():
            if len(data) == len(header) + encoding.size and data.startswith(header):
                return encoding.unpack_from(data, len(header))[0]
        raise ValueError("Unsupported Java response value")


OperationResponse.NOT_LOGGED_RESPONSE = OperationResponse(OperationResponse.NOT_LOGGED)
OperationResponse.INCORRECT_SESSION_RESPONSE = OperationResponse(
    OperationResponse.INCORRECT_SESSION
)
OperationResponse.ALREADY_INITIATED_RESPONSE = OperationResponse(
    OperationResponse.ALREADY_INITIATED
)
OperationResponse.NULL_ARGUMENT_EXCEPTION = OperationResponse(
    OperationResponse.NULL_ARGUMENT
)
OperationResponse.CONNECTION_ERROR_RESPONSE = OperationResponse(
    OperationResponse.CONNECTION_ERROR
)
