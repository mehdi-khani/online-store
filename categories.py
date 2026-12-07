from tools import get_categories, save_categories, print_color

def generate_category_id():
    category = get_categories()

    if not category:
        new_id = str(1)

    else:

        max_id = max( int(category_id) for category_id in category )
        new_id = str(max_id+1)
    return new_id
#---------------------------------------------------------------------#
def add_category():
    while True:
        categories = get_categories()

        category = input("\nEnter category name: ").strip()
        if not category:
            print_color("Category cannot be empty.", "r")
            continue

        print_color("\n1. Create a main category", "b")
        print_color("\n2. Create a sub category", "b")
        option = input("\nChoose an option: ")
        if option == "1":

            parent_id = None
            new_id = generate_category_id()

            categories[new_id] = {
                "name": category,
                "parent_id":parent_id
            }
            save_categories(categories)

            print_color("Category added as a parent.", "g")
            break

        elif option == "2":
            if not categories:
                print_color("No categories available. Create a main category first.", "y")
                continue

            for key, info in categories.items():
                print_color(f"{key} ---> {info['name']}")

            parent_id = input("Choose ID: ").strip()

            if parent_id in categories:
                new_id = generate_category_id()

                categories[new_id] = {
                    "name":category,
                    "parent_id":parent_id
                }
                save_categories(categories)
                print_color("Category added as a child.", "g")
                break


            else:
                print_color("Invalid category ID.", "r")
                continue


        else:
            print_color("Invalid option.", "r")

#---------------------------------------------------------------------#

def show_categories():
    categories = get_categories()

    if not categories:
        print_color("There are no category.", "r")
        return
    for category_id, info in categories.items():
        if info['parent_id'] is None:
            print_color(info['name'], "b")
            show_sub_categories(categories, category_id, 1)

#---------------------------------------------------------------------#

def show_sub_categories(categories, parent_id, level):

    for cat, info in categories.items():
        if info['parent_id'] == parent_id:
            lvl = "   " * level
            print_color(f"{lvl}{info['name']}", "g")
            show_sub_categories(categories, cat, level+1)

#---------------------------------------------------------------------#

def edit_categories():
    categories = get_categories()

    for cat, info in categories.items():
        print_color(f"{cat} ---> {info['name']}")
    ID = input("insert id for edit")
    if ID in categories:
        new_name = input("Enter new-name: ").lower().strip()
        info['name'] = new_name
        save_categories(categories)

edit_categories()