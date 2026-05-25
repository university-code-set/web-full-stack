"""
利用匿名函数完成指定关键字排序
sorted用于给序列排序，也属于高阶函数
"""
info = [
    {'name': '张三', 'age': 24, 'weight': 40},
    {'name': '李四', 'age': 18, 'weight': 55},
    {'name': '王麻子', 'age': 12, 'weight': 60},
]

# 按照name排序
result_name = sorted(info, key=lambda x: x['name'])
print(result_name)


# 按照age排序
result_age = sorted(info, key=lambda x: x['age'])
print(result_age)
