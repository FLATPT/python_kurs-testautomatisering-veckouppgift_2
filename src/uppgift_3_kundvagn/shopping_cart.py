
from src.uppgift_3_kundvagn.inventory import Inventory


class CartItem:
    def __init__(self, id, name, price, amount_in_cart):
        self.id = id
        self.name = name
        self.price = price
        self.amount_in_cart = amount_in_cart


class ShoppingCart:
    def __init__(self, inventory: Inventory):
        self.inventory = inventory  # Inventory-objektet som innehåller alla items i inventory
        self.cart_items = {}  # Dictionary: key: id, value: CartItem, har alla items i cart

    def add_inventory_item(self, item, amount): # testa denna
        # Hämtar item från inventory
        if not self.inventory.is_in_stock(item.id, amount):
            print(f"Item {item.name} is out of stock.")
            return False

        # Minskar lagret
        self.inventory.reduce_stock(item.id, amount)

        # Lägger till i kundvagnen
        if item.id in self.cart_items:
            self.cart_items[item.id].amount_in_cart += amount
        else:
            self.cart_items[item.id] = CartItem(
                item.id,
                item.name,
                item.price,
                amount
            )