class InventoryItem:
    def __init__(self, id, name, price, amount_in_stock):
        self.id = id
        self.name = name
        self.price = price
        self.amount_in_stock = amount_in_stock


class Inventory:
    def __init__(self):
        self.items = {} # Dictionary: key: id, value: InventoryItem, har alla items i inventory

    def add_item(self, item):
        self.items[item.id] = item  # Lägger till item i inventory, key är id och value är item

    def get_item(self, item):
        return self.items.get(item)  # Returnerar item med det specifika id:t, eller None om det inte finns


    def is_in_stock(self, item, amount):
        item = self.get_item(item)
        return item is not None and item.amount_in_stock >= amount


    def reduce_stock(self, item, amount):
        if self.is_in_stock(item, amount):
            self.items[item].amount_in_stock -= amount
            return True
        return False



