
# -*- coding: utf-8 -*-
'''
@File    :   default.py
@Author  :   HY 
@Version :   1.0
@Desc    :   
本模块名为default
'''
def func1():
    print("func1")

def func2(x,y):
    print("func2")
    return x+y

m=3
n=2
print("导入成功")

if __name__=="__main__":
    func1()
    res=func2(5,6)
    print(res)
'''
@OutPut    :   
导入成功
func1
func2
11
'''