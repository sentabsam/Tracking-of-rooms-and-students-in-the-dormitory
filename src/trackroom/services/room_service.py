from src.trackroom.models.Room import Room
from src.trackroom.repositories import room_repository

def delete(number: int):
    room = room_repository.get_by_number(number)
    if not room: raise Exception("Комната не найдена")
    room_repository.delete(room.room_id)
    return "Комната удалена"

def create(number: int, capacity: int, gender: bool, floor: int):
    room = room_repository.get_by_number(number)
    if room: raise Exception("Комната с таким номером уже существует")
    room_repository.create(number = number, capacity = capacity, gender = gender, floor = floor, status = 1)
    return "Комната создана"
