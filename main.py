import tkinter as tk
# from tkinter import ttk
from tkinter import scrolledtext
import ttkbootstrap as ttk

def confirm():
    label_text.set((entry_input.get()).capitalize())
    label1_text.set("")
    entry["state"] = "disabled"
    entry.pack_forget()
    button["state"] = "disabled"
    button.pack_forget()
    scale["state"] = "normal"

def update_scrolled_text(*args):
    scrolled_text.insert("end", f"You have completed {round(store.get(),0)}% of your task\n")
    scrolled_text.see("end")
    if store.get() == 100.0:
        button1["state"] = "normal"

def again():
    label.pack_forget()
    label1.pack_forget()
    scrolled_text.pack_forget()
    scale.pack_forget()
    progress.pack_forget()
    button1.pack_forget()
    label_text.set("")
    label1_text.set("What do you want to do?")
    store.set(0)
    entry["state"] = "normal"
    button["state"] = "normal"
    button1["state"] = "disabled"
    scrolled_text.delete(1.0 , tk.END)
    entry_input.set("")
    label.pack()
    label1.pack()
    entry.pack()
    button.pack()
    scrolled_text.pack()
    scale.pack()
    progress.pack()
    button1.pack()
    scale["state"] = "disabled"

# window
window = ttk.Window(themename = "yeti")
window.geometry("400x400")
window.title("Progress Tracker")

# label
label_text = tk.StringVar()
label = ttk.Label(
    window , 
    text = "" , 
    font = "Italic 30 bold" , 
    textvariable = label_text
)
label.pack()
label1_text = tk.StringVar(value = "What do you want to do?")
label1 = ttk.Label(
    window ,
    text = "What do you want to do?" ,
    font = "Calibri 20" , 
    textvariable = label1_text
)
label1.pack()

# entry
entry_input = tk.StringVar()
entry = ttk.Entry(
    window , 
    textvariable = entry_input
)
entry.pack()
# button
button = ttk.Button(
    window , 
    text = "Confirm" , 
    command = confirm
)
button.pack()
# scrolled text
scrolled_text = scrolledtext.ScrolledText(
    window , 
    height = 10
)
# value storer
store = tk.DoubleVar()

# slider
scrolled_text.pack()
scale = ttk.Scale(
    window , 
    from_ = 0 , 
    to = 100 , 
    length = 200 , 
    variable = store ,
    command = update_scrolled_text , 
    state = "disabled"
)
scale.pack()

# progress
progress = ttk.Progressbar(
    window , 
    variable = store , 
    length = 300 
)
progress.pack()


button1 = ttk.Button(
    window , 
    text = "Another Task?" ,
    command = again , 
    state = "disabled"
)
button1.pack()


window.mainloop()



print("Thanks for your support!")