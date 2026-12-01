from src.trackroom.models.Room import Room
from src.trackroom.repositories import room_repository, user_room_repository, user_repository

def delete(room_id: int):
    room = room_repository.get_by_id(room_id)
    if not room: raise Exception("Комната не найдена")
    room_repository.delete(room.room_id)
    return "Комната удалена"

def create(number: int, capacity: int, gender: bool, floor: int):
    room = room_repository.get_by_number(number)
    if room: raise Exception("Комната с таким номером уже существует")
    room_repository.create(number = number, capacity = capacity, gender = gender, floor = floor, status = 1)
    return "Комната создана"

def get_all_room():
    return room_repository.get_all()

def get_num_by_id(room_id: int):
    room = room_repository.get_by_id(room_id)
    if not room: raise Exception("Комнаты не существует")
    return room.number

def get_room_by_id(room_id: int):
    room = room_repository.get_by_id(room_id)
    if not room: raise Exception("Комнаты не существует")
    return room

def get_residents(room_id: int):
    if not room_repository.get_by_id(room_id):
        raise Exception("Комната не найдена")
    return user_repository.get_by_room(room_id)