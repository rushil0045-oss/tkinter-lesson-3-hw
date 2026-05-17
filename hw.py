from tkinter import *
root = Tk()
root.title("Length converter app")

root.geometry("400x400")

Text = Label(root, text="Enter the length in inches")
Text.pack(pady=10)

def convert():
    inches = float(entry.get())
    cm = inches * 2.54
    result.config(text=f"{inches} inches is equal to {cm} cm")

entry = Entry(root)
entry.pack(pady=10)
button = Button(root, text="Convert", command=convert)
button.pack(pady=10)
result = Label(root, text="")
result.pack(pady=10)
root.mainloop()