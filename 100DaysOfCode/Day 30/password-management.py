from tkinter import *
from tkinter import messagebox
from random import choice, randint, shuffle
import json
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
    new_data = {
        website: {
            "email" : user,
            "password" : password
        }
    }

    if len(website) == 0 or len(password) == 0:
        messagebox.showinfo(title="Oops", message="Please make sure you haven't left any field empty.")
    else:
        try:
            with open("data.json", "r") as data_file:
                data = json.load(data_file)
        except FileNotFoundError:
            with open("data.json", "w") as data_file:
                json.dump(new_data, data_file, indent=4)
        else:
            data.update(new_data)

            with open("data.json", "w") as data_file:
                json.dump(new_data, data_file, indent=4)
        finally:
            site_input.delete(0, END)
            pass_input.delete(0, END)

def find_password():
    website = site_input.get()
            
    try:
        with open("data.json") as data_file:
            data = json.load(data_file)
    except FileNotFoundError:
        messagebox.showinfo(title="Erro", message="No Data File Found.")
    else:
        if website in data:
            email = data[website]["email"]
            password = data[website]["password"]
            messagebox.showinfo(title=website, message=f"Email: {email}\nPassword: {password}")
        else: 
            messagebox.showinfo(title="Error", message=f"No details for {website} exists.")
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

site_input = Entry(width=33)
site_input.focus()
site_input.grid(column=1, row=1)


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

# ------- SEARCH BUTTON --------

search_button = Button(text="Search", width=14, command=find_password)
search_button.grid(row=1, column=2) 


window.mainloop()