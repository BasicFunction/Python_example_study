str1 = input() #本金
str2 = input() #利率
str3 = input() #月份


str1=float(str1)
str2=float(str2)
str3=int(str3)

print(str1)
print(str2)
print(str3)

for i in range(str3):
    str1=str1+(str1*str2)
    print(str1)