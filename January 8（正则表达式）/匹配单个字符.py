import re
r"""
单个字符匹配规则（每个规则都只能匹配一个字符）：
.  匹配除了\n以外的任意一个字符
[]  列举符 里面写列举的字符
\d 匹配数字，即0-9  
\D 匹配非数字外的所有字符 
\s 匹配空白，即空格和tab
\S 匹配非空白
\w 匹配非特殊字符，即a-z，A-Z，0-9，_，汉字
\W 匹配特殊字符，即非字母 非数字 非汉字
"""
# re.match  从头开始匹配，不能跳过任何一个字符
# result = re.match('你', '你好呀')  # 在文本里面匹配“你”这个字
# print(result.group())  # 若没有匹配到该字符，则报错


# .  匹配除了\n以外的任意一个字符
# result1 = re.match('.', '你好呀').group()
# print(result1)  # 输出 你
# result2 = re.match('...', '你好呀').group()
# print(result2)  # 输出 你好呀
# result3 = re.match('.', '\n你好呀').group()
# print(result3)  # 代码报错，因为不能匹配\n


# []  列举符 里面写列举的字符
# result1 = re.match('[a-zA-Z]', 'hello python').group()  # 匹配所有的英文字母
# print(result1)
# result2 = re.match('[0-9]', '1y3').group()  # 匹配0-9的数字
# print(result2)
# result3 = re.match('[0-35-9]', '3r').group()  # 匹配0-3和5-9的数字
# print(result3)

# \d 匹配数字，即0-9
# \D 匹配非数字外的所有字符
# result1 = re.match('你\d', '你7').group()  # 匹配“你”后面的一个数字
# print(result1)
# result2 = re.match('你\D好', '你\n好').group()  # \n也能匹配到
# print(result2)
# result3 = re.match('你\D好', '你7好').group()  # 代码报错，因为7是数字，而\D只能匹配非数字
# print(result3)


# \w 匹配非特殊字符，即a-z，A-Z，0-9，_，汉字
# \W 匹配特殊字符，即非字母 非数字 非汉字
# result1 = re.match('你\w', '你好').group()  # 匹配”你“后面的一个非特殊字符
# print(result1)  # 输出 你好
# result2 = re.match('你\w', '你7').group()
# print(result2)  # 输出 你7
# result3 = re.match('你\w', '你_').group()
# print(result3)  # 输出 你_
# result4 = re.match('你\W', '你_').group()  # 代码报错，因为\W只能匹配特殊字符
# print(result4)





