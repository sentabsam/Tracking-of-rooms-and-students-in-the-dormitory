from src.trackroom.models.User import User
from src.trackroom.repositories import user_repository
from src.trackroom.repositories import user_room_repository

def student_card(user_id: int):
    user = user_repository.get_by_id(user_id)
    if not user: raise Exception("Пользователь не найден")
    return user

def inhabit(user_id: int, room_id: int):
    if not user_repository.get_by_id(user_id): raise Exception("Пользователь не найден")
    elif user_repository.get_by_id(user_id).inhabited == 1: raise Exception("Пользователь уже заселен")
    user_room_repository.inhabit(user_id = user_id, room_id = room_id)

def where_lives(user_id: int):
    if not user_repository.get_by_id(user_id): raise Exception("Пользователь не найден")
    if user_repository.get_by_id(user_id).inhabited == 0: raise Exception("Пользователь еще не заселен")
    return user_room_repository.where_lives(user_id = user_id)

def evict(user_id: int):
    if not user_repository.get_by_id(user_id): raise Exception("Пользователь не найден")
    elif user_repository.get_by_id(user_id).inhabited == 0: raise Exception("Пользователь не заселен")
    user_room_repository.evict(user_id)

def get_all_users():
    return user_repository.get_all()

