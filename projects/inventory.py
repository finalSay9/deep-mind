print("=" * 42)
print("\n       INVENTORY MANGEMENT SYSTEM")
print("=" * 42)



add_cart = []




transactions = [
    {"id": "T001", "sku": "PEN", "type": "OUT", "qty": 4},
    {"id": "T002", "sku": "BOOK", "type": "OUT", "qty": 3},
    {"id": "T003", "sku": "PEN", "type": "IN", "qty": 10},
    {"id": "T004", "sku": "BAG", "type": "OUT", "qty": 2},

    {"id": "T005", "sku": "BOOK", "type": "OUT", "qty": 8},
    {"id": "T006", "sku": "ERASER", "type": "IN", "qty": 12},

    {"id": "T007", "sku": "PEN", "type": "OUT", "qty": 5},
    {"id": "T008", "sku": "BAG", "type": "IN", "qty": 4},
    {"id": "T009", "sku": "PEN", "type": "OUT", "qty": 0},

    {"id": "T010", "sku": "BOOK", "type": "IN", "qty": 5},
    {"id": "T011", "sku": "PEN", "type": "OUT", "qty": 30},

    {"id": "T012", "sku": "PEN", "type": "OUT", "qty": 2},
    {"id": "T013", "sku": "BOOK", "type": "OUT", "qty": 4},
    {"id": "T014", "sku": "BAG", "type": "OUT", "qty": 1},

    {"id": "T015", "sku": "PEN", "type": "IN", "qty": 3},
    {"id": "T003", "sku": "PEN", "type": "OUT", "qty": 1}
]


def order_product(quantity):

    for trans in transactions:
        if trans['type'] == "OUT" and  quantity < trans["qty"]:
            print(f"you have")

