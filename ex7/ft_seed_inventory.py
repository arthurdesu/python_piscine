def ft_seed_inventory(seed_type: str, quantity: int, unit: str) -> None:
    if "packets" == unit:
        print(f"{seed_type.capitalize()} seeds: {quantity} {unit} available")
    elif "grams" == unit:
        print(f"{seed_type.capitalize()} seeds: {quantity} {unit} total")
    elif "area" == unit:
        print(f"{seed_type.capitalize()} seeds: covers {quantity} square meters")
    else:
        print("Unknown unit type")
