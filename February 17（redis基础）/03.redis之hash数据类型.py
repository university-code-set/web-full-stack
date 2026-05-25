"""
hash类型
用于储存对象，对象的结构为属性、值
值的类型为string

例1：设置键user的属性name为python
语法：hset key field value
hset user name python

例2：设置多个值
语法：hmset key field1 value1 field2 value2...
hmset a1 name python age 18 address beijing

例3：获取键u2对应所有的键
语法：hkeys key
hkeys u2

例4：获取键u2对应某一个值
语法：hget keys key
hget u2 name

例5：获取某个键对应的多个属性的值
语法：hmget key field1 field2
hmget u2 name age

例6：获取某个键的属性对应的所有的值
语法：hvals key
hvals u2

例7：删除某个键
语法：hdel key field
hdel u2 name



"""