"""
celery定时任务
celery -A tasks（任务文件名） worker -l INFO -P eventlet  # 用于执行任务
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
