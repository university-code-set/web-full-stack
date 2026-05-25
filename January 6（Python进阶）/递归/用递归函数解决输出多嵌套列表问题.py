# 对于输出以下的列表，可以用递归函数来解决

nest_list = [1, [2, 4, [1, 4]], [2, 5, 6, [1, 2, 3, 4]], 7, [0, 10, 6]]


def output(data, new_list):
    for i in data:
        if isinstance(i, list):  # 如果这个元素是list类型，那么递归
            output(i, new_list)
        else:
            new_list.append(i)

    return new_list


result = output(nest_list, [])
print(result)
