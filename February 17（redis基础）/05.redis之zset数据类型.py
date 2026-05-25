"""
zset表示有序集合
元素为字符串类型
元素具有唯一性
每一个元素都会关联一个double类型的score，表示权重
且没有修改操作


例1：增加数据
语法：zadd key score1 member1 score2 member2...
zadd a1 4 张三 5 李四 6 王麻子

例2：获取数据
语法：zrange key start（从0或-1开始） stop
zrange a1 0 -1

例3：通过权重获取数据
语法：zrangebyscore key min max
zrangebyscore a1 4 6

例4：获取值对应的权重
语法：zscore key member
zscore a1 张三

例5：删除指定元素
语法：zrem key member1 member2...
zrem a1 张三 李四

例6：通过权重删除元素
语法：zremrangebyscore key min max
zremrangebyscore a1 4 6


"""