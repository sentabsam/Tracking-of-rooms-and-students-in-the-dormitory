from dataclasses import dataclass


@dataclass
class Request:
    request_id: int
    user_id: int
    type: bool
    description: str | None = None
    status: bool | None = 0

    status_name: str | None = None