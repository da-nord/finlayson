#!/usr/bin/python26
#1.py
#_REQ een .gif en een .ico en een .wav
#_REQ func.py, waarin alle os en url functies
#_REQ several modules, as pmw

import os,sys
import webbrowser
from tkinter import *
from k0 import *



root=Tk()



#root.withdraw('')
#root.geometry('200x210+350+420')
root.title("python course part 1")
#root.iconbitmap(default='berserker.ico')
root.geometry('600x800+100+150')
root.wm_attributes("-topmost", 1)

canvas = Canvas(width = 500, height = 500, bg = 'white')
gif1 = PhotoImage(file = 'ramesh.gif')
canvas.create_image(0, 10, image = gif1, anchor =NW)

#gazet.pack(pady=15
#canvas.create_text(300,50,text=quote)
canvas.pack(expand = YES, fill = BOTH)

		





v=Label(canvas,text='kivioja')
v.pack(side=TOP,anchor=N)

course=Button(canvas,anchor=SW,bg='red',text="course") # command=course
course.pack(side=BOTTOM,anchor=E)


#text=Label(canvas,bg='lightblue',text=str(c))
#text.pack()




quote = """
Assignment 7: Sales Data Randomizer

"""

text=Label(canvas, text=quote)
text.pack(side=BOTTOM,anchor=S)



v=Button(canvas,bg="lightblue",text="quiz")
v.pack(side=BOTTOM,anchor=E)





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
        submit_button = tk.Button(root, text="Submit", command=on_submit)
        submit_button.pack(pady=5)

        # Start the Tkinter main loop
        root.mainloop()

if __name__ == "__main__":
    create_app()  # Call the function to create and run the app



k = Button(canvas, text="Submit", command=create_app)
k.pack(pady=5)

# Start the Tkinter main loop
root.mainloop()




# create a menu
menu = Menu(root)
root.config(menu=menu)


aaamenu = Menu(menu)#ccc
menu.add_cascade(label="item", menu=aaamenu)
aaamenu.add_command(label="128", command=k128)
aaamenu.add_command(label="135")
aaamenu.add_command(label="136")
aaamenu.add_command(label="137")


bbbmenu = Menu(menu)#ccc
menu.add_cascade(label="py", menu=aaamenu)
bbbmenu.add_command(label="135")
bbbmenu.add_command(label="136")
bbbmenu.add_command(label="137")

cccmenu = Menu(menu)#ccc
menu.add_cascade(label="txt", menu=aaamenu)
cccmenu.add_command(label="135")
cccmenu.add_command(label="136")
cccmenu.add_command(label="137")

root.mainloop()