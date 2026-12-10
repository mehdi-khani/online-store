from tools import get_categories, save_categories, print_color, get_products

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

def edit_category():
    categories = get_categories()

    if not categories:
        print_color("There are no categories.", "r")
        return

    for cat, info in categories.items():
        print_color(f"{cat} ---> {info['name']}", "b")

    category_id = input("\nChoose the category.").strip()

    if category_id not in categories:
        print_color("Invalid option", "r")
        return

    
    new_name = input("\nEnter the new-name: ").strip()

    if not new_name:
        print_color("new-name cannot be empty.", "r")
        return
    
    categories[category_id]['name'] = new_name
    save_categories(categories)
    print_color("Category name changed successfully.", "g")

#---------------------------------------------------------------------#

def delete_category():
    categories = get_categories()
    products = get_products()

    if not categories:
        print_color("There are no category.", "r")
        return

    for cat, info in categories.items():
        print_color(f"{cat} ---> {info['name']}")

    category_id = input("\nEnter the number-category: ").strip()
    if category_id not in categories:
        print_color("Invalid input!", "r")
        return

    for product_id, info in products.items():
        if info['category_id'] == category_id:
            print_color("This category contains products. Move the products to another category", "r")
            return
        
    for cat, info in categories.items():
        if info['parent_id'] == category_id:
            print_color("This category has subcategories, you cannot delete it!", "r")
            return
        
    del categories[category_id]
    save_categories(categories)
    print_color("Category deleted successfully", "g")

#---------------------------------------------------------------------#

def move_category():
    categories = get_categories()

    if not categories:
        print_color("There are no categories.", "r")
        return

    show_categories()

    category_id = input("\nChoose category to move: ").strip()

    if category_id not in categories:
        print_color("Invalid category ID.", "r")
        return

    print_color("\nChoose the new parent category:", "b")
    for cat, info in categories.items():
        if cat != category_id:
            print_color(f"{cat} ---> {info['name']}", "b")

    new_category_id = input(
        "\nEnter new parent ID (0 for main category): "
    ).strip()

    if new_category_id == "0":
        categories[category_id]['parent_id'] = None

    else:
        if new_category_id not in categories:
            print_color("Invalid parent category ID.", "r")
            return

        current_id = new_category_id

        while current_id is not None:

            if current_id == category_id:
                print_color("You cannot move a category inside its own subcategory!", "r")
                return

            current_id = categories[current_id]['parent_id']

        categories[category_id]['parent_id'] = new_category_id

    save_categories(categories)
    print_color("Category moved successfully.", "g")




