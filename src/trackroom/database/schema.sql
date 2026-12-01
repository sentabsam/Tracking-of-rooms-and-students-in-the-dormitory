PRAGMA foreign_keys = ON;

--Удаление старых таблиц(зависимые)
DROP TABLE IF EXISTS Request;
DROP TABLE IF EXISTS User_room;
DROP TABLE IF EXISTS User;

--Удаление старых таблиц(независимые)
DROP TABLE IF EXISTS Room;
DROP TABLE IF EXISTS User_role;

--Роли пользователей
CREATE TABLE User_role(
    user_role_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL UNIQUE
);

--Комнаты
CREATE TABLE Room(
    room_id INTEGER PRIMARY KEY AUTOINCREMENT,
    number INTEGER NOT NULL UNIQUE,
    capacity INTEGER NOT NULL CHECK(capacity > 0),
    gender BOOLEAN NOT NULL,
    floor INTEGER NOT NULL,
    status BOOLEAN NOT NULL DEFAULT TRUE
);

--Пользователь
CREATE TABLE User(
    user_id INTEGER PRIMARY KEY AUTOINCREMENT,
    name TEXT NOT NULL,
    surname TEXT NOT NULL,
    gender BOOLEAN NOT NULL,
    user_role INTEGER NOT NULL,
    login TEXT NOT NULL,
    password_hash TEXT NOT NULL,
    inhabited BOOLEAN NOT NULL,
    patronymic TEXT,

    FOREIGN KEY (user_role) REFERENCES User_role(user_role_id)
);

--Заявки
CREATE TABLE Request(
    request_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    type BOOLEAN NOT NULL,
    description TEXT,
    status INTEGER NOT NULL DEFAULT 0 CHECK(status IN (0, 1, 2)),

    FOREIGN KEY (user_id) REFERENCES User(user_id)
);

--Комната пользователя
CREATE TABLE User_room(
    user_room_id INTEGER PRIMARY KEY AUTOINCREMENT,
    user_id INTEGER NOT NULL,
    room_id INTEGER NOT NULL,

    FOREIGN KEY (user_id) REFERENCES User(user_id),
    FOREIGN KEY (room_id) REFERENCES Room(room_id)
);

INSERT INTO User_role(name)
VALUES ('client'), ('admin');

INSERT INTO User(name, surname, gender, user_role, login, password_hash, inhabited, patronymic)
VALUES ('Alexander', 'Markov', 1, 2, 'shashaa', '123456', 1, 'Leonidovich'),
('Elon', 'Musk', 1, 1, 'elon123', 'abc123', 0, Null),
('Vladimir', 'Putin', 1, 1, 'vladimir', '333333', 1, 'Vladimirovich');

INSERT INTO Request(user_id, type, description, status)
VALUES (2, 1, 'Zaselite v vashu klassnuyu obshagu please', 0), (3, 0, 'Выселяюсь', 0);

INSERT INTO Room(number, capacity, gender, floor, status)
VALUES (1, 3, 1, 2, 1), (2, 2, 0, 2, 1);

INSERT INTO User_room(user_id, room_id)
VALUES (1, 1), (3, 1);

UPDATE Room
SET status = 0
WHERE room_id = 2

UPDATE Room
SET status = 0
WHERE room_id = 3