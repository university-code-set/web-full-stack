from django.db import models

"""
models负责和数据库交互对应
"""


# Create your models here.

# 书籍列表信息的模型类
class BookInfo(models.Model):
    # 创建字段和字段类型
    name = models.CharField(max_length=10, verbose_name='名称')
    pub_date = models.DateField(verbose_name='发布日期', null=True)  # 允许为空
    read_count = models.IntegerField(default=0, verbose_name='阅读量')
    comment_count = models.IntegerField(default=0, verbose_name='评论量')
    is_delete = models.BooleanField(default=False, verbose_name="逻辑删除")

    # 元数据，即最小的数据单元
    class Mate:
        db_table = 'book_info'  # 数据表名字，创建数据库的时候自动创建数据表
        verbose_name = '图书'  # 在站点中显示的名称

    def __str__(self):
        return self.name


# 人物列表信息的模型类
class PeopleInfo(models.Model):
    name = models.CharField(max_length=10)
    gender = models.BooleanField()

    # 外键约束：人物属于哪本书
    book = models.ForeignKey(BookInfo, on_delete=models.CASCADE)

    def __str__(self):
        return self.name


