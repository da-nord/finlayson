
import os
import sys
import webbrowser
from tkinter import *
from PIL import Image, ImageTk
#python3 -m pip install --upgrade Pillow
#from playsound import playsound
from kiv0 import *


#Function to load items from the file
def load_items():
    with open('menu.txt', 'r') as file:
        items = file.read().splitlines()  # Split by lines
        return items


root = Tk()

#root.withdraw('')
#root.geometry('200x210+350+420')
root.title("kIVX  -  KIVIOJA PYTHON DEVELOPER BOOTCAMP PART 1")
#root.iconbitmap(default='berserker.ico')
root.geometry('600x1000') #root.geometry('600x1000+100+150')
root.wm_attributes("-topmost", 1)


menub = Button(root, bg="yellow", text="BEGIN", command=begin)
menub.pack(side=TOP, anchor=NE)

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


navmenu = Menu(menu)
menu.add_cascade(label="site", menu=navmenu)
navmenu.add_command(label="hoppa", command=hoppa)


infomenu = Menu(menu)
menu.add_cascade(label="info", menu=infomenu)
infomenu.add_command(label="208 functions", command=functions_i)
infomenu.add_command(label="208 techville", command=techville_i)
#eeemenu.add_command(label="groceries", command=groceries)
#eeemenu.add_command(label="2 06 data_processing", command=data_processing)
#eeemenu.add_command(label="38", command=k138i)
#eeemenu.add_command(label="39", command=k139i)
#eeemenu.add_command(label="40", command=k140i)


aaamenu = Menu(menu)#ccc
menu.add_cascade(label="source", menu=aaamenu)
aaamenu.add_command(label="202 groceries", command=groceries_t)
aaamenu.add_command(label="205 funky code", command=funkycode_t)
aaamenu.add_command(label="206 data_processing", command=data_processing_t)
aaamenu.add_command(label="207 cooking", command=cooking_t)
aaamenu.add_command(label="208 functions", command=functions_t)
aaamenu.add_command(label="208 techville", command=techville_t)
aaamenu.add_command(label="38", command=k138s)
aaamenu.add_command(label="39", command=k139s)
aaamenu.add_command(label="40", command=k140s)




bbbmenu = Menu(menu)#ccc
menu.add_cascade(label="run py", menu=bbbmenu)
bbbmenu.add_command(label="202 groceries", command=groceries_r)
bbbmenu.add_command(label="205 funky code", command=funkycode)
bbbmenu.add_command(label="206 data_processing", command=data_processing_r)
bbbmenu.add_command(label="207 cooking", command=cooking_r)
bbbmenu.add_command(label="208 functions", command=functions_r)
bbbmenu.add_command(label="208 techville", command=techville_r)
bbbmenu.add_command(label="40", command=k140p)


root.mainloop()
