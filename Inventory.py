class Inventory:
    products = []
    
    def __init__(self):
        pass

    @staticmethod
    def AddProduct(product):
        Inventory.products.append(product)
        print(f"Product added successfully: {product.name} (ID: {product.pid}, Price: {product.price}, Qty: {product.quantity})")

    @staticmethod
    def GetProducts():
        if len(Inventory.products) == 0:
            print("No products in inventory.")
            return []
        return Inventory.products
    
    @staticmethod
    def RemoveProduct(product):
        for p in Inventory.products:
            if p.pid == product.pid:
                Inventory.products.remove(p)
                print(f"Product removed successfully: {p.name}")
                return
        print(f"Product with ID {product.pid} not found in the inventory.")

    @staticmethod
    def UpdateProduct(old_product, new_product):
        for i, p in enumerate(Inventory.products):
            if p.pid == old_product.pid:
                Inventory.products[i] = new_product
                print(f"Product updated successfully: {old_product.name} -> {new_product.name}")
                return
        print(f"Product with ID {old_product.pid} not found in the inventory.")
