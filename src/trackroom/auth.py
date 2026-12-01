from src.trackroom.services.auth_service import *

def login():
    print("\n=== Авторизация ===")

    login_value = input("Логин: ")
    password_value = input("Пароль: ")

    user = authentificate(login_value, password_value)

    if not user:
        print("Неверный логин или пароль")
        return None 
    print(f"\nДобро пожаловать, {user.name} {user.surname}")
    return user

def register():
    print("\n=== Регистрация студента ===")

    name = input("Имя: ")
    surname = input("Фамиия: ")
    patronymic = input("Отчество при наличии: ")
    gender = 0 if input("Пол(М/Ж): ").lower() == "ж" else 1
    login_value = input("Логин: ")
    password_value = input("Пароль: ")

    try:
        register_student(name, surname, gender, login_value, password_value, patronymic)
        print("\nРегистрация успешна")
    except Exception as e:
        print(f"\nОшибка: {e}")

def register_comandant_ui():
    print("\n=== Регистрация коменданта ===")

    name = input("Имя: ")
    surname = input("Фамиия: ")
    patronymic = input("Отчество при наличии: ")
    gender = 0 if input("Пол(М/Ж): ").lower() == "ж" else 1
    login_value = input("Логин: ")
    password_value = input("Пароль: ")

    try:
        register_comandant(name, surname, gender, login_value, password_value, patronymic)
        print("\nКомендант создан")
    except Exception as e:
        print(f"\nОшибка {e}")

