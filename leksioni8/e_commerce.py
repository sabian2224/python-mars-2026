class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def printo_produktin(self):
        print(f"{self.name} {self.price}")


    def __repr__(self):
        return self.name

#Krijmi i nje objekti
p1 = Product("Laptop Lenovo Ideapad", 600)
p1.printo_produktin()
p2 = Product("Laptop Dell Latitude", 750)
p2.printo_produktin()

class ShoppingCart:
    def __init__(self):
        self.items = {

        }

    def add_to_cart(self, product:Product, quantity:int):
        self.items[product] = quantity


    def remove_from_cart(self, product, quantity = 1):
        self.items[product] -= quantity 
        if self.items[product] <= 0:
            self.items.pop(product)

    
    def print_shopping_cart(self):
        total = 0
        for item, qt in self.items.items():
            print(f"{item.name} | ${item.price} (x{qt}) {item.price * qt} ")
            total += item.price * qt
        print("-------------------")
        print(f"Total = ${total}")
        print("-------------------")
        

cart = ShoppingCart()
cart.add_to_cart(p1, 2)
cart.add_to_cart(p2, 1)
cart.print_shopping_cart()

cart.remove_from_cart(p1, 2)
cart.print_shopping_cart()



