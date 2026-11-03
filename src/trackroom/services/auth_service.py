import hashlib
from src.trackroom.repositories import user_repository
from src.trackroom.models.User import User

def hash_password(password_hash: str):
    return hashlib.sha256(password_hash.encode()).hexdigest()

def authentificate(login: str, password_hash: str):
    user = user_repository.get_by_login(login)
    if not user: return None
    if user.password_hash != hash_password(password_hash):
        return None
    return user

def register_student(name: str, surname: str, gender: bool, login: str, password_hash: str, patronymic: str | None):
    if user_repository.get_by_login(login) != None: raise Exception("Пользователь уже существует")
    user_repository.create(name = name, surname = surname, gender = gender, user_role = 1, login = login, password_hash = hash_password(password_hash), inhabited = 0, patronymic = patronymic)

def register_comandant(name: str, surname: str, gender: bool, login: str, password_hash: str, patronymic: str | None):
    if user_repository.get_by_login(login) != None: raise Exception("Пользователь уже существует")
    user_repository.create(name = name, surname = surname, gender = gender, user_role = 2, login = login, password_hash = hash_password(password_hash), inhabited = 0, patronymic = patronymic)

def create_default_admin():
    if user_repository.get_by_login("admin"):
        return

    user_repository.create(
        name="System",
        surname="Admin",
        gender = 1,
        user_role = 2,
        login = "admin",
        password_hash = hash_password("admin"),
        inhabited = 0,
        patronymic = None
    )

