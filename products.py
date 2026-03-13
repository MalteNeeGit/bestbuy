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
        return int(self.quantity)

    def set_quantity(self,quantity):
        self.quantity = quantity
        if self.quantity == 0:
            self.deactivate()

    def is_active(self):
        return self.active

    def activate(self):
        self.active = True

    def deactivate(self):
        self.active = False

    def show(self):
        print(f"{self.name}, Price: {self.price}, Quantity: {self.quantity}")

    def buy(self, quantity):
        if quantity <= 0:
            raise Exception("You nee to buy at least 1 item")
        if quantity > self.quantity:
            raise Exception("We dont have that many items")

        self.set_quantity(self.quantity - quantity)
        return self.price * quantity




bose = Product("Bose QuietComfort Earbuds", price=250, quantity=500)
mac = Product("MacBook Air M2", price=1450, quantity=100)

print(bose.buy(50))
print(mac.buy(100))
print(mac.is_active())

bose.show()
mac.show()

bose.set_quantity(1000)
bose.show()

