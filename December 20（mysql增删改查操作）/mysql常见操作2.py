"""
显示数据表所有字段
desc 指定数据表;
desc demo_table;

修改数据类型
alter table 指定数据表 modify 要修改的字段名 修改后的数据类型;
alter table demo_table modify birthday date;

同时修改字段名和数据类型
alter table  指定数据表  change 指定字段名 修改后的字段名 修改后的数据类型;
alter table demo_table change birthday both date;

删除一个字段
alter table 指定数据表 drop 指定字段名;
alter table demo_table drop both;

查询表内的所有数据;
select * from 指定数据表;
select * from demo_table;

查询指定列数据
select 字段名1, 字段名2... from 指定数据表;
select name from demo_table; 显示name字段的所有数据

插入数据(全列插入)
insert into 指定数据表 values (数据1, 数据2...);
insert into demo_table values (数据1, 数据2...);

插入数据(指定列插入)
insert into 指定数据表(字段名1, 字段名2) values (数据1, 数据2);
insert into demo_table(name, age) values (数据1, 数据2); 可以插入一列
insert into demo_table(name, age) values (数据1, 数据2),(数据1, 数据2); 可以插入两列

修改某一行数据
update 指定数据表 set 字段名1=新值,字段名2=新值... where 查询字段=值;  存在则修改，不存在则添加
update demo_table set age=18 where id=2; 以id为查询字段，修改对应的行的字段名为age的值为18

删除某一行的数据
delete from 指定数据表 where 查询字段=值;
delete from demo_table where id=3;    删除id为3对应的行

添加逻辑删除字段
alter table 指定数据表 add is_del tinyint default 0或1;
alter table domo_table add is_del tinyint default 1;

为字段起别名
select 字段名 as 修改后的字段名 from 指定数据表;
select age as 年龄 from demo_table;

筛选(查询某个字段的值，若有重复则去重)，但不是删除
select distinct 字段名 from 指定数据表;
select distinct name from demo_table;

模糊查询表中的数据（类似正则表达式）
匹配单个字符
select name from demo_table where 字段名 like '张_';  匹配name字段中姓张且名只有一个汉字的行，类型re中的.
匹配多个字符
select name from table where 字段名 like '张%'; 匹配姓张的所有名字，类似re中的*
混合写法
select * from table where 字段名 like '张%';  从所有数据中查询name为张开头的数据

逻辑运算符(与python一致)
select * from table where id>3; 返回id大于3的数据

"""