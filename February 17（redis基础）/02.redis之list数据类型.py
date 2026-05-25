"""
例1：从键为a1的列表左侧加入数据python、c、java
语法：lpush key value1 value2 value3
lpush a1 python c java
从右侧插入则为rpush

例2：查看键里的数据
语法：lrange key start（从0或-1开始） stop

例3：在指定的元素前或后插入新数据
语法：linsert key before/after 现有元素 新的元素

例4：设置指定索引位置的元素值
语法：lset key index value

例5：删除列表中的指定元素
语法：lrem key count value
count > 0 从头开始删除
count < 0 从后开始删除
count = 0 删除所有
lrem a1 -2 python  从后面开始删除2个值为python的数据
"""