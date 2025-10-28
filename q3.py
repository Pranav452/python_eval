class Product:
   
    def __init__(self, name, price, quantity):
        self.name = name
        self.price = price
        self.quantity = quantity

    def __str__(self):
        return f"{self.name} - {self.price} - {self.quantity}"

    def __add__(self, other):
        return self.price + other.price * other.quantity

    def __lt__(self, other):
        return self.price < other.price

class Inventory:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def __len__(self):
        return len(self.products)
    def __getitem__(self, index):
        return self.products[index]
    def search_by_name(self, name):
        return [product for product in self.products if product.name == name]
    
    