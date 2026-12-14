# Three algorithms, one problem
# Problem: A runner runs more laps each day.
# Day 1 = 1 lap, Day 2 = 2 laps, ..., Day n = n laps.
# Total laps = 1 + 2 + ... + n

def fast_tracker(n):
    """Use a formula to find total laps instantly."""
    total_laps = n * (n + 1) // 2
    steps = 1
    return total_laps, steps


def daily_tracker(n):
    """Add each day's laps one by one."""
    total_laps = 0
    steps = 0

    for day in range(1, n + 1):
        total_laps += day
        steps += 1

    return total_laps, steps


def lap_by_lap_tracker(n):
    """Count every lap individually."""
    total_laps = 0
    steps = 0

    for day in range(1, n + 1):
        for lap in range(day):
            total_laps += 1
            steps += 1

    return total_laps, steps


days = int(input("Enter the number of training days: "))

print("\nRUNNING LAP TRACKER")
print("-------------------")

total, steps = fast_tracker(days)
print("Fast Formula  -> Laps:", total, "| Steps:", steps)

total, steps = daily_tracker(days)
print("Daily Add     -> Laps:", total, "| Steps:", steps)

total, steps = lap_by_lap_tracker(days)
print("Lap-by-Lap    -> Laps:", total, "| Steps:", steps)

print("\nAll methods give the same total laps.")
print("The difference is how much work each method does.")