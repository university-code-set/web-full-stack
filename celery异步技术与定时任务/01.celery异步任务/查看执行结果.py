"""
查看celery的执行结果
"""
from tasks import app
from celery.result import AsyncResult


result = AsyncResult(id='220aacae-d252-4adc-ae6d-057fa63c0395', app=app)

if result.successful():
    print(result.get())  # 获取任务函数的返回值
    print('执行成功')
elif result.failed():
    print('执行失败')
elif result.status == 'PENDING':
    print('任务等待执行中')
elif result.status == 'RETRY':
    print('任务异常，正在重试')
elif result.status == 'STARTED':
    print('任务正在执行，暂未执行完毕')
