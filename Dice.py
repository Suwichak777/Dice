import tkinter as tk
import random

dice = ["⚀", "⚁", "⚂", "⚃", "⚄", "⚅"]

def roll():
    global mode

    d1 = random.choice(dice)
    d2 = random.choice(dice)
    d3 = random.choice(dice)
    d4 = random.choice(dice)
    d5 = random.choice(dice)
    d6 = random.choice(dice)

    if mode == 1 :
        dice1.config(text=f"{d1}")

    elif mode == 2 :
        dice2.config(text=f"{d1} {d2}")

    elif mode == 3 :
        dice3.config(text=f"{d1} {d2} {d3}")

    elif mode == 4 :
        dice4_1.config(text=f"{d1} {d2}")
        dice4_2.config(text=f"{d3} {d4}")

    elif mode == 5 :
        dice5_1.config(text=f"{d1} {d2} {d3}")
        dice5_2.config(text=f" {d4} {d5} ")

    else :
        dice6_1.config(text=f"{d1} {d2} {d3}")
        dice6_2.config(text=f"{d4} {d5} {d6}")


def d1():
    global dice1, mode
    mode = 1

    win1 = tk.Tk()

    dice1 = tk.Label(win1, text="🎲", font=("Arial", 80))
    dice1.pack(pady=10)
    d_but = tk.Button(win1, text="Roll", font=("Arial",15), bg="lightblue", relief="raised", bd=10, cursor="hand2 ", command=roll)
    d_but.pack(pady=10)

def d2():
    global dice2, mode
    mode = 2

    win2 = tk.Tk()

    dice2 = tk.Label(win2, text="🎲 🎲", font=("Arial", 80))
    dice2.pack(pady=10)
    d_but = tk.Button(win2, text="Roll", font=("Arial",15), bg="lightblue", relief="raised", bd=10, cursor="hand2 ", command=roll)
    d_but.pack(pady=10)

def d3():
    global dice3, mode
    mode = 3

    win3 = tk.Tk()

    dice3 = tk.Label(win3, text="🎲 🎲 🎲", font=("Arial", 80))
    dice3.pack(pady=10)
    d_but = tk.Button(win3, text="Roll", font=("Arial",15), bg="lightblue", relief="raised", bd=10, cursor="hand2 ", command=roll)
    d_but.pack(pady=10)

def d4():
    global dice4_1, dice4_2, mode
    mode = 4

    win4 = tk.Tk()

    dice4_1 = tk.Label(win4, text="🎲 🎲", font=("Arial", 80))
    dice4_2 = tk.Label(win4, text="🎲 🎲", font=("Arial", 80))
    dice4_1.pack(pady=10)
    dice4_2.pack(pady=10)
    d_but = tk.Button(win4, text="Roll", font=("Arial",15), bg="lightblue", relief="raised", bd=10, cursor="hand2 ", command=roll)
    d_but.pack(pady=10)

def d5():
    global dice5_1, dice5_2, mode
    mode = 5

    win5 = tk.Tk()

    dice5_1 = tk.Label(win5, text="🎲 🎲 🎲", font=("Arial", 80))
    dice5_2 = tk.Label(win5, text=" 🎲 🎲 ", font=("Arial", 80))
    dice5_1.pack(pady=10)
    dice5_2.pack(pady=10)
    d_but = tk.Button(win5, text="Roll", font=("Arial",15), bg="lightblue", relief="raised", bd=10, cursor="hand2 ", command=roll)
    d_but.pack(pady=10)

def d6():
    global dice6_1, dice6_2, mode
    mode = 6

    win6 = tk.Tk()

    dice6_1 = tk.Label(win6, text="🎲 🎲 🎲", font=("Arial", 80))
    dice6_2 = tk.Label(win6, text="🎲 🎲 🎲", font=("Arial", 80))
    dice6_1.pack(pady=10)
    dice6_2.pack(pady=10)
    d_but = tk.Button(win6, text="Roll", font=("Arial",15), bg="lightblue", relief="raised", bd=10, cursor="hand2 ", command=roll)
    d_but.pack(pady=10)

root = tk.Tk()
root.title("Dice")
root.geometry("400x300")

select = tk.Label(text=("Select"), font=("Arial", 50, "bold"))
select.pack(pady=10)

frame1 = tk.Frame()
frame2 = tk.Frame()
frame1.pack(pady=10)
frame2.pack(pady=30)

but1 = tk.Button(frame1, text="🎲1 Dice", font=("Arial", 15), relief="raised", bd=10, cursor="hand2 ", command=d1)
but2 = tk.Button(frame1, text="🎲2 Dice", font=("Arial", 15), relief="raised", bd=10, cursor="hand2 ", command=d2)
but3 = tk.Button(frame1, text="🎲3 Dice", font=("Arial", 15), relief="raised", bd=10, cursor="hand2 ", command=d3)
but1.pack(side=tk.LEFT, padx=10)
but2.pack(side=tk.LEFT, padx=10)
but3.pack(side=tk.LEFT, padx=10)
but4 = tk.Button(frame2, text="🎲4 Dice", font=("Arial", 15), relief="raised", bd=10, cursor="hand2 ", command=d4)
but5 = tk.Button(frame2, text="🎲5 Dice", font=("Arial", 15), relief="raised", bd=10, cursor="hand2 ", command=d5)
but6 = tk.Button(frame2, text="🎲6 Dice", font=("Arial", 15), relief="raised", bd=10, cursor="hand2 ", command=d6)
but4.pack(side=tk.LEFT, padx=10)
but5.pack(side=tk.LEFT, padx=10)
but6.pack(side=tk.LEFT, padx=10)

root.mainloop()