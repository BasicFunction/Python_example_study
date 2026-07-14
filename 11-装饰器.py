
# -*- coding: utf-8 -*-
'''
@File    :   11-装饰器.py
@Author  :   HY 
@Version :   1.0
@Desc    :   None
'''
# import time

# str_1="red"
# str_2=3

# def func(group,second):
#     str_1="welcome the game"
#     print(str_1)
#     print(f"所属{group}阵营")
#     print(f"敌方还有{second}秒出击")
#     time.sleep(second)

# #上面的函数是一个原有的代码
# #现在想在这个源代码的基础上计算这个函数的运行时间

# # 第一种方法是修改源代码

# def func1(group,second):
#     start=time.time()
#     str_1="welcome the game"
#     print(str_1)
#     print(f"所属{group}阵营")
#     print(f"敌方还有{second}秒出击")
#     time.sleep(second)
#     end=time.time()
#     print(f"第一种方式的计算时间差{end-start}") #计算当前函数当前和结束的时间差

# #这中是可以的但是我们违背了开放封闭原则，修改了源代码

# func1(str_1,str_2)

# # 第二种方法不修改源代码，在调用函数的之前开始计时结束的是时候再进行时间差的计算
# # 这样的话就会出现一种情况那就是函数是可以复用的函数，所以值得肯定的是函数不是在一个
# # 地方调用的，所以这种方法就会出现使用不灵活的情况
# start=time.time()
# func(str_1,str_2)
# end=time.time()
# print(f"第二种方式的计算时间差{end-start}") #计算当前函数当前和结束的时间差


# # 第三种方法，既然这是一个长时间都需要调用的代码片段，那我们就可以把这部分封装成函数
# # 所以这第三种方法解决了方法二中的代码冗余问题，也没有违反开放封闭原则，同时还增加了新功能
# # 但是被装饰的函数调用方式被改变了
# def wrapper(gr,sec):
#     start=time.time()
#     func(gr,sec) 
#     #这里传输的是固定的参数如果想要传输可变的参数
#     # 那就需要吧外边的这个函数传进来参数，这就涉及到函数传递了，因此上篇文章讲到闭包函数
#     end=time.time()
#     print(f"第三种方式的计算时间差{end-start}") #计算当前函数当前和结束的时间差

# wrapper(str_1,str_2)

'''
@OutPut    :   
welcome the game
所属red阵营
敌方还有3秒出击
第一种方式的计算时间差3.0010180473327637
welcome the game
所属red阵营
敌方还有3秒出击
第二种方式的计算时间差3.001094341278076
welcome the game
所属red阵营
敌方还有3秒出击
第三种方式的计算时间差3.0006649494171143
'''




# -*- coding: utf-8 -*-
'''
@File    :   11-装饰器.py
@Author  :   HY 
@Version :   1.0
@Desc    :   None
'''
# import time

# str_1="red"
# str_2=3

# def func(group,second):
#     str_1="welcome the game"
#     print(str_1)
#     print(f"所属{group}阵营")
#     print(f"敌方还有{second}秒出击")
#     time.sleep(second)

# def func1(argument):
#     print(argument)

# def outer(fun):
#     # fun=func
#     def wrapper_1(*args,**kwargs):
#         start=time.time()
#         fun(*args,**kwargs)
#         end=time.time()
#         print(f"func1时间差{end-start}")

#     return wrapper_1#这里返回出去的是这个函数的内存地址

# func1 = outer(func1)#将返回值返回给res
# func1(str_1)#res承接函数返回值，之后加上括号就是调用这个函数，根据函数的传递这最终调用的fun函数，fun函数又在内部是被赋值的

'''
@OutPut    :   
red
func1时间差0.0010156631469726562
'''


# -*- coding: utf-8 -*-
'''
@File    :   11-装饰器.py
@Author  :   HY 
@Version :   1.0
@Desc    :   None
'''
# 带返回值的装饰器
import time
def phone(num):
    str_1=f"当前电量{num}"
    print(str_1)
    for i in range(num,101):
        time.sleep(0.02)
        print(f"\r当前充电中{'s'*i}{i}%",end="")
    print("电量充满了！")
    return 100



def outer(fun):
    # fun=func
    def wrapper_1(*args,**kwargs):
        start=time.time()
        ret = fun(*args,**kwargs)
        end=time.time()
        print(f"func1时间差{end-start}")
        return ret
    return wrapper_1
phone=outer(phone)


res = phone(20)

print(res)
'''
@OutPut    :   
当前电量20
当前充电中ssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssssss100%电量充满了！
func1时间差1.6426703929901123
100
'''