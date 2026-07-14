
# -*- coding: utf-8 -*-
'''
@File    :   16-模块查找顺序.py
@Author  :   HY 
@Version :   1.0
@Desc    :   None
'''
import sys

print(sys.path)
'''
@OutPut    :   
输出的内容是在硬盘中查找的顺序
'''



# -*- coding: utf-8 -*-
'''
@File    :   16-模块查找顺序.py
@Author  :   HY 
@Version :   1.0
@Desc    :   None
'''
import sys
print(type(sys.path)) #打印出来的类型是列表类型，那就可以在列表中添加需要找的路径
sys.path.append(r'D:\\Users\\Desktop\\share\\test') # 加上r的意义是防止转义
print(sys.path)
