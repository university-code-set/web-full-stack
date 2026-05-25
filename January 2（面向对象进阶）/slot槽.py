class Book:
    # 如果对象使用了slot槽中没有的属性，那么会报错
    __slots__ = ['name', 'price']


book = Book()
print(book.__dict__)  # 代码报错，因为slot槽中没有‘__dict__’字段
