def recursion_helper(count: int, days: int) -> int:
    print("Day ", count)
    count += 1
    if count <= days:
        return recursion_helper(count, days)
    return 0


def ft_count_harvest_recursive() -> None:
    days = int(input("Days until harvest: "))
    count = 1
    recursion_helper(count, days)
    print("Harvest time!")


ft_count_harvest_recursive()
