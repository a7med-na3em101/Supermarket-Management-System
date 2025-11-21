from Inventory import Inventory

class Customer:
    def __init__(self, name):
        self.name = name
        self.cart = []

    def viewproduct(self):
        products = Inventory.GetProducts()
        if len(products) == 0:
            print("No products available.")
        else:
            for product in products:
                print(f"ID: {product.pid}, Name: {product.name}, Price: ${product.price}, Quantity: {product.quantity}")

    def AddCart(self, product):
        self.cart.append(product)
        print(f"Product '{product.name}' added to cart successfully.")

    def ViewCart(self):
        if len(self.cart) == 0:
            print("Your cart is empty.")
        else:
            total = 0
            for product in self.cart:
                print(f"ID: {product.pid}, Name: {product.name}, Price: ${product.price}, Quantity: {product.quantity}")
                total += product.price * product.quantity
            print(f"Total: ${total}")

    def ClearCart(self):
        self.cart = []
        