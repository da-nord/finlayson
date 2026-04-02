#!/usr/bin/python26
#1.py
#_REQ een .gif en een .ico en een .wav
#_REQ func.py, waarin alle os en url functies
#_REQ several modules, as pmw


import os,sys
import subprocess
import threading
import webbrowser
from tkinter import *
from tkinter import Button
from PIL import Image, ImageTk
import matplotlib.pyplot as plt
#from playsound import playsound
from k0 import * 





root=Tk()



#root.withdraw('')
#root.geometry('200x210+350+420')
root.title("kivioja code")
#root.iconbitmap(default='berserker.ico')
root.geometry('600x800+100+150')
root.wm_attributes("-topmost", 1)

canvas = Canvas(width = 500, height = 500, bg = 'white')
gif1 = PhotoImage(file = 'spirit.gif')
canvas.create_image(0, 10, image = gif1, anchor =NW)

#gazet.pack(pady=15
#canvas.create_text(300,50,text=quote)
canvas.pack(expand = YES, fill = BOTH)

		





v=Label(canvas,text='hups')
v.pack(side=TOP,anchor=N)

course=Button(canvas,anchor=SW,bg='red',text="course") # command=course
course.pack(side=BOTTOM,anchor=E)


#text=Label(canvas,bg='lightblue',text=str(c))
#text.pack()




quote = """
ijspark.nl opzeggen voor 2026-04-10
swisscows opzeggen voor 2026-05-26 
nordvpn opzeggen voor 2026-11-04

"""



menu = Button(root, bg="yellow", text="BEGIN", command=begin)
menu.pack(side=TOP, anchor=NE)

menu = Button(root, bg="lightblue", text="menu", command=menu)
menu.pack(side=TOP, anchor=NE)



text=Label(canvas, text=quote)
text.pack(side=BOTTOM,anchor=S)

f=Button(canvas,bg="black",fg="white",text="nu fitz pdf", command=nufitz)
f.pack(side=BOTTOM,anchor=E)

m=Button(canvas,bg="white",fg="black",text="monero mike", command=moneromike)
m.pack(side=BOTTOM,anchor=E)


Bbolbestellingen=Button(canvas,bg="red",fg="white",text="bol.com", command=bolbestellingen)
Bbolbestellingen.pack(side=BOTTOM,anchor=E)

c=Button(canvas,bg="black",fg="white",text="cmd", command=cmd)
c.pack(side=BOTTOM,anchor=E)

p=Button(canvas,bg="darkblue",fg="white",text="proton mail", command=protonmail)
p.pack(side=BOTTOM,anchor=E)

pw=Button(canvas,bg="purple",fg="white",text="protonwallet", command=protonwallet)
pw.pack(side=BOTTOM,anchor=E)

v=Button(canvas,bg="lightblue",text="notepad++", command=notepad)
v.pack(side=BOTTOM,anchor=E)

piefx=Button(canvas,bg="green",fg="white",text="dit paneel de functies", command=piefpafpoeftekstX)
piefx.pack(side=BOTTOM,anchor=E)

pief1=Button(canvas,bg="yellow",text="dit paneel zelf", command=piefpafpoeftekst1)
pief1.pack(side=BOTTOM,anchor=E)

Bfreefilesync = Button(canvas,bg="blue",fg= "yellow", text="freefilesync", command=freefilesync)
Bfreefilesync.pack(side=BOTTOM,anchor=E)

d=Button(canvas,bg="black",fg= "yellow", text="parasiet pdf", command=parasietpdf)
d.pack(side=BOTTOM,anchor=E)


d=Button(canvas,bg="white",fg= "orange", text="kpn mail")
d.pack(side=BOTTOM,anchor=W)

hl=Button(canvas,bg="white",fg= "blue", text="HL memory shelf", command=HL)
hl.pack(side=BOTTOM,anchor=W)

di=Button(canvas,bg="red",fg= "white", text="dio's shadow", command=dios)
di.pack(side=BOTTOM,anchor=W)



def create_app():
    def on_submit():
        choice = entry.get()
        k128(choice)
        entry.delete(0, tk.END)  # Clear the entry after submission

        # Create the main window
        root = tk.Tk()
        root.title("Destination Menu")

        # Create an entry widget for user input
        entry = tk.Entry(root)
        entry.pack(pady=10)

        # Create a submit button
        submit_button = tk.Button(root, text="Submit", command=notepad)
        submit_button.pack(pady=5)

        # Start the Tkinter main loop
        root.mainloop()

if __name__ == "__main__":
    create_app()  # Call the function to create and run the app


    
    # create a menu
    menu = Menu(root)
    
    root.config(menu=menu)
    
    
    aaamenu = Menu(menu)
    menu.add_cascade(label="02", menu=aaamenu)
    aaamenu.add_command(label="202 groceries", command=groceries)
    aaamenu.add_command(label="205 shapes", command=shapes)
    aaamenu.add_command(label="137")
    
    
    bbbmenu = Menu(menu)
    menu.add_cascade(label="py", menu=aaamenu)
    bbbmenu.add_command(label="135")
    bbbmenu.add_command(label="136")
    bbbmenu.add_command(label="137")
    
    bitcoinmenu = Menu(menu)
    menu.add_cascade(label="bitcoin", menu=bitcoinmenu)
    bitcoinmenu.add_command(label="transacties",command=btcdirect_transacties)
    bitcoinmenu.add_command(label="136")
    bitcoinmenu.add_command(label="137")


    davemenu = Menu(menu)
    menu.add_cascade(label="dave", menu=davemenu)
    davemenu.add_command(label="voorkant",command=voorkant)
    davemenu.add_command(label="achterkant",command=achterkant)
    davemenu.add_command(label="edit",command=edit)
    davemenu.add_command(label="fdc",command=fdc)


    fitzmenu = Menu(menu)
    menu.add_cascade(label="fitz", menu=fitzmenu)
    fitzmenu.add_command(label="crashcourse",command=fitzcrashcourse)


    ttcsnelmenu = Menu(menu)
    menu.add_cascade(label="tcsnel", menu=ttcsnelmenu)
    ttcsnelmenu.add_command(label="hyperdex",command=hyperdex)
    ttcsnelmenu.add_command(label="fitzpatrick",command=fitzpatrick)
  
    divergentmenu = Menu(menu)
    menu.add_cascade(label="divergent", menu=divergentmenu)
    divergentmenu.add_command(label="rumble",command=divergentrumble)
    divergentmenu.add_command(label="youtube",command=divergentyoutube)
# https://accounts.swisscows.com/subscriptions

k = Button(canvas, text="Submit", command=create_app)
k.pack(pady=5)

# Start the Tkinter main loop
root.mainloop()




