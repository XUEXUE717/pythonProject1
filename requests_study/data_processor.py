import csv
import pandas as pd

read = pd.read_csv('nba.csv',sep=",",header=0,encoding='gbk',names=['Name','Team','Number','Position','Age','Height','Weight','College','Salary'
])
print(type(read))

#清除空值-dropna()
#axis 默认为0，表示遇到空值删除整行，axis=1表示删除整列
#how 默认为“any”，表示有一个空值就去掉，how=“all”一行或者一列为空才去掉一整行或者列
#thresh 设置需要多少个非空数据才可以保留下来
#subset 设置想要检查点列，如果是多个列，可以使用列名的list作为参数
#inplace 如果设置True 将计算得到点值直接覆盖并返回None,修改源数据
read.dropna(axis=0,how='any',inplace=True)
print(read.to_string())

#print(read["Name"])
data_age = read[read['Age'] > 35]#筛选表格年龄大于35岁的
print(data_age.to_string())
data_age.to_csv("data_gt_35.csv",index=False)#写入csv文件，index表示不把索引（行号）写入
