from tools import *
from time import sleep

def menu():
    while True:
        print_color("1. sign up", "b")
        sleep(0.5)
        print_color("2. login", "b")
        sleep(0.5)
        print_color("3. exit", "b")
        sleep(0.5)
        option = input("\nEnter your option: ")

        if option == "1":
            registration()

        elif option == "2":
            result = login()
            if result == 'admin':
                admin_panel()

            elif result == 'customer':
                user_panel()

        elif option == "3":
            print_color("End of program! Good Luck", "g")
            break

        else:
            print_color("Invalid option, try again later with another option!", "y")


def admin_panel():
    pass

def user_panel():
    pass