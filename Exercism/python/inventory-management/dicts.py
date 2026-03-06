"""Functions to keep track and alter inventory."""


def create_inventory(items: list[str]) -> dict[str, int]:
    dict_items = dict()
    for item in items:
        dict_items[item] = dict_items.get(item, 0) + 1

    return dict_items


def add_items(inventory: dict[str, int], items: list[str]) -> dict[str, int]:
    for item in items:
        inventory[item] = inventory.get(item, 0) + 1

    return inventory


def decrement_items(inventory: dict[str, int], items: list[str]) -> dict[str, int]:
    for item in items:
        if inventory.get(item):
            inventory[item] -= 1 if inventory[item] > 0 else inventory[item]

    return inventory


def remove_item(inventory: dict[str, int], item: str) -> dict[str, int]:
    inventory.pop(item, None)
    return inventory


def list_inventory(inventory: dict[str, int]) -> list[tuple[str, int]]:
    output_inventory = [(k, v) for k, v in inventory.items() if inventory[k] > 0]
    return output_inventory