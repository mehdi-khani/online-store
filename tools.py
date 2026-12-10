from json import dump, load
from colorama import Fore as F
import time

def print_color(string, color: str="r"):
    if color == "r":
        print(F.RED + f"\n{string}\n" + F.RESET)
    elif color == "y":
        print(F.YELLOW + f"\n{string}\n" + F.RESET)
    elif color == "b":
        print(F.BLUE + f"\n{string}\n" + F.RESET)
    elif color == "g":
        print(F.GREEN + f"\n{string}\n" + F.RESET)
    else:
        print(f"\n{string}\n")

#---------------------------------------------------------------------#

def read_or_write_data(path: str, data = None, mode: str="r"):
    
    if mode == "r":
        with open(f"{path}.json", encoding="utf-8") as file:
            var = load(file)
        return var
    
    elif mode == "w":
        with open(f"{path}.json", "w", encoding="utf-8") as file:
            dump(data, file, indent=4)
        return None

def get_users():
    users = read_or_write_data("data/users")
    return users

def save_users(users):
    read_or_write_data("data/users", users, "w")

def get_products():
    products = read_or_write_data("data/products")
    return products

def save_products(products):
    read_or_write_data("data/products", products, "w")

def get_categories():
    categories = read_or_write_data("data/categories")
    return categories

def save_categories(categories):
    read_or_write_data("data/categories", categories, "w")

#-------------------------------------------------------------#

def  check_username(username, users):

    if not username:
        print_color("Username cannot be empty", "y")
        return False

    if username in users:
        print_color(f"This username '{username}' has already been taken.", "r")
        return False
    
    return True
#-------------------------------------------------------------#

def check_password(password):

    if len(password) < 8:
        return False

    has_upper = False
    has_lower = False
    has_digit = False

    for char in password:
        if char.isupper():
            has_upper = True

        elif char.islower():
            has_lower = True

        elif char.isdigit():
            has_digit = True

    if has_upper and has_lower and has_digit:
        return True

    return False

#-------------------------------------------------------------#

def check_card_number(card_number):

    if len(card_number) != 16:
        return False
    if not card_number.isdigit():
        return False
    
    return True

#-------------------------------------------------------------#

def check_cvv2(cvv2):
    if len(cvv2) not in (3,4):
        return False
    
    if not cvv2.isdigit():
        return False
    
    return True

#-------------------------------------------------------------#

def registration():
    users = get_users()
    username = input("\nEnter your username: ").lower().strip()
    if not check_username(username, users):
        return

    password = input("\nEnter your password: ")
    if not check_password(password):
        print_color("Invalid password!", "r")
        return
    
    card_number = input("\nEnter your card-number: ").strip()
    if not check_card_number(card_number):
        print_color("Invalid car-number", "r")
        return

    cvv2 = input("\nEnter your cvv2: ").strip()
    if not check_cvv2(cvv2):
        print_color("Invalid cvv2", "r")
        return

    users[username] = {
        "username":username,
        "password":password,
        "status":"pending",
        "role":"customer",
        "balance":0,
        "card_number":card_number,
        "cvv2":cvv2,
        "failed_attempts":0,
        "locked_until":0
    }
    save_users(users)
    print_color("Your request has been successfully submitted.", "g")

#-------------------------------------------------------------#

def login():
    users = get_users()

    username = input("\nEnter your username: ").lower().strip()
    if username not in users:
        print_color(f"This username '{username}' does not exist in the database.", "r")
        return

    status = users[username]['status']
    if status == 'pending':
        print_color("This account has not yet been verified.", "y")
        return
    
    if status == 'rejected':
        print_color("Registration request rejected.", "r")
        return
    
    if status == 'ban':
        print_color("The account has been blocked.", "r")
        return

    if status == 'active':

        locked_until = users[username].get("locked_until", 0)
        failed_attempts = users[username].get("failed_attempts", 0)

        current_time = time.time()

        if locked_until > current_time:
            remaining_time = int(locked_until - current_time)
            print_color(f"Please wait '{remaining_time}' second.", "y")
            return

        if ( locked_until != 0 ) and ( locked_until <= current_time ):
            users[username]['failed_attempts'] = 0
            users[username]['locked_until'] = 0
            save_users(users)

        password = input("\nEnter your password: ")
        if users[username]['password'] == password:
            users[username]['failed_attempts'] = 0
            users[username]['locked_until'] = 0
            print_color(f"Login...\nWelcome!", "g")
            save_users(users)

            if users[username]['role'] == "admin":
                return 'admin'
            elif users[username]['role'] == 'customer':
                return 'customer'
            else:
                return None

        else:
            users[username]['failed_attempts'] +=1
            print_color(f"Incorrect password! try again! your remaining chance: {3 - users[username]['failed_attempts']}", "y")

            if users[username]['failed_attempts'] >= 3:
                users[username]['locked_until'] = current_time + 60
                print_color(f"Oh! Your account is locked for 60 second.", "r")
            save_users(users)
    else:
        print_color("Invalid account status. Please contact the administrator.", "r")