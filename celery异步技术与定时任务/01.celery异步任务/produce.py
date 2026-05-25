from tasks import send_email


delay = send_email.delay('张三')

print(delay.id)  # 任务id
