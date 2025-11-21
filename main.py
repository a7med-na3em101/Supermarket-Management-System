from Admin import Admin
from Product import Product
from Inventory import Inventory
from Customer import Customer

def display_menu():
    print("\n" + "="*50)
    print("         SUPERMARKET MANAGEMENT SYSTEM")
    print("="*50)
    print("1. Admin - Add Product")
    print("2. Admin - View All Products")
    print("3. Admin - Remove Product")
    print("4. Admin - Update Product")
    print("5. Customer - View Products")
    print("6. Customer - Add to Cart")
    print("7. Customer - View Cart")
    print("8. Customer - Clear Cart")
    print("9. Exit")
    print("="*50)

def get_admin_credentials():
    name = input("Enter Admin Name: ")
    password = input("Enter Admin Password: ")
    return Admin(name, password)

def add_product_operation(admin):
    try:
        pid = int(input("Enter Product ID: "))
        name = input("Enter Product Name: ")
        price = float(input("Enter Product Price: "))
        quantity = int(input("Enter Product Quantity: "))
        product = Product(pid, name, price, quantity)
        admin.AddProduct(product)
    except ValueError:
        print("Invalid input! Please enter correct data types.")

def view_products_operation(admin):
    print("\n--- Products in Inventory ---")
    admin.GetProducts()

def remove_product_operation(admin):
    try:
        pid = int(input("Enter Product ID to Remove: "))
        name = input("Enter Product Name: ")
        price = float(input("Enter Product Price: "))
        quantity = int(input("Enter Product Quantity: "))
        product = Product(pid, name, price, quantity)
        admin.RemoveProduct(product)
    except ValueError:
        print("Invalid input! Please enter correct data types.")

def update_product_operation(admin):
    try:
        print("--- Enter Old Product Details ---")
        old_pid = int(input("Enter Old Product ID: "))
        old_name = input("Enter Old Product Name: ")
        old_price = float(input("Enter Old Product Price: "))
        old_quantity = int(input("Enter Old Product Quantity: "))
        old_product = Product(old_pid, old_name, old_price, old_quantity)
        
        print("\n--- Enter New Product Details ---")
        new_pid = int(input("Enter New Product ID: "))
        new_name = input("Enter New Product Name: ")
        new_price = float(input("Enter New Product Price: "))
        new_quantity = int(input("Enter New Product Quantity: "))
        new_product = Product(new_pid, new_name, new_price, new_quantity)
        
        admin.UpdateProduct(old_product, new_product)
    except ValueError:
        print("Invalid input! Please enter correct data types.")

def main():
    Inventory.products = []
    
    customer = None
    admin = None
    
    while True:
        display_menu()
        choice = input("Enter your choice (1-9): ")
        
        if choice == '1':
            if admin is None:
                admin = get_admin_credentials()
            add_product_operation(admin)
            
        elif choice == '2':
            if admin is None:
                admin = get_admin_credentials()
            view_products_operation(admin)
            
        elif choice == '3':
            if admin is None:
                admin = get_admin_credentials()
            remove_product_operation(admin)
            
        elif choice == '4':
            if admin is None:
                admin = get_admin_credentials()
            update_product_operation(admin)
            
        elif choice == '5':
            if customer is None:
                customer_name = input("Enter Customer Name: ")
                customer = Customer(customer_name)
            print("\n--- Available Products ---")
            customer.viewproduct()
            
        elif choice == '6':
            if customer is None:
                customer_name = input("Enter Customer Name: ")
                customer = Customer(customer_name)
            try:
                pid = int(input("Enter Product ID to Add to Cart: "))
                name = input("Enter Product Name: ")
                price = float(input("Enter Product Price: "))
                quantity = int(input("Enter Product Quantity: "))
                
                product = Product(pid, name, price, quantity)
                customer.AddCart(product)
            except ValueError:
                print("Invalid input! Please enter correct data types.")
            
        elif choice == '7':
            if customer is None:
                customer_name = input("Enter Customer Name: ")
                customer = Customer(customer_name)
            print("\n--- Your Cart ---")
            customer.ViewCart()
            
        elif choice == '8':
            if customer is None:
                customer_name = input("Enter Customer Name: ")
                customer = Customer(customer_name)
            customer.ClearCart()
            print("Cart cleared successfully!")
            
        elif choice == '9':
            print("\nThank you for using Supermarket Management System!")
            break
        else:
            print("Invalid choice! Please enter a number between 1 and 9.")

if __name__ == "__main__":
    main()
    