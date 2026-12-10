from tools import get_users, save_users, print_color


def manage_registration_requests():

    while True:
        users = get_users()
        users_waiting = []

        for user in users:
            if users[user]['status'] == 'pending':
                users_waiting.append(user)

        if not users_waiting:
            print_color("There are no pending requests.", "g")
            return

        print_color("\nPending Registration Requests:", "b")
        for user in users_waiting:
            print_color(user, "y")

        username = input("\nSelect username (q to exit): ").lower().strip()

        if username == "q":
            return

        if username not in users_waiting:
            print_color("This username is not in the waiting list!", "r")
            continue

        while True:
            print_color("\n1. Approve", "g")
            print_color("2. Reject", "r")

            option = input("\nChoose an option: ")

            if option == "1":
                users[username]['status'] = 'active'
                save_users(users)
                print_color(f"User '{username}' approved successfully!", "g")
                break

            elif option == "2":
                users[username]['status'] = 'rejected'
                save_users(users)
                print_color(f"User '{username}' rejected successfully!", "y")
                break

            else:
                print_color("Invalid option! Try again.", "r")

def ban_unban_users():

    while True:

        users = get_users()

        if not users:
            print_color("No user exist in our database.", "r")
            return

        for user, info in users.items():
            print_color(f"name: {user} --- role: {info['role']}status: {info['status']}")

        username = input("\nEnter the username ( q t exit ): ").lower().strip()

        if username == 'q':
            break

        if username not in users:
            print_color("This user not in our database", "r")
            continue

        print_color("\n1. ban users", "b")
        print_color("2. unban user", "b")

        option = input("\nChoose an option: ")

        if option == "1":

            if users[username]['role'] == 'admin':
                print_color("You cannot ban an admin account.", "r")
                continue

            if users[username]['status'] == 'ban':
                print_color("This user is already banned.", "y")
                continue

            if users[username]['status'] == 'active':
                users[username]['status'] = 'ban'
                save_users(users)
                print_color("The operation was successful.", "g")

            else:
                print_color("This user cannot be banned.", "r")


        elif option == "2":

            if users[username]['status'] == 'active':
                print_color("This user is already active.", "y")
                continue

            if users[username]['status'] == 'ban':
                users[username]['status'] = 'active'
                save_users(users)
                print_color("The operation was successful.", "g")

            else:
                print_color("This user cannot be unbanned.", "r")


        else:
            print_color("Invalid option.", "r")