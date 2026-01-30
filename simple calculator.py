import tkinter as tk
import math
from datetime import datetime

root = tk.Tk()
root.title("Scientific Calculator")
root.geometry("720x820")
root.configure(bg="#121212")

is_degree = True
just_calculated = False
history = []

# ================= DISPLAY =================
entry = tk.Entry(
    root, font=("Arial", 22),
    bg="#1e1e1e", fg="white",
    insertbackground="white",
    justify="right", bd=0
)
entry.grid(row=0, column=0, columnspan=5, padx=10, pady=10, sticky="nsew")

result_lbl = tk.Label(
    root, text="", font=("Arial", 16),
    bg="#121212", fg="#00ff99", anchor="e"
)
result_lbl.grid(row=1, column=0, columnspan=5, padx=10, sticky="nsew")

# ================= HISTORY =================
history_box = tk.Listbox(
    root, bg="#1e1e1e", fg="white",
    font=("Arial", 11), height=8
)
history_box.grid(row=0, column=5, rowspan=7, padx=10, pady=10, sticky="nsew")

# ================= LOGIC =================
def live_calc(event=None):
    global just_calculated
    try:
        exp = entry.get()
        if exp:
            res = eval(exp)
            result_lbl.config(text=str(res))
        else:
            result_lbl.config(text="")
    except:
        result_lbl.config(text="")

def click(v):
    global just_calculated
    if just_calculated and v.isdigit():
        entry.delete(0, tk.END)
    just_calculated = False
    entry.insert(tk.END, v)
    live_calc()

def equal():
    global just_calculated
    try:
        exp = entry.get()
        res = eval(exp)
        entry.delete(0, tk.END)
        entry.insert(0, res)
        history.append(f"{exp} = {res}")
        history_box.insert(tk.END, f"{exp} = {res}")
        just_calculated = True
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

def clear():
    entry.delete(0, tk.END)
    result_lbl.config(text="")

def backspace():
    entry.delete(len(entry.get()) - 1, tk.END)
    live_calc()

def sci(f):
    try:
        v = float(entry.get())
        if f == "sin":
            v = math.radians(v) if is_degree else v
            r = math.sin(v)
        elif f == "cos":
            v = math.radians(v) if is_degree else v
            r = math.cos(v)
        elif f == "tan":
            v = math.radians(v) if is_degree else v
            r = math.tan(v)
        elif f == "sqrt":
            r = math.sqrt(v)
        elif f == "log":
            r = math.log10(v)
        elif f == "ln":
            r = math.log(v)
        elif f == "fact":
            r = math.factorial(int(v))
        elif f == "sq":
            r = v ** 2

        entry.delete(0, tk.END)
        entry.insert(0, r)
        live_calc()
    except:
        entry.delete(0, tk.END)
        entry.insert(0, "Error")

def toggle():
    global is_degree
    is_degree = not is_degree
    mode_btn.config(text="DEG" if is_degree else "RAD")

def save_history():
    if not history:
        return
    fname = f"calc_history_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"
    with open(fname, "w") as f:
        f.write("\n".join(history))

def clear_history():
    history.clear()
    history_box.delete(0, tk.END)

# ================= BUTTON =================
def btn(t, r, c, cmd, cs=1):
    tk.Button(
        root, text=t, font=("Arial", 11),
        bg="#2c2c2c", fg="white",
        bd=0, height=2,
        command=cmd
    ).grid(row=r, column=c, columnspan=cs, padx=6, pady=6, sticky="nsew")

# ================= BUTTONS =================
btn("sin",2,0,lambda:sci("sin"))
btn("cos",2,1,lambda:sci("cos"))
btn("tan",2,2,lambda:sci("tan"))
btn("√",2,3,lambda:sci("sqrt"))
btn("ln",2,4,lambda:sci("ln"))

btn("7",3,0,lambda:click("7"))
btn("8",3,1,lambda:click("8"))
btn("9",3,2,lambda:click("9"))
btn("/",3,3,lambda:click("/"))
btn("⌫",3,4,backspace)

btn("4",4,0,lambda:click("4"))
btn("5",4,1,lambda:click("5"))
btn("6",4,2,lambda:click("6"))
btn("*",4,3,lambda:click("*"))
btn("C",4,4,clear)

btn("1",5,0,lambda:click("1"))
btn("2",5,1,lambda:click("2"))
btn("3",5,2,lambda:click("3"))
btn("-",5,3,lambda:click("-"))
btn("%",5,4,lambda:click("/100"))

btn("0",6,0,lambda:click("0"))
btn(".",6,1,lambda:click("."))
btn("+",6,2,lambda:click("+"))
btn("=",6,3,equal)
btn("xʸ",6,4,lambda:click("**"))

btn("(",7,0,lambda:click("("))
btn(")",7,1,lambda:click(")"))
btn("π",7,2,lambda:click(str(math.pi)))
btn("e",7,3,lambda:click(str(math.e)))
btn("x²",7,4,lambda:sci("sq"))

mode_btn = tk.Button(root, text="DEG", bg="#444", fg="white", bd=0, command=toggle)
mode_btn.grid(row=8, column=0, padx=6, pady=6, sticky="nsew")

btn("Save",8,1,save_history,2)
btn("ClearHist",8,3,clear_history,2)

# ================= GRID =================
for i in range(9):
    root.grid_rowconfigure(i, weight=1, minsize=60)
for i in range(6):
    root.grid_columnconfigure(i, weight=1, minsize=90)

entry.bind("<KeyRelease>", live_calc)
root.mainloop()
