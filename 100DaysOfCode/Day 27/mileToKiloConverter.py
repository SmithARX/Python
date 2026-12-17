from tkinter import *

def converter():
    result = float(input.get())
    km = round(result * 1.60934)
    resultInKM.config(text=f"{km}")


window = Tk()
window.title("Mile to Km Converter")
window.config(padx=20, pady=20)
input = Entry(width=7)
miles = Label(text="Miles")
button = Button(text="Calculate", command= converter)
resultText = Label(text="is equal to")
resultInKM = Label(text="0")
kilometers = Label(text="Km")

input.grid(column=1, row=0)
miles.grid(column=2, row=0)
resultText.grid(column=0, row=1)
resultInKM.grid(column=1, row=1)
kilometers.grid(column=2, row=1)
button.grid(column=1, row=2)


window.mainloop()
