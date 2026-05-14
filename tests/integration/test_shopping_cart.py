import pytest
from src.uppgift_3_kundvagn.shopping_cart import ShoppingCart
from src.uppgift_3_kundvagn.inventory import Inventory, InventoryItem

pytestmark = pytest.mark.integration  # Markera alla test i denna fil som integrationstester

@pytest.fixture
def inventory_and_cart():
    inventory = Inventory()
    cart = ShoppingCart(inventory) # Skapar en shopping cart som tar inventory som argument, så att den kolla upp stock tillgång och uppdaterar lagret i inventory
    return inventory, cart


# Testar att man inte kan lägga till saker som inte finns på lager
def test_add_inventory_item_out_of_stock_to_shopping_cart(inventory_and_cart):
    # Skapa inventory och shopping cart
    inventory, cart = inventory_and_cart # Använder fixture för att skapa inventory och shopping cart

    # Lägg till en item i inventory
    item = InventoryItem(1, "Test Item 1", 5.0, 2)
    inventory.add_item(item)

    # Försök lägga till en item i kundvagnen som inte finns i inventory
    result = cart.add_inventory_item(item, 5)

    # Kontrollera att item inte har lagts till i kundvagnen
    assert result is False
    assert item.id not in cart.cart_items

    # Kontrollera att item inte längre är i lager för det begärda antalet
    assert not inventory.is_in_stock(1, 5)  # Försöker lägga till fler items i vagnen än det som finns kvar i lager



def test_add_inventory_item_to_cart(inventory_and_cart):
    # Skapa inventory och shopping cart
    inventory, cart = inventory_and_cart

    # Lägg till en item i inventory
    item = InventoryItem(1, "Test Item 2", 10.0, 5)
    inventory.add_item(item)

    # Lägg till item i kundvagnen
    result = cart.add_inventory_item(item, 2)

    # Kontrollera att item har lagts till i kundvagnen
    assert result is not False
    assert item.id in cart.cart_items
    assert cart.cart_items[1].amount_in_cart == 2

    # Kontrollera att lagret i inventory har minskat
    assert inventory.get_item(1).amount_in_stock == 3




