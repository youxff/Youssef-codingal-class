from tkinter import *

# Create window
window = Tk()
window.title("Personal Bio Form")
window.geometry("450x500")

# Title
title = Label(window, text="Personal Bio Form",
              fg="white", bg="darkblue",
              width=40, font=("Arial", 14))
title.grid(row=0, column=0, columnspan=2, padx=10, pady=10)

# Name
Label(window, text="Name:").grid(row=1, column=0, padx=10, pady=5)
name_entry = Entry(window, width=30)
name_entry.grid(row=1, column=1, padx=10, pady=5)

# Age
Label(window, text="Age:").grid(row=2, column=0, padx=10, pady=5)
age_entry = Entry(window, width=30)
age_entry.grid(row=2, column=1, padx=10, pady=5)

# School
Label(window, text="School:").grid(row=3, column=0, padx=10, pady=5)
school_entry = Entry(window, width=30)
school_entry.grid(row=3, column=1, padx=10, pady=5)

# Hobby
Label(window, text="Hobby:").grid(row=4, column=0, padx=10, pady=5)
hobby_entry = Entry(window, width=30)
hobby_entry.grid(row=4, column=1, padx=10, pady=5)

# About Me
about_frame = Frame(window, relief=RAISED, borderwidth=3)
about_frame.grid(row=5, column=0, columnspan=2, padx=10, pady=10)

Label(about_frame, text="About Me").pack()

about_text = Text(about_frame, width=40, height=5)
about_text.pack()

# Output label
result = Label(window, text="", justify=LEFT, fg="green")
result.grid(row=7, column=0, columnspan=2, pady=10)

# Function
def show_bio():
    bio = f"""
Name: {name_entry.get()}
Age: {age_entry.get()}
School: {school_entry.get()}
Hobby: {hobby_entry.get()}

About Me:
{about_text.get('1.0', END)}
"""
    result.config(text=bio)

# Button
submit = Button(window, text="Show My Bio",
                bg="darkblue", fg="white",
                command=show_bio)
submit.grid(row=6, column=0, columnspan=2, pady=10)

window.mainloop()