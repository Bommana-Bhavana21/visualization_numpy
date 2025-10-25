class Product:
    def __init__(self,id,name,price):
        self.id=id
        self.name=name
        self.price=price

# obj=Product(1,"Vivo",25000)
# print(obj.name) # Vivo 

class Store:
    def __init__(self):
        self.products=[
            Product(1,"Vivo",25000),
            Product(2,"Samsung",30000),
            Product(3,"Laptop",65000),
            Product(4,"Smart Watch",4000)
        ]
   
        self.cart=[]
    def view_products(self):
        for prod in self.products:
            print(f"{prod.id}. {prod.name} - {prod.price}")
    
    def add_products(self):
        id_input=int(input("Enter id to add: "))
        for prod in self.products:
            if (id_input==prod.id):
                self.cart.append(prod)
                print("Item added into cart successfull!")
                return  # not to get nxt print stat. when existed id gave
        print("Item not found")
    def view_cart(self):
        if (len(self.cart)==0):
            print("Your cart is empty")
            return  # not to get '0' when cart has no items
        total=0
        for prod in self.cart:
            total+=prod.price
            print(f"{prod.id}. {prod.name} - {prod.price}")
        print("Total cost: ",total)
    def remove_product(self):
        prod_id=int(input("Enter product id to remove: "))
        for prod in self.cart:
            if(prod_id==prod.id):
                self.cart.remove(prod)
                print("Product deleted successfully!")
                return
        print("Item not found to remove")

    def checkout(self):
        print("Your order is placed successfully!")
        self.cart.clear() # to remove cart after placed order
    def run(self):
        while True:
            print("1) view products")
            print("2) add product")
            print("3) view cart")
            print("4) remove product")
            print("5) checkout")
            print("6) Exit") 
            choice=int(input("Choose one option: "))
            if choice==1:
                self.view_products()
            elif choice==2:
                self.add_products()
            elif choice==3:
                self.view_cart()
            elif choice==4:
                self.remove_product()
            elif choice==5:
                self.checkout()
            elif choice==6:
                print("Thanks for visiting!!")
                break
                
        print("Invalid option")    
obj=Store()
obj.run()

# obj.view_products() 
# obj.view_cart()   # no o/p, cause empty cart
# obj.add_products()
# obj.add_products()
# obj.view_cart()
# obj.remove_product()
# obj.checkout()
# obj.view_cart()