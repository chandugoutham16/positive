# Function to print positive numbers
def print_positive_numbers(my_list):
    pos_list = []
    for num in my_list:
        if num > 0:
            pos_list.append(num)
    return pos_list

# Input lists
list1 = [12, -7, 5, 64, -14]
list2 = [12, 14, -95, 3]

# Output results
print(f"Input: list1 = {list1} Output: {', '.join(map(str, print_positive_numbers(list1)))}")
print(f"Input: list2 = {list2} Output: {print_positive_numbers(list2)}")