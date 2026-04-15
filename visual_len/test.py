import psycopg2
connectc=psycopg2.connect(dbname="postgres",user="postgres",password="1627",host="localhost",port="5432")
print("connected successfully")