
# -*- coding: utf-8 -*-
'''
@File    :   8-可变长参数.py
@Author  :   HY 
@Version :   1.0
@Desc    :   None
'''
# def func1(x,y,z):
#     pass
# def func2(x,y,z):
#     func1(x,y,z)
# func2(1,2,3)
"""如果位置参数不止xyz三个参数，而是跟随需求不断变化的位置参数
这样func1变动那随之变动的就是func2，使用函数的目的就是可以复用
因此针对这一情况就有了可变长参数这个概念
"""
'''
@OutPut    :   

'''


# -*- coding: utf-8 -*-
'''
@File    :   8-可变长参数.py
@Author  :   HY 
@Version :   1.0
@Desc    :   None
'''
# def func1(x,y,z,w):
#     print(x,y,z,w)
# def func2(*args):
#     func1(*args)
# func2(1,2,3,4)
'''
@OutPut    :   
1 2 3
'''


# -*- coding: utf-8 -*-
'''
@File    :   8-可变长参数.py
@Author  :   HY 
@Version :   1.0
@Desc    :   None
'''
# def func1(x,y,**kwargs):
#     print(x,y,kwargs)
# func1(x=1,y=2,z=3)
'''
@OutPut    :   
1 2 {'z': 3}
'''


# -*- coding: utf-8 -*-
'''
@File    :   8-可变长参数.py
@Author  :   HY 
@Version :   1.0
@Desc    :   None
'''
def func(x,y,*args,**kwargs):
    print(x,y,args,kwargs)
d={"x":1,"y":2,"e":3,"m":56}
func(**d)

"""分析这个函数的运行过程
1.调用函数func，将12传给xy
2.3传给args通过可变长度位置形参中的*被打包成元组
3.d这个字典首先在实参这里被打散成关键字实参
4.关键字实参传递至函数中，又被**kwargs打包成字典格式
"""
'''
@OutPut    :   
1 2 () {'e': 3, 'm': 56}
'''