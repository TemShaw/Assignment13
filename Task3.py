file_path = input()
#file_path = 'C:\Windows\System32\calc.exe'
name_list = file_path.split('\\')
for i in range(0, len(name_list)):
    print(name_list[i])