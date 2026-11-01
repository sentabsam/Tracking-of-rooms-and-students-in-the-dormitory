from dataclasses import dataclass


@dataclass
class User:
    user_id: int
    name: str
    surname: str
    gender: bool
    user_role: int
    login: str
    password_hash: str
    inhabited: bool
    patronymic: str | None = None