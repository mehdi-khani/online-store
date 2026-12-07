from tools import print_color, get_products, save_products

def generate_product_id():
    products = get_products()

    if not products:
        new_id = str(1001)

    else:
        max_id = max ( int(product_id) for product_id in products )
        new_id = str(max_id+1)

    return new_id

    