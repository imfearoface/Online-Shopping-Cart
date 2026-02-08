class ItemsToPurchase:
    def __init__ (self, item_name: str = "none", item_price: float = 0.00, item_quantity: int = 0):
        self.item_name, self.item_price, self.item_quantity = item_name, item_price, item_quantity
        
    def print_item_cost(self) -> None:
        print(f"{self.item_name} {self.item_quantity} @ ${self.item_price:.0f} = ${self.item_quantity * self.item_price:.0f}")

item1, item2 = ItemsToPurchase("Chocolate Chips", 3, 1), ItemsToPurchase("Bottled Water", 1, 10)
item1.print_item_cost()
item2.print_item_cost()

grand_total = (item1.item_quantity * item1.item_price) + (item2.item_quantity * item2.item_price)
print(f"TOTAL: ${grand_total:.0f}")