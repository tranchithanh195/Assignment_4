def get_even_numbers(numbers):
    even_list = []
    for num in numbers:
        if num % 2 == 0:
            even_list.append(num)
    return even_list

original_list = []
print("Enter integers for the list (press Enter without typing to finish):")

while True:
    entry = input("> ")
    if entry == "":
        break
    original_list.append(int(entry))

filtered_list = get_even_numbers(original_list)

print(f"\nOriginal list: {original_list}")
print(f"List with uneven numbers removed: {filtered_list}")