from __future__ import annotations

from datetime import datetime
from enum import Enum


class OrderStatus(Enum):
    PLACED = 1
    PAID = 2
    OUT_FOR_DELIVERY = 3
    DELIVERED = 4
    
class PaymentStatus(Enum):
    PENDING = 1
    COMPLETED = 2
    FAILED = 3

class DeliveryStatus(Enum):
    PENDING = 1
    DISPATCHED = 2
    COMPLETED = 3
    
    
class User:
    def __init__(self, user_id: int, name: str, email: str, phone: str, address: str):
        self.user_id = user_id
        self.name = name
        self.email = email
        self.phone = phone
        self.address = address
    
    def place_order(self, restaurant: Restaurant, items: list[OrderItem]) -> Order:
        return Order(user=self, restaurant=restaurant, items=items)
        

class FoodItem:
    def __init__(self, item_id: int, name: str, price: int, description: str):
        self.item_id = item_id
        self.name = name
        self.price = price
        self.description = description
        

class Menu:
    def __init__(self):
        self.items = []
    
    def add_item(self, food_item: FoodItem):
        self.items.append(food_item)
        
    def get_items(self):
        return self.items
    
    
class Restaurant:
    def __init__(self, restaurant_id: int, name: str, address: str):
        self.restaurant_id = restaurant_id
        self.name = name
        self.address = address
        self.menu = Menu()
        
    def add_to_menu(self, food_item):
        self.menu.add_item(food_item)
        
        
class OrderItem:
    def __init__(self, food_item: FoodItem, qty: int):
        self.food_item = food_item
        self.qty = qty
        
    def get_total_price(self):
        return self.food_item.price * self.qty
    
    
class Payment:
    def __init__(self, amount: float, method: str):
        self.payment_id = f"PAY-{int(datetime.now().timestamp())}"
        self.amount = amount
        self.method = method
        self.status = PaymentStatus.PENDING
        self.timestamp = datetime.now()
        
    def process_payment(self):
        self.status = PaymentStatus.COMPLETED
        return self.status == PaymentStatus.COMPLETED
    

class Delivery:
    def __init__(self, order: Order, delivery_address: str):
        self.delivery_id = f"DEL-{int(datetime.now().timestamp())}"
        self.order = order
        self.delivery_address = delivery_address
        self.status = DeliveryStatus.PENDING
        self.dispatch_time = None
        self.delivery_time = None
        
    def dispatch(self):
        self.status = DeliveryStatus.DISPATCHED
        self.dispatch_time =datetime.now()
        
    def deliver(self):
        self.status = DeliveryStatus.COMPLETED
        self.delivery_time = datetime.now()
        
        
class Order:
    def __init__(self, user: User, restaurant: Restaurant, items: list[OrderItem]):
        self.order_id = f"ORD-{int(datetime.now().timestamp())}"
        self.user = user
        self.restaurant = restaurant
        self.items = items
        self.status = OrderStatus.PLACED
        self.created_at = datetime.now()
        self.payment = None
        self.delivery = None
        
    def calculate_total(self):
        return sum(item.get_total_price() for item in self.items)
    
    def add_payment(self, payment_method: str):
        self.payment = Payment(self.calculate_total(), payment_method)
        success = self.payment.process_payment()
        if success:
            self.status = OrderStatus.PAID
        return success
    
    def start_delivery(self):
        if self.status == OrderStatus.PAID:
            self.delivery = Delivery(self, self.user.address)
            self.delivery.dispatch()
            self.status = OrderStatus.OUT_FOR_DELIVERY
            return True
        return False
    
    def complete_delivery(self):
        if self.delivery and self.status == OrderStatus.OUT_FOR_DELIVERY:
            self.delivery.deliver()
            self.status = OrderStatus.DELIVERED
            return True
        return False
        

    
# Example usage
alice = User(
    user_id=1, 
    name="Alice Smith", 
    email="alice@example.com", 
    phone="555-123-4567", 
    address="123 Main St, Anytown, USA"
)

# Create a restaurant
pizza_place = Restaurant(
    restaurant_id=101,
    name="Pietro's Pizza",
    address="456 Oak Ave, Anytown, USA"
)

# Add items to the restaurant's menu
margherita = FoodItem(
    item_id=1001,
    name="Margherita Pizza",
    price=12,
    description="Classic cheese pizza with tomato sauce and basil"
)

pepperoni = FoodItem(
    item_id=1002,
    name="Pepperoni Pizza",
    price=14,
    description="Pizza topped with pepperoni slices"
)

garlic_bread = FoodItem(
    item_id=1003,
    name="Garlic Bread",
    price=5,
    description="Toasted bread with garlic butter"
)

# Add food items to restaurant menu
pizza_place.add_to_menu(margherita)
pizza_place.add_to_menu(pepperoni)
pizza_place.add_to_menu(garlic_bread)

# Create order items (user selects items and quantities)
order_items = [
    OrderItem(margherita, 1),
    OrderItem(pepperoni, 2),
    OrderItem(garlic_bread, 1)
]

# Place an order
order = alice.place_order(pizza_place, order_items)

# Print order details
print(f"Order ID: {order.order_id}")
print(f"Customer: {order.user.name}")
print(f"Restaurant: {order.restaurant.name}")
print("\nOrdered Items:")

for item in order.items:
    print(f"- {item.qty}x {item.food_item.name} (${item.food_item.price} each)")

print(f"\nTotal Amount: ${order.calculate_total()}")
print(f"Order Status: {order.status.name}")

# Process payment
payment_success = order.add_payment("Credit Card")
print(f"\nPayment Status: {order.payment.status.name}")
print(f"Order Status after payment: {order.status.name}")

# Start delivery
delivery_started = order.start_delivery()
if delivery_started:
    print(f"\nDelivery ID: {order.delivery.delivery_id}")
    print(f"Delivery Status: {order.delivery.status.name}")
    print(f"Order Status after dispatch: {order.status.name}")

# Complete delivery
delivery_completed = order.complete_delivery()
if delivery_completed:
    print(f"\nDelivery completed at: {order.delivery.delivery_time}")
    print(f"Final Order Status: {order.status.name}")
    print(f"Final Delivery Status: {order.delivery.status.name}")