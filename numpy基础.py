import numpy  # pip install numpy

# arr = numpy.array([[1, 2, 3], [4, 5, 6]])  # 二维数组
# print(arr)

# arr = numpy.arange(8)  # 类似range
# print(arr)

# arr = numpy.zeros(4)  # 创建一个全为0长度为4的数组
# print(arr)

# arr = numpy.ones(4)  # 创建一个全为1的数组
# print(arr)

# arr = numpy.empty(4)  # 创建一个空数组，值随机
# print(arr)

# linspace(起始值, 结束值, 数值总数)
# 其中的值在指定的间隔内线性排列
# arr = numpy.linspace(0, 10, num=5)
# print(arr)  # [ 0.   2.5  5.   7.5 10. ]

# numpy.concatenate((arr1, arr2))
# 拼接两个数组，返回一个拼接后的数组
# arr1 = numpy.array([1, 2, 3])
# arr2 = numpy.array([4, 5, 6])
# result = numpy.concatenate((arr1, arr2))
# print(result)


# arr = numpy.array([[[0, 1, 2, 3], [4, 5, 6, 7]], [[0, 1, 2, 3], [4, 5, 6, 7]], [[0, 1, 2, 3], [4, 5, 6, 7]]])
# print(arr.ndim)  # 返回数组的维度
# print(arr.size)  # 返回数组元素的总数
# print(arr.shape)  # 返回数组形状
# print(len(arr))  # 返回列表的长度

# 数组名.reshape(shape)
# 重塑数组形状
# arr = numpy.array(numpy.arange(6))
# result = arr.reshape(3, 2)  # 将一维数组转换成3行2列的数组


# arr 要重塑的数组。
# newshape 你想要的新形状。您可以指定一个整数或一个整数元组。如果您指定一个整数，则结果将是该长度的数组。形状应与原始形状兼容。
# order：
#   C意味着使用类似C的索引顺序读取/写入元素，F意味着使用类似 Fortran 的索引顺序读取A /写入元素，
#   意味着如果 a 在内存中是 Fortran 连续的，则以类似 Fortran 的索引顺序读取/写入元素，
# arr = numpy.array(numpy.arange(6))
# result = numpy.reshape(arr, newshape=(3, 2), order='C')
# print(result)


# a = numpy.array([1, 2, 3, 4, 5, 6])
# a2 = a[numpy.newaxis, :]  # 将一个一维数组转换成二维数组
# print(a2)
# print(a2.shape)

# 数组的切片
# 数组名[Python切片语法、逻辑表达式]
# 逻辑表达式之间要用 & |，不能用Python中的and or，并且运算符两侧的表达式要用()包含
# 例如：arr[(arr < 7) & (arr != 1)] 表示截取数组中小于7且不等于1的元素
# arr = numpy.array([[1, 2, 3, 5], [5, 6, 7, 8], [9, 10, 11, 12]])
# print(arr[0][0:3])  # Python切片操作
# print(arr[arr < 5])  # 返回数组中小于5的元素
# print(arr[arr >= 5])  # 返回数组中大于等于5的元素
# print(arr[(arr < 7) & (arr != 1)])  # 返回数组中小于7且不等于1的元素
# print(arr > 5)  # 添加条件返回一个布尔矩阵（大于5的元素全为True，其余False）

# numpy.nonzero()
# 返回数组元素的索引
# arr1 = numpy.array([[1, 2, 3, 5], [5, 6, 7, 8], [9, 10, 11, 12]])
# arr2 = numpy.nonzero(arr1 < 5)  # 返回一个元组，长度为2，第一个元组表示找到这些值的行索引，第二个元组表示找到这些值的列索引。
# print(arr2[0], arr2[1])
# # 打印元素对应的坐标
# list_of_coordinates = list(zip(arr2[0], arr2[1]))
# for coord in list_of_coordinates:
#     print(coord)
# print(arr1[arr2])  # 打印数组元素

# numpy.vstack((a1, a2))
# 垂直堆叠矩阵
# a1 = numpy.array([[1, 1], [2, 2]])
# a2 = numpy.array([[3, 3], [4, 4]])
# a3 = numpy.vstack((a1, a2))
# print(a3)

# numpy.hstack((a1, a2))
# 水平堆叠矩阵
# a1 = numpy.array([[1, 1], [2, 2]])
# a2 = numpy.array([[3, 3], [4, 4]])
# a3 = numpy.hstack((a1, a2))
# print(a3)

# numpy.unique(arr)
# 为数组去重
# return_index=True 表示获取 NumPy 数组中唯一值的索引（数组中唯一值的第一个索引位置的数组）
# arr = numpy.array([11, 11, 12, 13, 14, 15, 16, 17, 12, 13, 11, 14, 18, 19, 20])
# print(numpy.unique(arr))  # [11 12 13 14 15 16 17 18 19 20]
# print(numpy.unique(arr, return_index=True)[1])  # [ 0  2  3  4  5  6  7 12 13 14]

# numpy.flip(arr)
# 反转数组
# arr = numpy.arange(6)
# print(numpy.flip(arr))

# 将多维数组变为一维数组
# arr.flatten()
# 用该方法会得到一个新对象，当操作这个新对象的时候，不会影响到原来的数组
# arr = numpy.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])
# new_arr = arr.flatten()
# print(new_arr)
# new_arr[0] = 100
# print(arr)

# 将多维数组变为一维数组
# arr.ravel()
# 用该方法会得到一个新对象，当操作这个新对象的时候，会影响到原来的数组
# arr = numpy.array([[1, 2, 3, 4], [5, 6, 7, 8], [9, 10, 11, 12]])
# new_arr = arr.ravel()
# print(new_arr)
# new_arr[5] = 100
# print(arr)
