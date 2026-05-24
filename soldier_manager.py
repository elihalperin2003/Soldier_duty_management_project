from data import data
from utils import *
from duty_manager import get_soldier_duties


def add_solduer(soldier_id: int, name: str):
    if not isinstance(soldier_id, int) or not isinstance(name, str):
        raise ValueError("The type of the arguments is incorrect")
    if is_id_exists(soldier_id):
        raise ValueError("The ID does not exist in the system")
    if is_valid_name(name):
        raise ValueError("The name is invalid")
    dct = {"id": soldier_id, "name": name, "duties": []}
    data.append(dct)
    return None


def remove_soldier(soldier_id: int):
    if not isinstance(soldier_id, int):
        raise ValueError("The type of the arguments is incorrect")
    my_soldier = find_soldier_by_id(soldier_id)
    if not my_soldier:
        raise KeyError("The ID does not exist in the system")
    data.remove(my_soldier)
    return None


def get_all_soldiers():
    txt = "\nsoldiers:\n"
    if not data:
        return "The list is empty"
    for soldier in data:
        txt += str(soldier["id"]) + " - " + soldier["name"] + " - " + "Duties:\n" + ((get_soldier_duties(soldier["id"])) or "[]") + "\n"
    return txt
