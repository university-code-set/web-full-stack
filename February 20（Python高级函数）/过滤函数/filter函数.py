"""
获取符合表达式的数据
filter(function, list)
"""

list1 = [1, 2, 3, 4, 5]

# 获取列表里的偶数
result = filter(lambda x: x % 2 == 0, list1)
print(list(result))
