"""
qq邮箱 @qq.com
网易邮箱 @163.com或@126.com
谷歌邮箱 @gmail.com
新浪邮箱 @sina.com
微软邮箱 @hotmail.com
苹果邮箱 @icloud.com
"""
import re

email = '_1834763300@qq.com'
result = re.match(r'\w{1,20}@(qq|163|126|gmail|sina|hotmail|icould).com', email).group()  # |代表或
print(result)

