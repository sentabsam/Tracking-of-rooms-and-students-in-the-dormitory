from dataclasses import dataclass


@dataclass
class Room:
    room_id: int
    number: int
    capacity: int
    gender: bool
    floor: int
    status: bool

    # status_name = "Full" if status == 