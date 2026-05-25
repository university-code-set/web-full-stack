"""
SQL(Structured Query Language)：结构化查询语言

SQL语言可分为以下几种：
    1、DQL(Data Query Language)
        数据查询语言，其语句，也称为“数据检索语句”，用以从表中获得数据，确定数据怎样在应用程序给出。保留字select是DQL（也是所有SQL）用得最多
    的动词，其他DQL常用的保留字有where，order by，group by和having。这些DQL保留字常与其它类型的SQL语句一起使用。
    2、DML(Data Manipulation Language)
        数据操作语言，其语句包括动词insert、update和delete。它们分别用于添加、修改和删除。
    3、TPL(Transaction Processing Language)
        事务处理语言，它的语句能确保被DML语句影响的表的所有行及时得以更新。包括commit（提交）命令、savepoint（保存点）命令、rollback（回滚）命令。
    4、DCL(Data Control Language)
        数据控制语言，它的语句通过grant或revoke实现权限控制，确定单个用户和用户组对数据库对象的访问。某些rdbms可用grant或revoke控制对表单个列的访问。
    5、DDL(Data Definition Language)
        数据定义语言，其语句包括动词create,alert和drop。在数据库中创建新表或修改、删除表（create table 或 drop table）；为表加入索引等。
    6、CCL
        指针控制语言，它的语句，像DECLARE CURSOR，FETCH INTO和UPDATE WHERE CURRENT用于对一个或多个表单独行的操作。
"""