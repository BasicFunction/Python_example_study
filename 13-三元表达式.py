
# -*- coding: utf-8 -*-
'''
@File    :   三元表达式.py
@Author  :   HY 
@Version :   1.0
@Desc    :   调用一个函数比较两个参数的大小返回大的值（特殊情况不考虑）
'''
def get_max(a,b):
    if a>b:
        return a
    else:
        return b

print(get_max(10,2))

#这是比较简单的一种形式但是这种形式对于代码来看还是比较冗余
#特点就是比较容易阅读，接下来用三元表达式来写着一段代码看一下
#需要多少行

def get_max(a, b):
    return a if a > b else b  # a==b时返回b，数值正确，简洁高效

print(get_max(10, 2))

# 那什么是三元表达式？
# 三元表达式嵌套规则：结果if 条件1 else 结果2

'''
@OutPut    :   
10
10
'''