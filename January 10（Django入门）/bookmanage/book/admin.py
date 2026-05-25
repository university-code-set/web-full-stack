from django.contrib import admin
from .models import BookInfo, PeopleInfo  # 导入模型类，有几个就导入几个

# Register your models here.
# 注册模型类
admin.site.register(BookInfo)
admin.site.register(PeopleInfo)
