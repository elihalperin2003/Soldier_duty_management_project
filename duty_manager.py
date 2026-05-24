from data import data
from utils import *


def add_duty_to_soldier(soldier_id: int, duty_name: str, day: str):
    if not isinstance(soldier_id, int) or not isinstance(duty_name, str) or not isinstance(day, str):
        raise ValueError("The type of the arguments is incorrect")
    my_soldier = find_soldier_by_id(soldier_id)
    if not my_soldier:
        raise KeyError("The ID does not exist in the system")
    if soldier_has_duty(my_soldier, duty_name):
        raise ValueError("The duty already exists")
    if not is_valid_day(day):
        raise ValueError("An invalid day was entered")
    duty = {"duty_name": duty_name, "day": day, "status": "pending"}
    ind = find_index_by_id(soldier_id)
    data[ind]["duties"].append(duty)  # type: ignore
    return None


def update_duty_status(soldier_id: int, duty_name: str, new_status: str):
    if not isinstance(soldier_id, int) or not isinstance(duty_name, str) or not isinstance(new_status, str):
        raise ValueError("The type of the arguments is incorrect")
    my_soldier = find_soldier_by_id(soldier_id)
    if not my_soldier:
        raise KeyError("The ID does not exist in the system")
    my_duty = find_duty_by_name(my_soldier["duties"], duty_name)
    if not my_duty:
        raise KeyError("The duty does not exists")
    if not is_valid_status(new_status):
        raise ValueError("Status is invalid")
    ind = find_index_by_id(soldier_id)
    ind_duty = find_index_duty_by_name(my_soldier["duties"], duty_name)
    data[ind]["duties"][ind_duty]["status"] = new_status  # type: ignore
    return None


def get_soldier_duties(soldier_id: int):
    if not isinstance(soldier_id, int):
        raise ValueError("The type of the arguments is incorrect")
    my_soldier = find_soldier_by_id(soldier_id)
    if not my_soldier:
        raise KeyError("The ID does not exist in the system")
    txt = ""
    for duty in my_soldier["duties"]:
        txt += duty["duty_name"] + " - " + duty["day"] + " - " + duty["status"] + "\n"
    if not my_soldier["duties"]:
        return "There are not duties yet"
    return txt
