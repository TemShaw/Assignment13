#numbers_str = '5 5 5 1 1 11 55 16 19 16 111 112'
numbers_str = input()
numbers_lst = numbers_str.split(' ')
pairs = 0
cycle_length = len(numbers_lst)
for i in range(0, cycle_length):
    repeats = numbers_lst.count(numbers_lst[i])
    for j in range(1, repeats):
        numbers_lst.remove(numbers_lst[i])
    cycle_length -= repeats
    pairs += repeats // 2
    if cycle_length == 0:
        break
print(pairs)