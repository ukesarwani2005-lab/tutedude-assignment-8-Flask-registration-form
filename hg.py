from tkinter import *

# step-2 gui interaction
window = Tk()
window.geometry('500x500')

# step-3 adding inputs
# Entry box
e = Entry(window, width=56, borderwidth=5)
e.place(x=0, y=0)

# Button
b = Button(window, text='1', width=12)
b.place(x=18, y=60)

# step-4 mainloop
window.mainloop()
