from tasks import send_email
from datetime import datetime, timedelta

# 延期xx秒执行
# now = datetime.now()  # 获取当前时间
# utc_ctime = datetime.utcfromtimestamp(now.timestamp())  # 默认用utc时间
# time_delay = timedelta(seconds=10)  # 设置延期时间
# eta = utc_ctime + time_delay  # 设置任务执行时间
#
# result = send_email.apply_async(args=('张三',), eta=eta)  # 设置延期任务
# print(result.id)


# xxx时间执行
perform_time = datetime(2023, 8, 18, 19, 26, 10)  # 2023-8-18 19:26:10
eta = datetime.utcfromtimestamp(perform_time.timestamp())
result = send_email.apply_async(args=('李四',), eta=eta)
print(result.id)
