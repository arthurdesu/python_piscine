def ft_count_harvest_iterative():
    day_until_harvest = int(input("Days until harvest: "))
    for day in range(1, day_until_harvest + 1):
        print(f"Day {day}")
    print("Harvest time!")
