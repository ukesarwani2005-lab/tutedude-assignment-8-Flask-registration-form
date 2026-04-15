import tkinter as tk

# main window
root = tk.Tk()
root.title("Calculator")
root.geometry("300x350")
root.resizable(False, False)

# display
entry = tk.Entry(root, font=("Arial", 18), borderwidth=5, relief="ridge", justify="right")
entry.pack(fill="x", padx=10, pady=10)

# function to handle button click
def click(value):
    entry.insert(tk.END, value)

def clear():
    entry.delete(0, tk.END)

def calculate():
    try:
        result = eval(entry.get())
        clear()
        entry.insert(tk.END, result)
    except:
        clear()
        entry.insert(tk.END, "Error")

# buttons
btn_frame = tk.Frame(root)
btn_frame.pack()

buttons = [
    '7','8','9','/',
    '4','5','6','*',
    '1','2','3','-',
    '0','.','=','+'
]

row = 0
col = 0

for b in buttons:
    if b == '=':
        btn = tk.Button(btn_frame, text=b, width=5, height=2, command=calculate)
    else:
        btn = tk.Button(btn_frame, text=b, width=5, height=2, command=lambda x=b: click(x))

    btn.grid(row=row, column=col, padx=5, pady=5)
    col += 1

    if col > 3:
        col = 0
        row += 1

# clear button
clear_btn = tk.Button(root, text="Clear", width=20, height=2, command=clear)
clear_btn.pack(pady=10)

root.mainloop()
