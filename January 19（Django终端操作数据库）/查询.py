"""
1、基础条件查询
get 查询单一结果，如果不存在，会抛出异常
使用方法：
模型类名.objects.get(字段名=值)
例如：Book.objects.get(pk=2)  pk代表主键

all 查询多个结果
使用方法：
模型类名.objects.all()

count 查询结果数量
使用方法：
模型类名.objects.count()  默认返回所有数据的个数


2、特殊查询（实现sql语句where功能）
语法：属性名称__比较运算符=值

例1：查找id=1的结果
模型类名.objects.filter(字段名__exact=值/字段名=值)  exact表示相等，也就是查找字段名=值的结果
Book.objects.filter(id__exact=2/id=2)

例2：查找name字段中包含”你“的结果
模型类名.objects.filter(字段名__contains=值)  contains表示包含，也就是查找字段名中存在值的结果
Book.objects.filter(name__contains="你")

例3：查询以”你“结尾的name字段
模型类名.objects.filter(字段名__endswith=值)  endswith功能与python一致
Book.objects.filter(name__endswith="你")

例4：查询以”你“开头的name字段
模型类名.objects.filter(字段名__startswith=值)  startswith功能与python一致
Book.objects.filter(name__startswith="你")

例5：查询name为空的结果
模型类名.objects.filter(字段名__isnull=True)  isnull表示是否为空
Book.objects.filter(name__isnull=True)

例6：查询id为1或3或5的结果
模型类名.objects.filter(字段名__in=[值1, 值2...])
Book.objects.filter(id__in=[1, 3, 5])

例7：查询id大于3的结果
gt（greater than）表示大于
lt（letter than）表示小于
e（equal）表示等于
gte表示大于等于
lte表示小于等于
模型类名.objects.filter(字段名__gt=3)
Book.objects.filter(id__gt=3)

例8：查找除了id=8以外的所有条件
模型类名.objects.filter(字段名__exclude=3)  exclude表示查找符合条件剩下的结果，可以理解为补集
Book.objects.filter(id__exclude=3)

例9：查询日期为2012的结果
year/month/day/week_day/hour/minute/second
模型类名.objects.filter(字段名__year=3)
Book.objects.filter(date__year=3)

例10：查询日期大于2023年1月19日的结果
模型类名.objects.filter(字段名__gt="2023-1-19")
Book.objects.filter(date__gt="2023-1-19")


3、F和Q对象
用于同一组数据属性与属性之间进行比较
from django.db.models import F/Q

例1：在一组数据中，查询阅读量大于评论量的结果
Book.objects.filter(read_count__gt=F("comment_count"))

例2：在一组数据中，查询阅读量大于2倍评论量的结果
Book.objects.filter(read_count__gt=F("comment_count")*2)

例3：查找阅读量大于20并且编号大于3的结果
方法一 Book.objects.filter(read_count__gt=20, id__gt=3)
方法二 Book.objects.filter(read_count__gt=20).filter(id__gt=3)
方法三 Book.objects.filter(read_count__gt=20).filter(id__gt=3)

例4：查找阅读量大于20或者编号小于3的结果
| 表示或
& 表示且
~ 表示非
Book.objects.filter(Q(read_count__gt=20)|Q(id__lt=3))

例5：查找id不等于3的结果
Book.object.filter(~Q(id=3))

4、聚合函数和排序函数
聚合函数 aggregate() 参数写Avg() Count() Sum() Min() Max()
排序函数 order_by()

例1：查询阅读量的总和
from django.db.models import Sum
方法一 Boos.objects.aggregate(Sum("read_count"))
方法二 Boos.objects.count("read_count")

例2：按照阅读量进行降序排序
Books.objects.order_by("-read_count")

例3：按照阅读量进行升序排序
Books.objects.order_by("read_count")

5、关联查询
例1：查询id为1的书籍对应的所有人物（一对多查询）
1、对象名1 = 模型类名.objects.get(id=1)
2、对象名2 = 多对应的模型类名（小写）.objects.get(id=1)
3、对象名1.多对应的模型类名_set.all()
1、book = BookInfo.objects.get(id=1)
2、person = peopleinfo.objects.get(id=1)
3、book.peopleinfo_set.all()

例2：查询id为1的人物角色对应的书籍（多对一查询）
1、对象名 = 多对应的模型类名.objects.get(id=1)
2、对象名.book

例3：查询图书，要求人物存在郭靖（关联过滤查询）
对象名 = 模型类名.objects.filter(多对应的模型类名__name="郭靖")

例4：查询图书，要求人物描述信息中包含“八”
对象名 = 模型类名.objects.filter(多对应的模型类名__字段名__contains="八")
book = BookInfo.objects.filter(peopleinfo__description__contains="八")

例5：查询书籍为天龙八部的所有人物
对象名 = 模型类名.objects.filter(字段名__name="天龙八部")
person = peopleinfo.objects.filter(book__name="天龙八部")

例5：查询阅读量大于30的书籍对应的人物
PeopleInfo.objects.filter(book__read_count__gt=30)

6、查询集QuerySet




"""