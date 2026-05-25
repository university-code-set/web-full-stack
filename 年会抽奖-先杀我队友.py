import random


# 奖项数量
rewords_count = {
    1: 3,
    2: 6,
    3: 30
}

# 具体奖项
REWORDS = {
    1: '泰国5日游+手术费报销',
    2: 'iPhone14手机',
    3: '三斤苹果'
}

staffs = [staff for staff in range(1, 301)]  # 员工对应的编号

results = []  # 获得奖项的员工

for count in range(3, 0, -1):  # 三次抽奖，3 2 1
    while rewords_count[count]:
        staff = random.choice(staffs)  # 随机取出一个员工
        rewords_count[count] -= 1
        results.append({staff: count})
        staffs.remove(staff)

for result in results:
    print(f'恭喜编号为{list(result.keys())[0]}的员工获得奖项：{REWORDS[list(result.values())[0]]}')
