def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    if unit == "area":
        print(fr"{seed_type.lower().capitalize()} seeds: "
              fr"covers {quantity} square meters")
    elif unit == "grams":
        print(fr"{seed_type.lower().capitalize()} seeds: "
              fr"{quantity} grams total")
    elif unit == "packets":
        print(fr"{seed_type.lower().capitalize()} seeds: "
              fr"{quantity} packets available")
    else:
        print("Unknown unit type")
