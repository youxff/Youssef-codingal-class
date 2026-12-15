# Quiz Result Searcher (Binary Search)
# Time Complexity: O(log n)

quiz_results = [
    ("Ahmed", 72),
    ("Ali", 85),
    ("Fatima", 91),
    ("Mariam", 78),
    ("Youssef", 95)
]

# Sort alphabetically by name
quiz_results.sort(key=lambda x: x[0])

def binary_search(results, target):
    low = 0
    high = len(results) - 1

    while low <= high:
        mid = (low + high) // 2

        if results[mid][0].lower() == target.lower():
            return results[mid]

        elif results[mid][0].lower() < target.lower():
            low = mid + 1

        else:
            high = mid - 1

    return None

student_name = input("Enter student name: ")

result = binary_search(quiz_results, student_name)

if result:
    print(f"\nStudent: {result[0]}")
    print(f"Quiz Score: {result[1]}")
else:
    print("Student not found.")