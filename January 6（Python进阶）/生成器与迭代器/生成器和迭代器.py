"""
如果一个函数里有yield，那么这个函数就是生成器
生成器每一次只产生一个数据，使用的时候就会生成一个，而不会全部生成
yield不像return那样会一次性返回全部数据
鸡就是一个生成器，鸡蛋就是生成器产生的结果，想要鸡蛋就叫鸡下蛋
"""

# 创建一个生成器，类似列表推导式
obj_generator = (a for a in range(5))
print(next(obj_generator))  # next表示获取生成器的下一个值，next是一个迭代器
print("--" * 10)


# 生成器函数
def generator():
    for i in range(10):
        yield i


result = generator()
print(next(result))
print("--" * 10)
# 获取生成器的所有值
for j in result:
    print(j)


