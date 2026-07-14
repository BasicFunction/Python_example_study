
# -*- coding: utf-8 -*-
'''
@File    :   12-语法糖.py
@Author  :   HY 
@Version :   1.0
@Desc    :   None
'''
# import time

# def outer(fun):
#     # fun=func
#     def wrapper_1(*args,**kwargs):
#         start=time.time()
#         ret = fun(*args,**kwargs)
#         end=time.time()
#         print(f"func1时间差{end-start}")
#         return ret
#     return wrapper_1


# @outer
# def phone(num):
#     str_1=f"当前电量{num}"
#     print(str_1)
#     for i in range(num,101):
#         time.sleep(0.02)
#         print(f"\r当前充电中{'s'*i}{i}%",end="")
#     print("电量充满了！")
#     return 100

# phone(20)
'''
@OutPut    :   
当前电量20
当前充电中ssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssss100%电量充满了！
func1时间差1.6464688777923584
'''


# -*- coding: utf-8 -*-
'''
@File    :   12-语法糖.py
@Author  :   HY 
@Version :   1.0
@Desc    :   None
'''

import time

def outer(fun):
    def wrapper_1(*args,**kwargs):
        start=time.time()
        ret = fun(*args,**kwargs)
        end=time.time()
        print(f"func1时间差{end-start}")
        return ret
    return wrapper_1

@outer
def phone(num):
    """这是函数的解释"""
    str_1=f"当前电量{num}"
    print(str_1)
    for i in range(num,101):
        time.sleep(0.02)
        print(f"\r当前充电中{'s'*i}{i}%",end="")
    print("电量充满了！")
    return 100

phone(20)
phone.__doc__= """这是函数的解释"""
res =phone.__doc__
print(res)
'''
@OutPut    :   
当前电量20
当前充电中ssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssss100%电量充满了！
func1时间差1.6479463577270508
这是函数的解释
'''


# -*- coding: utf-8 -*-
'''
@File    :   12-语法糖.py
@Author  :   HY 
@Version :   1.0
@Desc    :   None
'''

from functools import wraps
import time

def outer(fun):
    @wraps(fun)
    def wrapper_1(*args,**kwargs):
        start=time.time()
        ret = fun(*args,**kwargs)
        end=time.time()
        print(f"func1时间差{end-start}")
        return ret
    return wrapper_1

@outer
def phone(num):
    """这是函数的解释"""
    str_1=f"当前电量{num}"
    print(str_1)
    for i in range(num,101):
        time.sleep(0.02)
        print(f"\r当前充电中{'s'*i}{i}%",end="")
    print("电量充满了！")
    return 100

phone(20)
print(phone.__doc__)
'''
@OutPut    :   
当前电量20
当前充电中ssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssss100%电量充满了！
func1时间差1.6637046337127686
这是函数的解释
'''