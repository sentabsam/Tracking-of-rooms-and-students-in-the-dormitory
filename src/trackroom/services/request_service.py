from src.trackroom.models.Request import Request
from src.trackroom.repositories import request_repository
from src.trackroom.repositories import user_room_repository
from src.trackroom.repositories import room_repository
from src.trackroom.repositories import user_repository

def decly(request_id: int):
    request = request_repository.get_by_id(request_id)
    if request.status == 1 or request.status == 2: raise Exception("Заявка уже рассмотрена")
    if not request: return None
    request_repository.decly(request_id)

def accept(request_id: int, number: int | None = None):
    request = request_repository.get_by_id(request_id=request_id)
    if not request: raise Exception("Заявка с таким номером не найдена")
    if request.status == 1 or request.status == 2: raise Exception("Заявка уже рассмотрена")
    user = user_repository.get_by_id(request.user_id)
    if not user: raise Exception("Пользователь не сущесивует")
    if request.type == 1:
        if user.inhabited == 1: raise Exception("Пользователь уже заселен")
        room = room_repository.get_by_number(number)
        if not room: raise Exception("Комната не найдена")
        room_id = room.room_id
        if len(user_room_repository.who_lives(room.number)) >= room.capacity: raise Exception("Нет места")
        if user.gender != room.gender: raise Exception("Комната другого пола")
        user_room_repository.inhabit(request.user_id, room_id)
    else:
        if user.inhabited == 0: raise Exception("Пользователь не заселен")
        user_room_repository.evict(request.user_id)
    request_repository.accept(request_id)

def create_in_request(user_id: int, description: str):
    request_repository.create_in(user_id, description)

def create_out_request(user_id: int, description: str):
    request_repository.create_out(user_id, description)

