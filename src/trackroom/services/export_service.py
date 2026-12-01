import csv
import json
import sqlite3
import xml.etree.ElementTree as ET
from pathlib import Path

import yaml 

from src.trackroom.database.database import get_connection

OUT_DIR = Path(__file__).resolve().parents[3] / "out"  


SQL = """
    SELECT r.room_id, r.number, r.capacity, r.gender AS room_gender,
           r.floor, r.status,
           u.user_id, u.surname, u.name, u.patronymic,
           u.gender AS user_gender, u.inhabited
    FROM Room r
    LEFT JOIN User_room ur ON ur.room_id = r.room_id
    LEFT JOIN User u ON u.user_id = ur.user_id
    ORDER BY r.number, u.surname, u.name
"""

BOOL_FIELDS = {"gender", "status", "inhabited"}   
ROOT_TAG, ITEM_TAG = "rooms", "room"             
ITEM_TAGS = {"residents": "resident"}            


def _query(sql: str) -> list[dict]:
    conn = get_connection()
    conn.row_factory = sqlite3.Row
    try:
        return [dict(r) for r in conn.execute(sql).fetchall()]
    finally:
        conn.close()


def _normalize(row: dict) -> dict:
    """0/1 -> False/True для булевых полей, чтобы в JSON/YAML были true/false."""
    return {k: (bool(v) if k in BOOL_FIELDS and v is not None else v)
            for k, v in row.items()}


def load_data() -> list[dict]:
    """JOIN возвращает по строке на каждого жильца; собираем их в комнаты."""
    rooms = {}                                   
    for row in _query(SQL):
        room_id = row["room_id"]

        if room_id not in rooms:                  
            rooms[room_id] = _normalize({
                "room_id": room_id,
                "number": row["number"],
                "capacity": row["capacity"],
                "gender": row["room_gender"],
                "floor": row["floor"],
                "status": row["status"],
                "residents": [],
            })

        if row["user_id"] is not None:            
            rooms[room_id]["residents"].append(_normalize({
                "user_id": row["user_id"],
                "surname": row["surname"],
                "name": row["name"],
                "patronymic": row["patronymic"],
                "gender": row["user_gender"],
                "inhabited": row["inhabited"],
            }))

    return list(rooms.values())

def write_json(data, path: Path) -> None:
    with open(path, "w", encoding="utf-8") as f:
        json.dump(data, f, ensure_ascii=False, indent=2)

def write_yaml(data, path: Path) -> None:
    with open(path, "w", encoding="utf-8") as f:
        yaml.safe_dump(data, f, allow_unicode=True, sort_keys=False,
                       default_flow_style=False)

def _scalar(v) -> str:
    if v is None:
        return ""
    if isinstance(v, bool):
        return "true" if v else "false"
    return str(v)


def _flatten(row: dict) -> dict:
    """CSV не умеет вложенность: список объектов склеиваем в одну ячейку через ';'."""
    flat = {}
    for k, v in row.items():
        if isinstance(v, list):
            flat[k] = ";".join(
                " ".join(_scalar(x) for x in item.values() if x is not None)
                if isinstance(item, dict) else _scalar(item)
                for item in v
            )
        else:
            flat[k] = _scalar(v)
    return flat


def write_csv(data, path: Path) -> None:
    rows = [_flatten(r) for r in data]
    fieldnames = list(rows[0]) if rows else []
    # utf-8-sig — чтобы Excel правильно показал кириллицу
    with open(path, "w", encoding="utf-8-sig", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(rows)

def _to_xml(parent: ET.Element, tag: str, value) -> None:
    el = ET.SubElement(parent, tag)
    if isinstance(value, dict):
        for k, v in value.items():
            _to_xml(el, k, v)
    elif isinstance(value, list):
        item_tag = ITEM_TAGS.get(tag, "item")
        for item in value:
            _to_xml(el, item_tag, item)
    elif value is not None:
        el.text = _scalar(value)


def write_xml(data, path: Path) -> None:
    root = ET.Element(ROOT_TAG)
    for record in data:
        _to_xml(root, ITEM_TAG, record)
    tree = ET.ElementTree(root)
    ET.indent(tree, space="  ")
    tree.write(path, encoding="utf-8", xml_declaration=True)

def export_all() -> list[Path]:
    OUT_DIR.mkdir(parents=True, exist_ok=True)      # создаём out, если его нет
    data = load_data()

    files = {
        "data.json": write_json,
        "data.csv":  write_csv,
        "data.xml":  write_xml,
        "data.yaml": write_yaml,
    }
    result = []
    for name, writer in files.items():
        path = OUT_DIR / name
        writer(data, path)
        result.append(path)
    return result


if __name__ == "__main__":
    for p in export_all():
        print("Создан:", p)