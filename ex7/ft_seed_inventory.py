def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    if unit == "area":
        print(seed_type.lower().capitalize(), " seeds: ", "covers ", quantity, " square meters")
    elif unit == "grams":
        print(seed_type.lower().capitalize(), " seeds: ", quantity, unit.center(1, ' '), "total")
    else:
        print(seed_type.lower().capitalize(), " seeds: ", quantity, unit.center(1, ' '), "available")
