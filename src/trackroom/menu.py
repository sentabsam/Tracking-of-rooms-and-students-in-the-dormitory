from src.trackroom.auth import *
from src.trackroom.services import student_service, auth_service, room_service, request_service, export_service

def banner(text: str, padding: int = 4, style: str = "double") -> None:
    styles = {
        "double": "╔═╗║║╚═╝",
        "single": "┌─┐││└─┘",
        "round":  "╭─╮││╰─╯",
    }
    tl, h, tr, v1, v2, bl, _, br = styles[style]

    width = len(text) + padding * 2
    print(tl + h * width + tr)
    print(v1 + " " * width + v2)
    print(v1 + text.center(width) + v2)
    print(v1 + " " * width + v2)
    print(bl + h * width + br)

def student_menu(user):

    while True:

        banner(f"Добро пожаловать, {user.name}")
        print("1. Посмотреть номер комнаты проживания")
        print("2. Подать заявку на выселение")
        print("3. Подать заявку на заселение")
        print("4. Мои заявки")
        print("0. Выход")

        choise = int(input("Выберите действие: "))

        if choise == 1:
            try:
                ur = student_service.where_lives(user.user_id)
                print(f"Вы живёте в комнате № {room_service.get_num_by_id(ur.room_id)}")
            except Exception as e:
                print(f"Ошибка: {e}")

        elif choise == 2:
            description = input("Добавьте описание к заявке: ")
            try:
                request_service.create_out_request(user.user_id, description)
                print("Заявка создана")
            except Exception as e:
                print(f"Ошибка {e}")


        elif choise == 3:
            description = input("Добавьте описание к заявке: ")
            try:
                request_service.create_in_request(user.user_id, description)
                print("Заявка создана")
            except Exception as e:
                print(f"Ошибка {e}")

        elif choise == 4:
            try:
                for r in request_service.my_requests(user.user_id):
                    print(f"{r.request_id}: Ваша заявка | Описание {r.description} | Статус {"Рассмотрена" if r.status == 1 else "Не рассмотрена"} ")
            except Exception as e:
                print(f"Ошибка {e}")

        elif choise == 0:
            break

def comandant_menu(user):

    while True:

        banner(f"Добро пожаловать, комендант {user.name}")
        print("1. Добавить коменданта")
        print("2. Меню заявок")
        print("3. Меню комнат")
        print("4. Меню студентов")
        print("5. Экспорт данных (JSON, CSV, XML, YAML)")
        print("0. Выход")

        choise = int(input("Выберите действие: "))

        if choise == 1:
            try:
                register_comandant_ui()
                print("Комендант зарегестрирован")
            except Exception as e:
                print(f"Ошибка {e}")

        elif choise == 2:
            request_menu()

        elif choise == 3:
            room_menu()

        elif choise == 4:
            students()

        elif choise == 5:
            try:
                for path in export_service.export_all():
                    print(f"Создан файл: {path}")
            except Exception as e:
                print(f"Ошибка {e}")

        elif choise == 0:
            break
        

def request_menu():

    while True:

        banner("Заявки")
        print("1. Просмотр всех заявок")
        print("2. Просмотр нерасмотренных заявок")
        print("3. Принять заявку")
        print("4. Отклонить заявку")
        print("0. Выход")

        choise = int(input("Выберите действие: "))

        if choise == 1:
            req = request_service.get_all_requests()
            if len(req) == 0:
                print("Заявок не найдено")
                continue
            for r in req:
                print(f"{r.request_id} | User: {r.user_id} | Description: {r.description} | Status: {"Не расмотрена" if r.status == 0 else "Рассмотрена"} | Type: {"Заселение" if r.type == 1 else "Выселение"}")
                

        if choise == 2:
            req = request_service.get_new()
            if len(req) == 0:
                print("Новых заявок не найдено")
                continue
            for r in req:
                print(f"{r.request_id} | User: {r.user_id} | Description: {r.description} | Status: {"Не расмотрена" if r.status == 0 else "Рассмотрена"} | Type: {"Заселение" if r.type == 1 else "Выселение"}")

        if choise == 3:
            print("Доступные заявки")
            req_new = request_service.get_new()
            if len(req_new) == 0:
                print("Новых заявок не найдено")
                continue
            for r in req_new:
                print(f"{r.request_id} | User: {r.user_id} | Description: {r.description} | Status: {"Не расмотрена" if r.status == 0 else "Рассмотрена"} | Type: {"Заселение" if r.type == 1 else "Выселение"}")
            request_id = input ("Введите id заявки: ")
            req = request_service.get_req_by_id(request_id)
            if req.type == 1:
                number = input("Введите номер комнаты: ")
            else: number = None
            try:
                request_service.accept(int(request_id), int(number))
                print("Заявка принята")
            except Exception as e:
                print(f"Ошибка {e}")

        if choise == 4:
            print("Доступные заявки")
            req_new = request_service.get_new()
            if len(req_new) == 0:
                print("Новых заявок не найдено")
                continue
            for r in req_new:
                print(f"{r.request_id} | User: {r.user_id} | Description: {r.description} | Status: {"Не расмотрена" if r.status == 0 else "Рассмотрена"} | Type: {"Заселение" if r.type == 1 else "Выселение"}")
            request_id = input("Введите id заявки: ")
            try:
                request_service.decly(request_id)
                print("Заявка отклонена")
            except Exception as e:
                print(f"Ошибка {e}")

        if choise == 0:
            break
def room_menu():

    while True:

        banner("Комнаты")
        print("1. Просмотр всех комнат")
        print("2. Просмотр жильцов комнаты")
        print("3. Удаление комнаты")
        print("4. Добавление комнаты")
        print("0. Выход")

        choise = int(input("Выберите действие: "))

        if choise == 1:
            rm = room_service.get_all_room()

            if len(rm) == 0:
                print("Комнат нет")
                continue
            for r in rm:
                print(f"{r.room_id}: Номер: {r.number} | Вместимость: {r.capacity} | Этаж: {r.floor} | Гендер: {"М" if r.gender == 1 else "Ж"}")

        if choise == 2:
            try:
                room_id = int(input("Введите id комнаты: "))
                residents = room_service.get_residents(room_id)

                if not residents:
                    print("В комнате никто не живёт")
                for s in residents:
                    fio = f"{s.surname} {s.name} {s.patronymic or ''}".strip()
                    print(f"{s.user_id} | {fio}")
            except Exception as e:
                print(f"Ошибка: {e}")

        if choise == 3:
            print("Доступные комнаты:")
            rm = room_service.get_all_room()

            if len(rm) == 0:
                print("Комнат нет")
                continue
            for r in rm:
                print(f"{r.room_id}: Номер: {r.number} | Вместимость: {r.capacity} | Этаж: {r.floor} | Гендер: {"М" if r.gender == 1 else "Ж"}")

            room_id = int(input("Введите id комнаты, которую хотите удалить: "))
            try:
                room_service.delete(room_id)
                print("Комната удалена")
            except Exception as e:
                print(f"Ошибка {e}")

        if choise == 4:
            print("\n=== Создание комнаты ===")
            print("Существующие комнаты:")
            rm = room_service.get_all_room()

            if len(rm) == 0:
                print("Комнат нет")
                continue
            for r in rm:
                print(f"{r.room_id}: Номер: {r.number} | Вместимость: {r.capacity} | Этаж: {r.floor} | Гендер: {"М" if r.gender == 1 else "Ж"}")

            number = int(input("Номер: "))
            capacity = int(input("Вместимость: "))
            gender = input("Пол м/ж: ")
            floor = int(input("Этаж: "))

            try:
                room_service.create(number, capacity, 0 if gender.lower == "ж" else 1, floor)
            except Exception as e:
                print(f"Ошибка {e}")
            print("Комната создана")

        if choise == 0:
            break

def students():

    while True:

        banner("Студенты")
        print("1. Просмотр всех пользователей")
        print("2. Просмотр студента")
        print("3. Выселение студента")
        print("0. Выход")

        choise = int(input("Выберите действие: "))

        if choise == 1:
            users = student_service.get_all_users()
            if len(users) == 0:
                print("Студенты не найдены")
            for r in users:
                print(f"{r.user_id} | Имя: {r.name} | Фамилия: {r.surname} | Отчество: {r.patronymic} | Пол: {"М" if r.gender == 1 else "Ж"} | Заселен: {"Да" if r.inhabited == 1 else "Нет"}")

        if choise == 2:
            user_id = int(input("Введите id студента: "))
            r = student_service.student_card(user_id)
            try: 
                print(f"{r.user_id} | Имя: {r.name} | Фамилия: {r.surname} | Отчество: {r.patronymic} | Пол: {"М" if r.gender == 1 else "Ж"} | Заселен: {"Да" if r.inhabited == 1 else "Нет"}")
            except Exception as e:
                print(f"Ошибка {e}")
        if choise == 3:
            print("Студенты:")
            users = student_service.get_all_users()
            if len(users) == 0:
                print("Студенты не найдены")
            for r in users:
                print(f"{r.user_id} | Имя: {r.name} | Фамилия: {r.surname} | Отчество: {r.patronymic} | Пол: {"М" if r.gender == 1 else "Ж"} | Заселен: {"Да" if r.inhabited == 1 else "Нет"}")

            user_id = int(input("Введите id студента: "))
            try:
                student_service.evict(user_id)
                print("Студент выселен")
            except Exception as e:
                print(f"Ошибка {e}")

        if choise == 0:
            break
        