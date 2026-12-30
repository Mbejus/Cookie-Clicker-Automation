def check_upgrade_enabled(upgrades):   
    # Buy upgrade
    best_upgrade = None
    for key, value in upgrades.items():
        if value["upgrade_enabled"]:
            best_upgrade = key
            break
    if best_upgrade:
        print(f"Bought upgrade: {best_upgrade}")
        return best_upgrade

def check_best_product(product_data):
        highest_price = 0
        best_item = None
        for product in product_data:
            if product_data[product]["product_enabled"] and product_data[product]["price"] > highest_price:
                highest_price = product_data[product]["price"]
                best_item = product_data[product]["product_id"]
                print(f"Product: {product_data[product]['product_id']}, Class: {product_data[product]['product_class']}, Display Text: {product_data[product]['display_text'] }, Enabled: {product_data[product]['product_enabled']}")

        if best_item:
            print(f"Bought item: {best_item} at price: {highest_price}")
            
        for product in product_data:
                if product_data[product]["product_enabled"]:
                    print(f"Product: {product_data[product]['product_id']}, Class: {product_data[product]['product_class']}, Display Text: {product_data[product]['display_text'] }, Enabled: {product_data[product]['product_enabled']}")

        return best_item