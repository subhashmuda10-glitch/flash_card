import random
from tkinter import *
import pandas
import random

BACKGROUND_COLOR = "#B1DDC6"
current_card={}
try:
    data = pandas.read_csv("data/words_to_learn.csv")
except:
    original_data=pandas.read_csv("data/french_words.csv")
    learn = original_data.to_dict(orient="records")
else:
    learn = data.to_dict(orient="records")



def next_card():
    global current_card,flip_timer
    window.after_cancel(flip_timer)
    current_card = random.choice(learn)
    canvas.itemconfig(card_title,text="French",fill="black")
    canvas.itemconfig(card_word,text=current_card["French"],fill="black")
    canvas.itemconfig(card,image=french_img)
    flip_timer=window.after(2000, flip_card)


def flip_card():
    canvas.itemconfig(card,image=english_img)
    canvas.itemconfig(card_title,text="English",fill="white")
    canvas.itemconfig(card_word,text=current_card["English"],fill="white")

def is_known():
    learn.remove(current_card)
    data=pandas.DataFrame(learn)
    data.to_csv("data/words_to_learn",index=False)
    next_card()

window = Tk()
window.title("Flash Card Project")
window.config(bg="#B1DDC6", padx=50, pady=50)

flip_timer=window.after(2000,flip_card)

french_img=PhotoImage(file="images/card_front.png")
english_img=PhotoImage(file="images/card_back.png")
canvas = Canvas(width=800, height=526, highlightthickness=0, bg="#B1DDC6")
card=canvas.create_image(400, 263, image=french_img)
card_title = canvas.create_text(400, 150, font=("Aerial", 40, "italic"), text="French")
card_word = canvas.create_text(400, 263, font=("Aerial", 60, "bold"), text="Word")
canvas.grid(row=0, column=0, columnspan=2)

my_image = PhotoImage(file="./images/right.png")
right = Button(image=my_image, highlightthickness=0, command=is_known)
right.grid(row=1, column=1)

my_img = PhotoImage(file="./images/wrong.png")
right = Button(image=my_img, highlightthickness=0, command=next_card)
right.grid(row=1, column=0)

next_card()


window.mainloop()
