from tkinter import *
from tkinter import messagebox
from PIL import Image, ImageTk

window = Tk()
window.title("Fortnite Photo Album")
window.geometry("450x500")

# Title
title = Label(
    window,
    text="My Fortnite Album",
    fg="white",
    bg="darkblue",
    width=40,
    font=("Arial", 14)
)
title.pack(pady=10)

# Image
img_file = Image.open("L53/fortnite1.png")
img_file = img_file.resize((350, 300))

photo = ImageTk.PhotoImage(img_file)

pic = Label(window, image=photo)
pic.pack(pady=5)

# Message box
def show_message():
    messagebox.showinfo(
        "Victory Royale!",
        "You clicked the Fortnite photo!"
    )

msg_btn = Button(
    window,
    text="Click to React",
    bg="blue",
    fg="white",
    command=show_message
)
msg_btn.pack(pady=5)

# Details window
def show_details():
    top = Toplevel(window)
    top.title("Fortnite Details")
    top.geometry("300x150")

    info = Label(
        top,
        text="Game: Fortnite\nSeason: Fortnite Infinite Season 1"
    )
    info.pack(pady=10)

    place = Label(
        top,
        text="Location: Battle Royale Island"
    )
    place.pack()

details_btn = Button(
    window,
    text="See Details",
    bg="green",
    fg="white",
    command=show_details
)
details_btn.pack(pady=5)

window.mainloop()