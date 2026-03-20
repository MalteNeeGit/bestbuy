import products

class Store:
    def __init__(self, list_of_products):

        #VALIDATION
        if not isinstance(list_of_products, list):
            raise Exception ("We need a list to initialise")
        elif len(list_of_products) <= 0:
            raise Exception ("List cant be empty")

        for item in list_of_products:
            if not isinstance(item, products.Product):
                raise Exception("The item must be of the class Product")

        self.list_of_products = list_of_products

    def add_product(self, product):
        """Adds a product to the product list"""
        self.list_of_products.append(product)

    def remove_product(self, product):
        """Removes a product from the product list"""
        self.list_of_products.remove(product)

    def get_total_quantity(self):
        """Gets the combined requested_quantity of all items in the product list"""
        return sum (product.quantity for product in self.list_of_products)

    def get_all_products(self):
        """Shows all available products"""
        return [product for product in self.list_of_products if product.is_active()]

    def order(self, shopping_list):
        """Order the item you want from the product list. where you first
        set the item and then the amount which is handeled by indexing"""
        total_price = 0
        for item in shopping_list:
            product_price = item[0].buy(item[1])
            total_price += product_price
        return total_price

