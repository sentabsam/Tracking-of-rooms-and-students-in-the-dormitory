from src.trackroom.database.database import init_db

from src.trackroom.auth import *

from src.trackroom.menu import student_menu, comandant_menu, banner

from src.trackroom.services.auth_service import create_default_admin

def main():
    init_db()
    create_default_admin()

    while True:

        banner("Общежитие")
        print("1. Вход")
        print("2. Регистрация")
        print("0. Выход")

        choise = int(input("Выберите действие: "))

        if choise == 1:
            user = login()
            if not user: continue

            if user.user_role == 2: 
                comandant_menu(user)
            else:
                student_menu(user)
        elif choise == 2:
            register()

        elif choise == 0:
            print("До свидания!")
            break

        else: 
            print("Неверный выбор")

if __name__ == "__main__":
    main()