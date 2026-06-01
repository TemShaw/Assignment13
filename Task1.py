numbers = [2, 6, 3, 14, 10, 4, 11, 16, 12, 5, 4, 16, 1, 0, 8, 16, 10, 10, 8, 5, 1, 11, 10, 10, 12, 0, 0, 6, 14, 8, 2, 12, 14, 5, 6, 12, 1, 2, 10, 14, 9, 1, 15, 1, 2, 14, 16, 6, 7, 5]
list_length = len(numbers)
list_last_entry = numbers[list_length-1]
count_5 = numbers.count(5)
count_17 = numbers.count(17)
if (count_5 > 0) and (count_17 > 0):
    are_5_17_present = 'YES'
else:
    are_5_17_present = 'NO'

print(list_length)
print(list_last_entry)
print(numbers[::-1])
print(are_5_17_present)
del numbers[list_length-1]
del numbers[0]
print(numbers)