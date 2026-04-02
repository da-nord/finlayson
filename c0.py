
import os
import sys
import webbrowser
from tkinter import *
from PIL import Image, ImageTk
#python3 -m pip install --upgrade Pillow
#from playsound import playsound
from x import *


# Function to load items from the file
def load_items():
    with open('menu.txt', 'r') as file:
        items = file.read().splitlines()  # Split by lines
        return items


root = Tk()

#root.withdraw('')
#root.geometry('200x210+350+420')
root.title("0.py  KIVIOJA PYTHON DEVELOPER BOOTCAMP PART 1")
#root.iconbitmap(default='berserker.ico')
root.geometry('600x1000') #root.geometry('600x1000+100+150')
root.wm_attributes("-topmost", 1)


menu = Button(root, bg="yellow", text="BEGIN", command=begin)
menu.pack(side=TOP, anchor=NE)

menu = Button(root, bg="lightblue", text="menu", command=menu)
menu.pack(side=TOP, anchor=NE)

item_list = load_items()
instruction = Label(root, bg='lightblue', text="\n".join(item_list), font=("Arial", 12), justify="left") # font=("Arial", 12)
instruction.pack(side=RIGHT, anchor=N)


#canvas = Canvas(width = 200, height = 500, bg = 'white')
##canvas.pack(expand = YES, fill = BOTH)
#canvas.pack()
#gif1 = PhotoImage(file = 'inhoud.gif')
#canvas.create_image(0, 10, image = gif1, anchor =NW)
# Create a label with the items
# Load items from the text file


# BUTTONS
finlayson = Label(root, text='finlayson')
finlayson.pack(side=LEFT, anchor=SW)

# Use place to position the menu bar

menu = Menu()
root.config(menu=menu)


eeemenu = Menu(menu)
menu.add_cascade(label="info", menu=eeemenu)
eeemenu.add_command(label="35", command=k135i)
eeemenu.add_command(label="36", command=k136i)
eeemenu.add_command(label="37", command=k137i)
eeemenu.add_command(label="38", command=k138i)
eeemenu.add_command(label="39", command=k139i)
eeemenu.add_command(label="40", command=k140i)


aaamenu = Menu(menu)#ccc
menu.add_cascade(label="source", menu=aaamenu)
aaamenu.add_command(label="35", command=k135)
aaamenu.add_command(label="36", command=k136p)
aaamenu.add_command(label="37", command=k137s)
aaamenu.add_command(label="38", command=k138s)
aaamenu.add_command(label="39", command=k139s)
aaamenu.add_command(label="40", command=k140s)




bbbmenu = Menu(menu)#ccc
menu.add_cascade(label="run py", menu=bbbmenu)
bbbmenu.add_command(label="35", command=k135p)
bbbmenu.add_command(label="36", command=k136p)
bbbmenu.add_command(label="37", command=k137p)
bbbmenu.add_command(label="38", command=k138p)
bbbmenu.add_command(label="39", command=k139p)
bbbmenu.add_command(label="40", command=k140p)


root.mainloop()
