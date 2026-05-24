from data import data


def find_soldier_by_id(soldier_id: int):
    for soldier in data:
        if soldier["id"] == soldier_id:
            return soldier
    else:
        return None


def find_index_by_id(soldier_id: int):
    for soldier in data:
        if soldier["id"] == soldier_id:
            return data.index(soldier)
    else:
        return None


def find_duty_by_name(duties: list, duty_name: str):
    for duty in duties:
        if duty["duty_name"] == duty_name:
            return duty
    else:
        return None


def find_index_duty_by_name(duties: list, duty_name: str):
    for duty in duties:
        if duty["duty_name"] == duty_name:
            return duties.index(duty)
    else:
        return None


def is_valid_status(status: str):
    return status in ["pending", "completed", "missed"]


def is_valid_name(name: str):
    return len(name) == 0


def soldier_has_duty(soldier: dict, duty_name: str):
    return duty_name in soldier["duties"]


def is_valid_day(day: str):
    return day in ["sunday", "monday", "tuesday", "wednesday", "thursday"]


def is_id_exists(soldier_id: int):
    for soldier in data:
        if soldier["id"] == soldier_id:
            return True
    else:
        return False
