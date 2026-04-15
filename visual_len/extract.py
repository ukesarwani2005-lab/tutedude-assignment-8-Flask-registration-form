import psycopg2
def table():
    conn=psycopg2.connect(dbname="postgres",user="postgres",password="1627",host="localhost",port="5432")

    cursor=conn.cursor()
    cursor.execute('''Create table employees(Name Text,Age int,Id int);''')
    print("table create  successfully")
    conn.commit()
    conn.close()

def data():

    conn=psycopg2.connect(dbname="postgres",user="postgres",password="1627",host="localhost",port="5432")

    cursor=conn.cursor()
    cursor.execute('''insert into employees(Name,Age,Id) VALUES('sam',20,3);''')
    print("Data insert successfully")
    conn.commit()
    conn.close()


def extract():
    conn=psycopg2.connect(dbname="postgres",user="postgres",password="1627",host="localhost",port="5432")

    cursor=conn.cursor()
    cursor.execute('''select  * from employees''')
    show=cursor.fetchone()
    print(show[1])
    conn.commit()
    conn.close()
extract()