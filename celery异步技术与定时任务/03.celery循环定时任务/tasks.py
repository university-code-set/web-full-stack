"""
celery定时任务
打开两个终端后
先执行：celery -A conf（配置文件名） beat  # 用于定时向队列添加任务
再执行：celery -A tasks（任务文件名） worker -l INFO -P eventlet  # 用于执行任务
"""
from conf import app


@app.task
def send_email(name):
    from time import sleep
    print('正在向%s发送邮件' % name)
    sleep(3)
    print('邮件发送完毕')
    return 'ok'
