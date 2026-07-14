
# -*- coding: utf-8 -*-
'''
@File    :   模块.py
@Author  :   HY 
@Version :   1.0
@Desc    :   None
'''

import default
res = default.func2(8,9)
print(res)
del default # 这里人为进行回收
default.func2(2,5) # 这里会报错
