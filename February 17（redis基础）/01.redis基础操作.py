"""
保存操作
语法：set key value

例1：设置键为 name 值为 xiangxue
set name result

例2：设置键值保存时长，时间以秒为单位
语法：setex key seconds value
setex name 3 result

例3：获取一个值
语法：get key
get name

例4：设置多个键值对
语法：mset key1 value1 key2 value2 ...
mset a python b java c javascript

例5：给设置好的值添加时效
语法：setex key seconds value
setex a 10 python

例6：追加值（在原有的值上面追加，不是覆盖）
语法：append key value
append a sql

例7：获取多个值
语法：mget key1 key2...
mget a b

例8：查找键
语法：keys pattern
keys *     查找所有键
keys a*    查找与a相关的键

例9：判断键是否存在，存在返回1，不存在返回2
语法：exists key
exists a

例10：查找键对应值的数据类型
语法：type key
type name

例11：删除键以及对应的值
语法：del key1 value1 key2 value2...
del a b c

例12：设置过期时间
语法：expire key seconds
expire a 3

例13：查看有效时间
语法：ttl key
ttl a

"""