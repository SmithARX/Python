from tkinter import *
from tkinter import messagebox
from random import choice, randint, shuffle
import pyperclip
# ---------------------------- PASSWORD GENERATOR ------------------------------- #
def generate_password():
    letters = ['a', 'b', 'c', 'd', 'e', 'f', 'g', 'h', 'i', 'j', 'k', 'l', 'm', 'n', 'o', 'p', 'q', 'r', 's', 't', 'u', 'v', 'w', 'x', 'y', 'z']
    numbers = ['0', '1', '2', '3', '4', '5', '6', '7', '8', '9']
    symbols = ["#", "!", "$", "%", "&", "(", ")", "*", "+"]

    password_letters = [choice(letters) for _ in range(randint(8, 10))]
    password_numbers = [choice(numbers) for _ in range(randint(2, 4))]
    password_symbols = [choice(symbols) for _ in range(randint(2, 4))]

    password_list = password_letters + password_numbers + password_symbols
    shuffle(password_list)

    password = "".join(password_list)
    pass_input.insert(0, password)
    pyperclip.copy(password)

# ---------------------------- SAVE PASSWORD ------------------------------- #
def save():

    website = site_input.get()
    user = user_input.get()
    password = pass_input.get()

    if len(website) == 0 or len(password) == 0:
        messagebox.showinfo(title="Oops", message="Please make sure you haven't left any field empty.")
    else:
        is_ok = messagebox.askokcancel(title=website , message=f"thease are the details entered: \nEmail:{user}\n Password: {password}\n is it ok to save?")
        if is_ok:
            with open("data.txt", "a") as data_file:
                data_file.write(f"{website} | {user} | {password}\n")
                site_input.delete(0, END)
                pass_input.delete(0, END)


# ---------------------------- UI SETUP ------------------------------- #

window = Tk()
window.title("Password Manager")
window.config(padx=50, pady=50)


# -------PRIMARY IMAGE -------

canvas = Canvas(height=200, width=200)
logo_img = PhotoImage(file="./logo.png")
canvas.create_image(100, 100, image=logo_img)
canvas.grid(column=1, row=0)

# -------WHAT SITE IS --------

website = Label(text="Website:")
website.grid(column=0, row=1)

site_input = Entry(width=52)
site_input.focus()
site_input.grid(column=1, row=1, columnspan=2)


# -------WHAT USER IS USED -------

user = Label(text="Email/Username:")
user.grid(column=0, row=2)

user_input = Entry(width=52)
user_input.grid(column=1, row=2, columnspan=2)
user_input.insert(0, "exemplo@email.com")

# ------- THE PASSWORD TO KEEP --------

password = Label(text="Password:")
password.grid(column=0, row=3)

pass_input = Entry(width=33)
pass_input.grid(column=1, row=3)

gen_pass = Button(text="Generate Password", command=generate_password)
gen_pass.grid(column=2, row=3)

# ------- ADD BUTTON --------

add_button = Button(width=44, text="Add", command=save)
add_button.grid(column=1, row=4, columnspan=2)


window.mainloop()