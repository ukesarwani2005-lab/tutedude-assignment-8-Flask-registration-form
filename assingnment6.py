#step-1
from tkinter import *
#step-2  gui interaaction
window=Tk()
window.geometry('500x500')
#step-3 adding inputs
#Entry box
e=Entry(window,width=56,borderwidth=5)
e.place(x=0,y=0)
#Buttons
def click(num):
    result=e.get()
    e.delete(0,END)
    e.insert(0,str(result)+str(num))
b=Button(window,text='1',width=12,command=lambda:click(1))
b.place(x=10,y=60)
b=Button(window,text='2',width=12,command=lambda:click(2))
b.place(x=80,y=60)
b=Button(window,text='3',width=12,command=lambda:click(3))
b.place(x=170,y=60)
b=Button(window,text='4',width=12,command=lambda:click(4))
b.place(x=10,y=100)
b=Button(window,text='5',width=12,command=lambda:click(5))
b.place(x=80,y=100)
b=Button(window,text='6',width=12,command=lambda:click(6))
b.place(x=170,y=100)
b=Button(window,text='7',width=12,command=lambda:click(7))
b.place(x=10,y=140)
b=Button(window,text='8',width=12,command=lambda:click(8))
b.place(x=80,y=140)
b=Button(window,text='9',width=12,command=lambda:click(9))
b.place(x=170,y=140)
b=Button(window,text='0',width=12,command=lambda:click(0))
b.place(x=10,y=180)
#OPERATOR
def add():
    n1=e.get()
    global math
    math="ADDITION"
    global i
    i=int(n1)
    e.delete(0,END)
b=Button(window,text='+',width=12,command=add)
b.place(x=80,y=180)
def sub():
    n1=e.get()
    global math
    math="SUBTRACTION"
    global i
    i=int(n1)
    e.delete(0,END)
b=Button(window,text='-',width=12,command=sub)
b.place(x=170,y=180)
def mul():
    n1=e.get()
    global math
    math="MULTIPLICATION"
    global i
    i=int(n1)
    e.delete(0,END)
b=Button(window,text='*',width=12,command=mul)
b.place(x=10,y=220)
def div():
    n1=e.get()
    global math
    math="DIVISION"
    global i
    i=int(n1)
    e.delete(0,END)
b=Button(window,text='/',width=12,command=div)
b.place(x=80,y=220)
def equal():
    n2=e.get()
    e.delete(0,END)
    if math=="ADDITION":
        e.insert(0,i+int(n2))
    elif math=="SUBTRACTION":
        e.insert(0,i-int(n2))
    elif math=="MULTIPLICATION":
        e.insert(0,i*int(n2))
    elif math=="DIVISION":
        e.insert(0,i/int(n2))
b=Button(window,text='=',width=12,command=equal)
b.place(x=170,y=220)
def clear():
    e.delete(0,END)
b=Button(window,text='CLEAR',width=12,command=clear)
b.place(x=10, y=260, width=255)


#step-4 mainloop
window.mainloop()