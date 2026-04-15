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
    query='''insert into employees(Name,Age,Id) VALUES(%s,%s,%s);'''
    number=int(input("enter the number of students in stores in database: "))
    
    for i in range(number):
        print(f"the  number of student entries are: {i+1}")
        name=input("enter name:")
        age=input("enter age:")
        id=input("enter id:")
        cursor.execute(query,(name,age,id))
    
    print("Data insert successfully")
    conn.commit()
    conn.close()
data()