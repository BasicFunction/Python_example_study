
# -*- coding: utf-8 -*-
'''
@File    :   15-匿名函数.py
@Author  :   HY 
@Version :   1.0
@Desc    :   None
'''
def func():
    """这里是函数的用途说明"""
    print("hello")

func()

def func1(name:str="xm",age :int =13) ->int: 
    # 类型提示词
    # 如果添加了类型提示词就不能把默认值卸载参数名后面，要写在类型后面
    # 如果想看此函数是否有类型提示可以使用函数名.__annotations__
    print(name,age)
    return 12

func1()
print(func1.__annotations__)

'''
@OutPut    :   
hello
xm 13
{'name': <class 'str'>, 'age': <class 'int'>, 'return': <class 'int'>}
'''