"""
范围查询
    查询id为3-8的数据
    select * from table where id >= 3 and id <= 8; (老方法)
    select * from table where id between 3 and 8; (新方法)

    查询id为3，5，7的数据
    select * from table where in (3, 5, 7);

空值查询
select * from table where height is null;
注：不能写成where height = null;

先按照年龄进行降序排序，若年龄相同则按升高降序排序
select * from table order by age desc, height desc;

case...when...then...end;语句
update table set height = case id 1 when 170 end;
表示当id为1时身高设置为170

limit查询（分页查询，限制查询数据的个数）
limit的第一个参数是从第几条数据开始，第二个参数表示要返回的条数
select * from table where gender = '男' limit 1, 3;
表示从第一条数据开始查询性别为男的数据并返回3条

聚合查询
    count 用于查询某一列的次数
    select count(height) from table;  查询身高出现的次数，null不会加入统计
    select count(*) from table;  查询所有列的数据

    max 用于查询某个字段的最大值
    select max(id) from table where gender = '女'; 查询女生中id的最大值

    min 查询某个字段的最小值，用法与max一致

    sum 求某个字段的总和
    select sum(height) from table where gender = '男';   求男生的升高总和

    round 保留几位小数
    select round(data, 2) from table; 保留两位小数

"""