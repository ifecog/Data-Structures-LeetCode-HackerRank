class Order:
    items = []
    quantities = []
    prices = []
    status = 'open'
    
    def add_item(self, name, quantity, price):
        self.items.append(name)
        self.quantities.append(quantity)
        self.prices.append(price)
        
    def total_price(self):
        total_price = 0
        for i, price in enumerate(self.prices):
            total_price += self.quantities[i] * price
        return total_price
    
    def pay(self, payment_type, security_code):
        if payment_type == 'debit':
            print()







# class User:
#     def __init__(self, username, email, password):
#         self.username = username
#         self._email = email
#         self.__password = password
        
#     @property
#     def email(self):
#         return self._email
    
#     @email.setter
#     def email(self, new_email):
#         if '@' in new_email:
#             self._email = new_email
        
#     # def get_email(self):
#     #     return self._email
    
#     # def set_email(self, new_email):
#     #     self._email = new_email
        
# user1 = User('joe', 'joe@gmail.com', 'Joe123')
# user1.email = 'This is a email'
# print(user1.email)

