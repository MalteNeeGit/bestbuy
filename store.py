import products

class Store:
    def __init__(self, list_of_products):
        self.list_of_products = list_of_products

    def add_product(self, product):
        """Adds a product to the product list"""
        self.list_of_products.append(product)

    def remove_product(self, product):
        """Removes a product from the product list"""
        self.list_of_products.remove(product)

    def get_total_quantity(self):
        """Gets the combined quantity of all items in the product list"""
        product_count = 0
        for product in self.list_of_products:
            product_count += product.quantity
        return product_count

    def get_all_products(self):
        """Shows all available products"""
        available_products = []
        for product in self.list_of_products:
            if product.is_active() == True:
                available_products.append(product)
        return available_products

    def order(self, shopping_list):
        """Order the item you want from the product list. where you first
        set the item and then the amount which is handeled by indexing"""
        total_price = 0
        for item in shopping_list:
            product_price = item[0].buy(item[1])
            total_price += product_price
        return total_price


def main():
    try:
        bose = products.Product("Bose QuietComfort Earbuds", price=250, quantity=500)
        mac = products.Product("MacBook Air M2", price=1450, quantity=100)
    except Exception as e:
        print(e)
        return
    try:
        best_buy = Store([bose, mac])
        price = best_buy.order([(bose, 5), (mac, 30), (bose, 10)])
        print(f"Order cost: {price} dollars.")
    except Exception as e:
        print(e)

    product_list = [products.Product("MacBook Air M2", price=1450, quantity=100),
                    products.Product("Bose QuietComfort Earbuds", price=250, quantity=500),
                    products.Product("Google Pixel 7", price=500, quantity=250),
                    ]
    try:
        best_buy = Store(product_list)
        all_products = best_buy.get_all_products()
        print(best_buy.get_total_quantity())
        print(best_buy.order([(all_products[0], 1), (all_products[1], 2)]))
    except Exception as e:
        print(e)

if __name__ == "__main__":
    main()