from tkinter import *

# -----------------------------
# Main Window Setup
# -----------------------------
root = Tk()
root.title("Calculator by Dharshini 🧮")
root.geometry("320x400")
root.resizable(False, False)
root.config(bg="#f9f9f9")

# -----------------------------
# Entry Field
# -----------------------------
equation = StringVar()

entry_field = Entry(root, textvariable=equation, font=('Poppins', 20), bg="white", bd=5, justify='right')
entry_field.grid(row=0, column=0, columnspan=4, ipadx=8, ipady=15, pady=10)

# -----------------------------
# Button Click Functions
# -----------------------------
def press(num):
    current = equation.get()
    equation.set(current + str(num))

def clear():
    equation.set("")

def delete():
    current = equation.get()
    equation.set(current[:-1])

def calculate():
    try:
        result = str(eval(equation.get()))
        equation.set(result)
    except:
        equation.set("Error")

# -----------------------------
# Button Layout
# -----------------------------
buttons = [
    ('7',1,0), ('8',1,1), ('9',1,2), ('/',1,3),
    ('4',2,0), ('5',2,1), ('6',2,2), ('*',2,3),
    ('1',3,0), ('2',3,1), ('3',3,2), ('-',3,3),
    ('0',4,0), ('.',4,1), ('=',4,2), ('+',4,3)
]

for (text, row, col) in buttons:
    if text == "=":
        Button(root, text=text, width=5, height=2, bg="#89f7fe", fg="black",
               font=('Poppins', 15), command=calculate).grid(row=row, column=col, padx=5, pady=5)
    else:
        Button(root, text=text, width=5, height=2, bg="white", fg="black",
               font=('Poppins', 15), command=lambda t=text: press(t)).grid(row=row, column=col, padx=5, pady=5)

# Extra Buttons
Button(root, text="C", width=5, height=2, bg="#ff6b6b", fg="white", font=('Poppins', 15),
       command=clear).grid(row=5, column=0, padx=5, pady=5)
Button(root, text="⌫", width=5, height=2, bg="#ffa502", fg="white", font=('Poppins', 15),
       command=delete).grid(row=5, column=1, padx=5, pady=5)
Button(root, text="%", width=5, height=2, bg="#70a1ff", fg="white", font=('Poppins', 15),
       command=lambda: press('/100')).grid(row=5, column=2, padx=5, pady=5)
Button(root, text="Exit", width=5, height=2, bg="#2ed573", fg="white", font=('Poppins', 15),
       command=root.destroy).grid(row=5, column=3, padx=5, pady=5)

# -----------------------------
# Run the App
# -----------------------------
root.mainloop()
