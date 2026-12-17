from tkinter import *
window = Tk()
window.title("Program")
window.minsize(width="900", height="600")
my_label = Label(text="I am a Label", font=("Arial", 24))

my_label["text"] = "New Text"
my_label.pack()

def button_clicked():
    new_text = input.get()
    my_label.config(text = new_text)

button = Button(text="Click me", command=button_clicked)
button.pack()

input = Entry()
input.pack()



window.mainloop()
