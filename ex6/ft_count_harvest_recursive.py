def harvest_time(day_until_harvest):
    if day_until_harvest < 1:
        return
    harvest_time(day_until_harvest - 1)
    print(f"Day {day_until_harvest}")


def ft_count_harvest_recursive():
    day_until_harvest = int(input("Days until harvest: "))
    harvest_time(day_until_harvest)
    print("Harvest time!")
