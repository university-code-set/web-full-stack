from celery import Celery
from datetime import timedelta


backend = 'redis://127.0.0.1:6379/1'
broker = 'redis://127.0.0.1:6379/2'
# 定时任务配置
beat_schedule = {
    'add-every-10-seconds': {  # 键名随意
        'task': 'tasks.send_email',  # 任务函数
        'schedule': timedelta(seconds=10),  # 任务间隔时间，注意关键字传参
        'args': ('王麻子',)  # 任务函数的参数
    }
}

app = Celery('task_list', backend=backend, broker=broker)
app.conf.timezone = 'Asia/Shanghai'  # 设置时区
app.conf.enable_utc = False  # 是否使用utc时间
app.conf.beat_schedule = beat_schedule  # 添加定时任务
