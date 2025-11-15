
class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price


class CartItem:
    def __init__(self, product, quantity):
        self.product = product
        self.quantity = quantity
    
    def item_total(self):
        return self.product.price * self.quantity


product1 = Product("T-Shirt", 500)
product2 = Product("Jeans", 1200)
product3 = Product("Shoes", 2000)

item1 = CartItem(product1, 2)  
item2 = CartItem(product2, 1)  
item3 = CartItem(product3, 1)  


total1 = item1.item_total()
total2 = item2.item_total()
total3 = item3.item_total()


final_total = total1 + total2 + total3

#  billing
print("=== SHOPPING CART ===")
print(f"1. {item1.product.name}: {item1.quantity} x Rs.{item1.product.price} = Rs.{total1}")
print(f"2. {item2.product.name}: {item2.quantity} x Rs.{item2.product.price} = Rs.{total2}")
print(f"3. {item3.product.name}: {item3.quantity} x Rs.{item3.product.price} = Rs.{total3}")
print("=====================")
print(f"TOTAL: Rs.{final_total}")