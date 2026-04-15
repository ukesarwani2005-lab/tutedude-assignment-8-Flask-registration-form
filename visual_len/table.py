import psycopg2
conn=psycopg2.connect(dbname="postgres",user="postgres",password="1627",host="localhost",port="5432")

cursor=conn.cursor()
cursor.execute('''Create table employees(Name Text,Age int,Id int) ''')
print("table create  successfully")
conn.commit()
conn.close()