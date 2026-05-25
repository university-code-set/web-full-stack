"""
终端里登录mysql： -uroot（密文登录） -p 或者 -pmysql(明文登录)
终端里退出mysql：exit;/quit;
注意：sql语句的结尾必须用分号结尾

显示所有数据库
show databases ;

创建数据库
create database demo1(数据库名) charset="utf8"（编码格式）;

选择一个数据库来使用
use demo1（数据库名）;

查询数据库
select database();

删除数据库
drop database demo1（数据库名）;

创建数据表
create table demo_table(
    id int unsigned primary key auto_increment(主键自增长),
    name varchar(20)不能超过20个字节,
    age tinyint unsigned default 0,
    height decimal (5,2)传入5位数，保留两位小数点，比如170.99,
    gender enum('男', '女'),
    );

查看创建表时的语句
show create table demo1;

为已经存在的数据表新增一个字段
alter table demo_table(数据表名) add birthday(新增字段名) datetime(数据类型) not null(约束类型);
"""
