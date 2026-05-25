"""
当一个类存在enter和exit方法时，这个类就是一个上下文管理器
enter叫做上文
exit叫做下文
当一个类是上下文管理器时，可以不用实例化对象，可以用with直接使用
"""


class Open:
    def __init__(self, file_path, mode):
        self.file_path = file_path
        self.mode = mode

    def __enter__(self):
        print("进入上文")
        self.file = open(self.file_path, self.mode)
        return self.file

    def __exit__(self, exc_type, exc_val, exc_tb):
        print("进入下文")
        self.file.close()
        print(exc_type, exc_val, exc_tb)
        return True

    def __str__(self):
        return "这是一个上下文管理器"


with Open('a.txt', 'r') as f:
    f.read()
