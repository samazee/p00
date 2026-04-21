
def harvest_recur(days, day):
    if day > days:
        print("Harvest time!")
    else:
        print("Day ", day)
        harvest_recur(days, day + 1)


def ft_count_harvest_recursive():
    days = int(input("Days until harvest: "))
    harvest_recur(days, 1)
