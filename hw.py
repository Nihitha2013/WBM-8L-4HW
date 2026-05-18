from tkinter import *
import random
import string

def generate_password():
    length = int(entry.get())
    characters = string.ascii_letters + string.digits + string.punctuation
    password = ''.join(random.choice(characters) for _ in range(length))
    result_label.config(text=password)

window = Tk()
window.title('Password Generator')
window.geometry('300x200')

Label(window, text="Enter password length:").pack()
entry = Entry(window)
entry.pack()

Button(window, text="Generate", command=generate_password).pack()
result_label = Label(window, text="")
result_label.pack()

window.mainloop()
