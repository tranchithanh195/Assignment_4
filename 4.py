def calculate_sum(numbers):
    total = 0
    for num in numbers:
        total += num
    return total

user_list = []
print("Enter integers to sum (press Enter without typing to finish):")

while True:
    entry = input("> ")
    if entry == "":
        break
    user_list.append(int(entry))

result = calculate_sum(user_list)

print(f"The list you created: {user_list}")
print(f"The sum of all numbers in the list is: {result}")