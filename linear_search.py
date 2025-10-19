def linear_search(data_list, target):
    """Searches for the target element and returns its index, or -1 if not found."""
    for index, element in enumerate(data_list):
        if element == target:
            return index  # Found the target!
    return -1 # Target not found

# --- Example Usage ---
shopping_list = ["apple", "banana", "milk", "cheese"]
target1 = "milk"
target2 = "bread"

idx1 = linear_search(shopping_list, target1)
idx2 = linear_search(shopping_list, target2)

print(f"'{target1}' found at index: {idx1}") # Output: 2
print(f"'{target2}' found at index: {idx2}") # Output: -1
