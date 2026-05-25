"""
定义异步任务函数
celery -A tasks（任务模块，不用后缀名） worker -l INFO
报错：ValueError: not enough values to unpack (expected 3, got 0)
解决：pip install eventlet
执行命令改成：celery -A tasks（任务模块，不用后缀名） worker -l INFO -P eventlet
"""
from celery import Celery


app = Celery('task_list', backend='redis://127.0.0.1:6379/1', broker='redis://127.0.0.1:6379/2')


@app.task
def send_email(name):
    from time import sleep
    print('正在向%s发送邮件' % name)
    sleep(3)
    print('邮件发送完毕')
    return 'ok'

