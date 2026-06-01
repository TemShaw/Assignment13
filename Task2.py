list_output = []
natural_n = int(input())
for i in range(0, natural_n):
    string_holder = input()
    list_output += list(string_holder)

#the task description does not mention whether spaces(' ') count as symbols, so I work under the assumption they do,
# but if they do NOT, the following code needs to be inserted here to filter them out:

#while True:
#    count_spaces = list_output.count(' ')
#    if count_spaces > 0:
#        list_output.remove(' ')
#    else:
#       break

print(list_output)