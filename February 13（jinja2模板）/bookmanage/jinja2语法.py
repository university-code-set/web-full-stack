import jinja2

string = '姓名：{{name}}， 年龄{{age}}'

# 创建模板对象
temp = jinja2.Template(string)
info = {
    'name': '先杀我队友',
    'age': 18
}
# 渲染字符串
result = temp.render(info)

print(result)
