ip_address = input()
#ip_address = '0.0.147.255'
#ip_address = '0.0.-147.255'
#ip_address = '0.0.147.2550'
number_list = ip_address.split('.')
valid = True
for i in range(0, len(number_list)):
    if int(number_list[i]) > 255 or int(number_list[i]) < 0:
        valid = False
        break
if valid:
    print('ДА')
else:
    print('НЕТ')
