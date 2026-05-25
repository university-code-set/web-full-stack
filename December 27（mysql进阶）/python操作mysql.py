import pymysql

db = pymysql.connect(user='root', password='000000', database='iqiyimovie', host='localhost')
cursor = db.cursor()

sql = 'select * from movie_data'
cursor.execute(sql)
result = cursor.fetchall()  # 数据类型是元组，fetchone是查一条
for i in result:
    print(i)

cursor.close()
db.close()
