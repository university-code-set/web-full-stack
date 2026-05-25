import re
"""
^ 匹配字符开头
$ 匹配字符结尾
"""


# ^ 匹配字符开头
# result1 = re.match('^p', 'python').group()  # 匹配是否以p开头，是则返回p，否则报错
# print(result1)
# result2 = re.match('^\d.*', '123\n').group()  # 匹配开头数字，然后再匹配后面除\n外的全部字符
# print(result2)


# $ 匹配字符结尾
# result1 = re.match('.*\d$', 'afasgr123').group()  # 匹配是否以数字结尾
# print(result1)


