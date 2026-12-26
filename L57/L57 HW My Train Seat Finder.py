# MY TRAIN SEAT FINDER
# Binary search works on a SORTED list of train seats.
# -1 means the seat was not found.

def linear_search(seats, target):
    """Check seats one by one."""
    checks = 0

    for i in range(len(seats)):
        checks = checks + 1

        if seats[i] == target:
            return i, checks

    return -1, checks


def report(checks, low, mid, high, seat):
    """Show each step of binary search."""
    print("Check", checks, ": low =", low,
          "mid =", mid, "high =", high,
          "seat =", seat)


def binary_search(seats, target, show=False):
    """Find a train seat using binary search."""

    low = 0
    high = len(seats) - 1
    checks = 0

    while low <= high:

        mid = (low + high) // 2
        checks = checks + 1

        if show:
            report(checks, low, mid, high, seats[mid])

        if seats[mid] == target:
            return mid, checks

        elif seats[mid] < target:
            low = mid + 1

        else:
            high = mid - 1

    return -1, checks


# TRAIN SEATS
seats = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10,
         11, 12, 13, 14, 15, 16, 17, 18, 19, 20]

print("WELCOME TO MY TRAIN SEAT FINDER")
print("--------------------------------")

print("Available seat numbers:", seats)

# Ask passenger for their seat
target = int(input("Enter your train seat number: "))

print()
print("Searching for seat", target)

# Binary search
index, checks = binary_search(seats, target, True)

if index == -1:
    print("Sorry! Seat", target, "does not exist.")
else:
    print("Seat", target, "found!")
    print("Seat position:", index)
    print("Binary search checks:", checks)

# Compare searching methods
print()
print("SEARCH COMPARISON")
print("-----------------")

linear_index, linear_checks = linear_search(seats, target)

print("Linear search checks:", linear_checks)
print("Binary search checks:", checks)

if checks < linear_checks:
    print("Binary search was faster!")

elif checks > linear_checks:
    print("Linear search was faster!")

else:
    print("Both searches took the same number of checks!")

print()
print("Thank you for using My Train Seat Finder!")