from contextlib import contextmanager


@contextmanager
def my_open(file_path, mode):
    try:
        f = open(file_path, mode)
        yield f
    except Exception as e:
        print(e)
    finally:
        print("执行完毕")
        f.close()


with my_open('a.txt', 'r') as file:
    file.read()

