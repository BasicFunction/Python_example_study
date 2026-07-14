
# -*- coding: utf-8 -*-
'''
@File    :   Check_FileNum.py
@Author  :   HY 
@Version :   1.0
@Desc    :   
看看库里一共有多少文件
依据后缀名称进行查找文件数
'''

import os



print("输入查找的文件路径：")
FilePath = input() # 在对话框中输入需要查找的文件路径
print("输入查找的文件后缀名称：")
str1 = "."+input() # 在对话框中输入需要查找的文件后缀名称
count = 0

for file in os.listdir(FilePath):
    if file.endswith(str1):
        count=count+1

print(f"当前{str1}文件数量：{count}")

'''
@OutPut    :   
.py
当前.py文件数量：11
'''
