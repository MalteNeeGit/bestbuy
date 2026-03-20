class Product:
    def __init__(self,name, price, quantity):

        #NAME
        if name.strip() == "":
            raise Exception ("Name cant be empty")
        self.name = name

        #PRICE
        if price < 0:
            raise Exception ("Price cant be negative")
        self.price = price

        #QUANTITY
        if quantity < 0:
            raise Exception ("Quantity cant be negative")
        self.quantity = quantity

        #ACTIVE
        self.active = True

    def get_quantity(self):
        """Returns the quantity of an item"""
        return int(self.quantity)

    def set_quantity(self,quantity):
        """Sets the quantity of an item"""
        self.quantity = quantity
        if self.quantity == 0:
            self.deactivate()

    def is_active(self):
        """Shows the active state of an item"""
        return self.active

    def activate(self):
        """Activates an item"""
        self.active = True

    def deactivate(self):
        """Deactivates an item"""
        self.active = False

    def show(self):
        """Shows the stats of an item"""
        return f"{self.name}, Price: ${self.price}, Quantity: {self.quantity}"

    def buy(self, requested_quantity):
        """Lets you buy the item if the requested_quantity is ok"""
        if not self.is_active():
            raise Exception("The requested product is not available anymore")
        if requested_quantity <= 0:
            raise Exception("You nee to buy at least 1 item")
        if requested_quantity > self.quantity:
            raise Exception("We dont have that many items")

        self.set_quantity(self.quantity - requested_quantity)
        return self.price * requested_quantity


