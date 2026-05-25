"""
用于映射可迭代对象
map(function, list)
"""

list1 = [1, 2, 3, 4, 5]

# 将列表里的各位数字变成字符串
result = map(lambda x: str(x), list1)
print(list(result))
