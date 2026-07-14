
# -*- coding: utf-8 -*-
'''
@File    :   14-递归函数.py
@Author  :   HY 
@Version :   1.0
@Desc    :   None
'''
# def func():
#     print("nihao")
#     func()
# a = 1

# def func1():
#     print("nihao1")
#     func2()

# def func2():
#     global a  # 使用 global 关键字声明变量 a 为全局变量
#     a += 1
#     print("nihao2")
#     if a > 10:
#         print("递归终止，a的值为:", a)
#         return
#     else:
#         print("继续递归，当前a的值为:", a)
#         func1()

# func1()




# -*- coding: utf-8 -*-
'''
@File    :   14-递归函数.py
@Author  :   HY 
@Version :   1.0
@Desc    :   使用递归方法计算1-10的和
'''
# i=10
# def my_sum(i):
#     if  i==0:
#         return 0
#     return i+my_sum(i-1)
# res=my_sum(i)
# print(res)
'''
@OutPut    :   
55
'''



# -*- coding: utf-8 -*-
'''
@File    :   14-递归函数.py
@Author  :   HY 
@Version :   1.0
@Desc    :   全排列s=“abc”这个字符串
'''
# s='abc'
# l=list(s)

# def permutation(l,level):
#     if level == len(l):
#         print(l)
#     for i in range(level,len(l)):
#         l[level],l[i] = l[i], l[level]
#         permutation(l,level+1)
#         l[level],l[i] = l[i], l[level]

# permutation(l,0)

'''
@OutPut    :   
['a', 'b', 'c']
['a', 'c', 'b']
['b', 'a', 'c']
['b', 'c', 'a']
['c', 'b', 'a']
['c', 'a', 'b']
'''
        


# -*- coding: utf-8 -*-
'''
@File    :   14-递归函数.py
@Author  :   HY 
@Version :   1.0
@Desc    :   二分法
利用递归的特性进行二分法的使用后，目的是在l列表中找到我们想找的那个值
'''
l = [-5,-3,-1,-8,0,3,6,8,4,2,1,-4]
l.sort()
def check(num, li):
    # 递归终止条件：列表为空
    if len(li) == 0:
        print("no")  # 添加未找到提示
        return
    
    mid_num = len(li) // 2  # 使用整数除法更规范
    mid = li[mid_num]
    print(li)
    print(mid)
    if num == mid:
        print("yes")
    elif num < mid:
        check(num, li[:mid_num])  # 左半部分（不含中间值）
    else:  # num > mid
        check(num, li[mid_num+1:])  # 右半部分（不含中间值）
num = int(input())     
print(l)
check(num,l)