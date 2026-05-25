"""
累计可迭代对象里的结果
reduce(function, list, initial)
如果传入第三个参数，那么这个参数将与可迭代对象的第一个元素计算
"""
from functools import reduce

# 计算列表中的总和
list1 = [1, 2, 3, 4]

result = reduce(lambda x, y: x+y, list1)
print(result)
