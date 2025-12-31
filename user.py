import uuid
from account import Account
from order import Order
from stock import Stock
from stock_observer import StockObserver

class User(StockObserver):
    def __init__(self, name: str, initial_cash: float):
        self.user_id = str(uuid.uuid4()) 
        # Generates a random UUID (most common for general use)
        self.name = name
        self.account = Account(initial_cash)

    def get_user_id(self) -> str:
        return self.user_id
    
    def get_name(self) -> str:
        return self.name
    
    def get_account(self) -> Account:
        return self.account
    
    def update(self, stock: Stock) -> None:
        print(f"Notification for {self.name} Stock {stock.get_symbol()} | Price updated to {stock.get_price():.2f}")

    def order_status_update(self, order: 'Order') -> None:
        print(f"Order Notification for {self.name} | Order {order.get_order_id()} for {order.get_stock().get_symbol()} is now {order.get_status().value}")


# 'Order' is in quotes because Order is not available at runtime at the moment
# this function is defined, and putting it in quotes prevents Python from
# trying (and failing) to resolve it immediately.
# Because at runtime, Python normally evaluates annotations immediately.
# If Order hasn’t been imported yet (or importing it would cause a circular import), this would raise:
# NameError: name 'Order' is not defined
# Putting it in quotes turns it into a forward reference