from src.trackroom.models.User import User
from src.trackroom.repositories import user_repository
from src.trackroom.repositories import user_room_repository

def student_card(user_id: int):
    user = user_repository.get_by_id(user_id)
    if not user: raise Exception("Пользователь не найден")
    return user

def inhabit(user_id: int, room_id: int):
    if not user_repository.get_by_id(user_id): raise Exception("Пользователь не найден")
    user_room_repository.inhabit(user_id = user_id, room_id = room_id)

def where_lives(user_id: int):
    if not user_repository.get_by_id(user_id): raise Exception("Пользователь не найден")
    return user_room_repository.where_lives(user_id = user_id)