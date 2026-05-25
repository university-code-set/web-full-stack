"""
select gender group_concat(name) from table group by gender;
表示以gender为分组条件，查询每一组中包含的姓名

select gender avg(age) from table group by gender;
以gender为主要关键字分组，计算每组中的平均年龄

select gender count(*) from table group by gender with rollup;
统计完数据后在最后一行进行汇总

从一张表里查询另一张表的数据（关联查询内连接）
select table1_name, table2_name from table1 inner join table2 on table1_id = table2_id;
从table1表中查询table2的数据，条件是id相等

查询学生表对应的学生姓名、学院、辅导员、专业名称（关联查询内连接）
select stu.name, c.name, t.name, s.name
from studenttable stu inner join (collegetable c, teachertable t, specialitytable s)
on stu.college_id = c.collegeID and stu.speciality_id = s.specialityID and stu.teacher_id = t.teacherID;

insert into ... select...
insert into table2(字段名) select name from table1 group by name;
把查询结果添加到另一个表中


"""

