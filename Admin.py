from Inventory import Inventory


class Admin:
    def __init__(self,name,password):
        self.name = name
        self.password=password


    def AddProduct(self, product):
            Inventory.AddProduct(product)
            print(f"Admin {self.name} added product: {product.name}")

        
        


    def GetProducts(self):
            x=Inventory.GetProducts()
            for i in x:
                print(f"{i.name}")

    

    def RemoveProduct(self, product):
        
            Inventory.RemoveProduct(product)
            print(f"Admin {self.name} remove product: {product.name}")



    def UpdateProduct(self, old_product, new_product):
            Inventory.UpdateProduct(old_product, new_product)
            print(f"Admin {self.name} Update product: {new_product.name} instead of {old_product.name}")


