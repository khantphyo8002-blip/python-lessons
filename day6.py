from tkinter import*
root = Tk()
root.title("My first program")
root.geometry("400x300")

def greet():
    label.config(text="YHA Python Class")

label = Label(root,text="Welcome")
label.pack(pady=10)

button = Button(root,text="Click Me", command=greet)
button.pack(pady=10)

entname = Entry(root, width=20)
entname.pack(pady=5)
root.mainloop()