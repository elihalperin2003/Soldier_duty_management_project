# https://github.com/elihalperin2003/Soldier_duty_management_project.git

from soldier_manager import *
from duty_manager import *


def show_menu():
    menu = "\nMenu:\n1. Add a soldier.\n2. Add a duty for a soldier.\n3. Update a soldier's duty status.\n4. View the list of soldiers.\n5. View duties for a soldier.\n6. Remove a soldier.\n0. Exit.\n"
    print(menu)


def get_user_choise():
    return str(input("Choose from the menu: "))


def handle_add_soldier():
    try:
        soldier_id = int(input("Enter soldier ID: "))
        name = input("Enter name: ")
        add_solduer(soldier_id, name)
    except ValueError:
        print("One of the values you entered is invalid")


def handle_add_duty():
    try:
        soldier_id = int(input("Enter soldier ID: "))
        duty_name = input("Enter name of duty: ")
        day = input("Enter day: ")
        add_duty_to_soldier(soldier_id, duty_name, day)
    except ValueError:
        print("One of the values you entered is invalid")
    except KeyError:
        print("The data you are looking for does not exist in the system")


def handle_update_duty_status():
    try:
        soldier_id = int(input("Enter soldier ID: "))
        duty_name = input("Enter name of duty: ")
        new_status = input("Enter a new status: ")
        update_duty_status(soldier_id, duty_name, new_status)
    except ValueError:
        print("One of the values you entered is invalid")
    except KeyError:
        print("The data you are looking for does not exist in the system")


def handle_view_soldiers():
    print(get_all_soldiers())


def handle_view_soldier_duties():
    try:
        soldier_id = int(input("Enter soldier ID: "))
        print(get_soldier_duties(soldier_id))
    except ValueError:
        print("The ID you entered is invalid")
    except KeyError:
        print("The data you are looking for does not exist in the system")


def handle_remove_solduer():
    try:
        soldier_id = int(input("Enter soldier ID: "))
        remove_soldier(soldier_id)
    except ValueError:
        print("The ID you entered is invalid")
    except KeyError:
        print("The data you are looking for does not exist in the system")


def main():
    options = {"1": handle_add_soldier, "2": handle_add_duty, "3": handle_update_duty_status, "4": handle_view_soldiers, "5": handle_view_soldier_duties, "6": handle_remove_solduer}
    progrem_play = True
    while progrem_play:
        show_menu()
        user_choise = get_user_choise()
        if user_choise == "0":
            progrem_play = False
            continue
        try:
            options[user_choise]()
        except KeyError:
            print("The selection does not exist in the menu")


if __name__ == "__main__":
    main()
